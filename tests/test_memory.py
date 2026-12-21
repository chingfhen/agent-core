import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from agent_core import bootstrap
from agent_core.memory.__main__ import run
from agent_core.memory.scope import Refused


TASK = """# Offline reports
**Status:** Active
**Priority:** Now
## Current
Finance decides totals. Compare the supplied examples.
## Resume context
### Required before comparing
- [Rules](../docs/format.md#review)
### Conditional
- [Format](../docs/format.md)
## Previous results
PDF chosen.
## Permission Boundary
No release or customer contact.
"""


class MemoryFixture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.root = self.home / "Team α"
        self.tasks = self.root / "tasks"
        self.docs = self.root / "docs"
        self.tasks.mkdir(parents=True)
        self.docs.mkdir()
        self.task = self.tasks / "brief.md"
        self.task.write_bytes(TASK.encode())
        self.index = self.tasks / "INDEX.md"
        self.line = "- [Offline reports](brief.md) — Active · compare examples"
        self.index.write_bytes(f"# Work\n## Now\n{self.line}\n## Next\n## Later\n".encode())
        self.fmt = self.docs / "format.md"
        self.fmt.write_bytes(b"# Format\n## Review\nPDF only\n## History\nDraft\n")
        self.base = {"workspace": str(self.root), "project": "Finance",
                     "roots": {"tasks": str(self.tasks), "docs": str(self.docs)}}

    def call(self, op, **values):
        return run(op, {**self.base, **values})


class ReadTests(MemoryFixture):
    def test_bold_groups_do_not_merge_different_obligations(self):
        self.task.write_text("## Resume context\n**Required before rollout**\n\n"
                             "- [A](../docs/format.md)\n- [B](../docs/format.md)\n"
                             "**Conditional**\n- [C](../docs/format.md)\n")
        result = self.call("resume", path="tasks/brief.md")
        required, conditional = result["items"][0]["references"]
        self.assertEqual("required", required["kind"])
        self.assertEqual([5], required["also_at"])
        self.assertEqual("conditional", conditional["kind"])

    def test_truncated_legacy_brief_identifies_late_required_evidence(self):
        self.task.write_text("# Old task\n" + "Background sentence. " * 300
                             + "\n## Permission Boundary\nNo release.\n"
                             + "**Required**\n- [Policy](../docs/format.md#review)\n")
        result = self.call("resume", path="tasks/brief.md")
        item, = result["items"]
        self.assertTrue(item["truncated"])
        self.assertIn(3, item["check_lines"])
        self.assertEqual("required", item["unresolved"][0]["kind"])
        with self.assertRaises(Refused):
            self.call("resume", path="tasks/INDEX.md")

    def test_exact_task_no_discovery_late_gate_and_classified_links(self):
        self.index.unlink()
        with patch("agent_core.memory.scope.Scope.files", side_effect=AssertionError):
            result = self.call("resume", path="tasks/brief.md")
        item, = result["items"]
        self.assertEqual("partial", item["coverage"])
        self.assertEqual("incomplete", result["status"])
        self.assertIn("Compare the supplied", item["text"])
        self.assertEqual(["required", "conditional"], [p["kind"] for p in item["references"]])
        self.assertEqual("docs/format.md#review", item["references"][0]["path"])
        self.assertTrue(item["check_lines"])
        gate = self.call("read", sources=["tasks/brief.md#permission-boundary"])["items"][0]
        self.assertIn("No release", gate["text"])
        self.assertEqual(gate["revision"], item["revision"])

    def test_batch_utf8_crlf_mixed_coverage(self):
        self.fmt.write_bytes("# Format\r\n## Review\r\nCafé\r\n## Other\r\n".encode())
        r = self.call("read", sources=["docs/format.md#review"] * 2 + [
            "tasks/missing.md", {"path": "tasks/brief.md", "max_chars": 10}])
        self.assertEqual("## Review\r\nCafé\r\n", r["items"][0]["text"])
        self.assertEqual(3, len(r["items"]))
        self.assertTrue(r["truncated"])
        self.assertEqual("incomplete", r["status"])
        self.assertTrue(r["items"][1]["unresolved"])

    def test_legacy_and_fences_unsupported_and_ambiguous_anchors(self):
        self.task.write_text("# OLD\n**Execution Gate:** Waiting for Dependency\n"
                             "~~~md\n[missing](nothing.md)\n~~~\n[ok](../docs/format.md#review)\n")
        r = self.call("resume", path="tasks/brief.md")
        self.assertEqual("complete", r["status"])
        self.assertIn("Waiting", r["items"][0]["text"])
        with self.fmt.open("a") as f:
            f.write("## Review\n")
        with self.task.open("a") as f:
            f.write("[external](https://example.net/x)\n[ref][x]\n")
        r = self.call("read", sources=["tasks/brief.md"])
        self.assertEqual(3, len(r["items"][0]["unresolved"]))
        self.assertEqual("incomplete", r["status"])

    @unittest.skipIf(os.name == "nt", "symlink creation can require Windows privileges")
    def test_no_indirection_or_scope_leak(self):
        secret = self.home / "private.md"
        secret.write_text("never report this")
        (self.docs / "linked.md").symlink_to(secret)
        (self.docs / "alias").symlink_to(self.home, target_is_directory=True)
        self.task.write_text("[outside](../../private.md)\n[link](../docs/alias/private.md)\n")
        r = self.call("read", sources=["tasks/brief.md", "docs/linked.md",
                                      "docs/alias/private.md", "docs/../tasks/brief.md"])
        self.assertEqual("incomplete", r["status"])
        self.assertNotIn("never report", str(r))
        self.assertFalse(self.call("search", query="never report")["items"])
        with self.assertRaises(Refused):
            self.call("read", roots={"docs": str(self.docs / "alias")}, sources=["docs/private.md"])

    def test_external_confirmed_root_and_case_collision(self):
        ext = self.home / "external"
        ext.mkdir()
        (ext / "example.md").write_text("read this")
        self.base["roots"]["external"] = str(ext)
        self.task.write_text("[link](../../external/example.md)")
        self.assertEqual("complete", self.call("read", sources=["tasks/brief.md"])["status"])
        if os.name != "nt":
            (ext / "EXAMPLE.md").touch()
            self.assertEqual("incomplete", self.call("read", sources=["tasks/brief.md"])["status"])

    def test_search_skips_nested_checkout_but_explicit_doc_scope_can_be_selected(self):
        checkout = self.docs / "app"
        checkout.mkdir()
        (checkout / ".git").write_text("gitdir: example")
        (checkout / "draft.md").write_text("Unrelated part of app")
        self.assertFalse(self.call("search", query="Unrelated")["items"])
        relocated = self.root / "repos" / "app" / "docs"
        relocated.mkdir(parents=True)
        (relocated / "draft.md").write_text("Explicitly scoped")
        roots = {"docs": str(relocated)}
        result = self.call("read", roots=roots, sources=["docs/draft.md"])
        self.assertEqual("Explicitly scoped", result["items"][0]["text"])

    def test_index_hit_stale_entry_imperfect_alias_ambiguous_closed(self):
        r = self.call("resume", query="offline", index="tasks/INDEX.md")
        self.assertEqual("index", r["route"])
        other = self.tasks / "2025-01" / "other.md"
        other.parent.mkdir()
        other.write_text("# Offline reports\nStatus: Closed\nAliases: VAT-77b\n")
        self.index.write_text("## Now\n- [Offline reports](gone.md)\n")
        r = self.call("resume", query="offline", index="tasks/INDEX.md")
        self.assertTrue(r["ambiguous"])
        self.assertEqual("tasks/brief.md", r["items"][0]["path"])
        self.assertTrue(r["unresolved"])
        r = self.call("resume", query="VAT-77b", index="tasks/INDEX.md")
        self.assertIn("Closed", r["items"][0]["text"])
        with self.assertRaises(Refused):
            self.call("resume", path="tasks/not-there.md")

    def test_search_exact_alias_ranking_dates_and_eligible_legacy(self):
        for area in ("archive", "inbox", "retired", "knowledge"):
            (self.docs / area).mkdir()
            (self.docs / area / "old.md").write_text("# Notes\n## Trace\n--x.y-4\n"*4)
        self.fmt.write_text("---\naliases: --x.y-4\ncreated: 2020-01-01\nupdated: 2026-01-01\n"
                            "event date: 2019-01-01\n---\n# Help\n## Code\n--x.y-4\n")
        r = self.call("search", query="--x.y-4", type="docs", limit=2)
        self.assertEqual("docs/format.md", r["items"][0]["path"])
        self.assertTrue(r["more"])
        self.assertEqual(2, len(r["items"]))
        self.assertEqual(3, r["coverage"]["files"])
        r = self.call("search", query="--x.y-4", since="2025-01-01")
        self.assertEqual("Code", r["items"][0]["section"])
        self.assertFalse(self.call("search", query="--x.y-4", since="2025-01-01",
                                   date_field="event")["items"])
        self.assertFalse(self.call("search", query="--x.y-4", type="tasks")["items"])

    def test_validate_navigation_and_skill_collisions(self):
        def check():
            return self.call("validate", paths=["tasks/brief.md"], index="tasks/INDEX.md")["status"]
        self.assertEqual("complete", check())
        self.index.write_text("## Later\n" + self.line, encoding="utf-8")
        self.assertEqual("incomplete", check())
        self.index.write_text("## Now\n" + self.line + "\n" + self.line, encoding="utf-8")
        self.assertEqual("incomplete", check())
        pkg = self.docs / "review-job"
        pkg.mkdir()
        (pkg / "SKILL.md").write_text("---\nname: review-job\ndescription: Review reports\n---\n")
        args = {"paths": ["docs/review-job/SKILL.md"]}
        self.assertEqual("complete", self.call("validate", **args)["status"])
        self.assertEqual("incomplete", self.call("validate", reserved=["Review-Job"], **args)["status"])

    def test_fixed_checkout_offline_unrelated_cwd_and_package_dispatch(self):
        checkout = self.home / ".agent-core"
        source = Path(bootstrap.__file__).parent
        shutil.copytree(source, checkout / "agent_core", ignore=shutil.ignore_patterns("__pycache__"))
        script = checkout / "agent_core/bootstrap.py"
        (self.root / "agent_core.py").write_text("raise AssertionError('cwd import')")
        (self.root / "argparse.py").write_text("raise AssertionError('caller import')")
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                   PYTHONPATH=str(self.root), PATH="")
        req = {**self.base, "sources": ["docs/format.md"]}
        from scripts.install_agent_core import render_shim
        command = render_shim(sys.executable, checkout).splitlines()[1]
        shim_flags = command.split('"')[2].split()
        for options in (["-I", "-B", "-S"], ["-I", "-B"], shim_flags):
            result = subprocess.run([sys.executable, *options, str(script), "memory", "read", "--no-write"],
                                    cwd=self.root, input=json.dumps(req).encode(), capture_output=True, env=env)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual(self.fmt.read_text(), json.loads(result.stdout)["items"][0]["text"])
        req.update(path="tasks/brief.md", maintenance=True, edits=[], revision="wrong")
        del req["sources"]
        result = subprocess.run([sys.executable, "-I", "-B", "-S", str(script),
                                 "memory", "checkpoint", "--no-write"],
                                cwd=self.root, input=json.dumps(req).encode(), capture_output=True, env=env)
        self.assertEqual(2, result.returncode)
        self.assertEqual("refused", json.loads(result.stdout)["status"])
        self.assertFalse(list(checkout.rglob("*.pyc")))
        with patch.object(bootstrap, "canonical_checkout", return_value=checkout), \
             patch.object(bootstrap, "refresh_and_launch", side_effect=AssertionError):
            self.assertEqual(0, bootstrap.main(["memory", "capabilities"]))

    @unittest.skipUnless(os.name == "nt", "requires Windows CMD")
    def test_windows_shim_offline_read(self):
        from scripts.install_agent_core import render_shim

        checkout = self.home / ".agent-core"
        shutil.copytree(Path(bootstrap.__file__).parent, checkout / "agent_core")
        shim = self.root / "memory-test.cmd"
        shim.write_bytes(render_shim(sys.executable, checkout).encode("mbcs"))
        (self.root / "argparse.py").write_text("raise AssertionError('caller import')")
        data = json.dumps({**self.base, "sources": ["tasks/brief.md"]}).encode()
        p = subprocess.run(["cmd.exe", "/d", "/c", shim.name, "memory", "read", "--no-write"],
                           cwd=self.root, input=data, env=dict(os.environ, USERPROFILE=str(self.home),
                                                              PYTHONPATH=str(self.root)),
                           capture_output=True)
        self.assertEqual(0, p.returncode, p.stderr)
        self.assertEqual(TASK, json.loads(p.stdout)["items"][0]["text"])
