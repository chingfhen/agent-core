from contextlib import closing
import os
import sqlite3
import sys
import unittest
from unittest.mock import patch

from agent_core.memory import cache, runtime, store
from agent_core.memory.scope import Refused, Scope, digest
from test_memory import MemoryFixture, TASK


class Checkpoints(MemoryFixture):
    def request(self):
        return {"maintenance": True, "path": "tasks/brief.md",
                "revision": digest(self.task.read_bytes()),
                "edits": [{"old": "Compare the supplied examples.", "new": "Await Finance."}],
                "index": {"path": "tasks/INDEX.md", "revision": digest(self.index.read_bytes()),
                          "old": self.line, "new": self.line.replace("compare examples", "await Finance"),
                          "group": "Now"}}

    @unittest.skipUnless(os.name == "nt", "Windows temporary directory")
    def test_windows_temp_replace_preserves_access(self):
        import struct
        stage = self.task.parent / "staged"
        stage.write_bytes(b"saved")
        before = store._access(self.task, self.task.lstat())
        self.assertTrue(store._stage_access_matches(before, store._access(stage, stage.lstat())))
        staged = stage.lstat()
        store._replace(stage, self.task)
        current = self.task.lstat()
        self.assertTrue(os.path.samestat(staged, current))
        actual = store._access(self.task, current)
        def details(raw):
            _, _, control, _, _, _, dacl = struct.unpack_from("<BBHIIII", raw)
            revision, _, _, count, _ = struct.unpack_from("<BBHHH", raw, dacl)
            pos = dacl + 8
            headers, bodies = [], []
            for _ in range(count):
                kind, flags, size = struct.unpack_from("<BBH", raw, pos)
                headers.append((kind, flags, size))
                bodies.append(raw[pos + 4:pos + size])
                pos += size
            return control, revision, headers, bodies
        a, b = details(before), details(actual)
        self.assertTrue(store._windows_replacement_access(before, actual),
                        f"Security conversion: {a[:3]} -> {b[:3]}; "
                        f"ACE match positions: {[[j for j, y in enumerate(b[3]) if x == y] for x in a[3]]}")
        # An extra inherited entry must remain an exact duplicate.
        if len(b[2]) > len(a[2]):
            changed = bytearray(actual)
            dacl = struct.unpack_from("<I", actual, 16)[0]
            last = dacl + 8 + sum(header[2] for header in b[2][:-1])
            changed[last + 4] ^= 1
            self.assertFalse(store._windows_replacement_access(before, bytes(changed)))
        # A further edit still needs to be safe after inheritance conversion.
        source = Scope(self.base).read("tasks/brief.md")
        result = store.commit(Scope(self.base), [(source, b"saved again")])
        self.assertEqual("complete", result["status"], result)
        self.assertEqual(b"saved again", self.task.read_bytes())

    def test_crlf_bom_opaque_content_and_no_churn(self):
        self.task.write_bytes(b"\xef\xbb\xbf" + (TASK + "\nVendor: α\n").replace("\n", "\r\n").encode())
        self.index.write_bytes(self.index.read_bytes().replace(b"\n", b"\r\n"))
        before = self.task.read_bytes()
        result = self.call("checkpoint", **self.request())
        self.assertEqual("complete", result["status"], result)
        self.assertEqual(before.replace(b"Compare the supplied examples.", b"Await Finance."),
                         self.task.read_bytes())
        self.assertIn(b"Finance\r\n", self.index.read_bytes())
        req = self.request()
        req["edits"] = []
        req["index"]["old"] = req["index"]["new"]
        with patch.object(store, "_replace", side_effect=AssertionError):
            self.assertEqual("no_change", self.call("checkpoint", **req)["status"])

    def test_no_write_or_stale_pair_never_changes_either(self):
        for target in (self.task, self.index):
            req = self.request()
            target.write_bytes(target.read_bytes() + b"\nIndependent edit\n")
            before = self.task.read_bytes(), self.index.read_bytes()
            self.assertEqual("conflict", self.call("checkpoint", **req)["status"])
            for override in ({"no_write": True}, {"maintenance": False}):
                with self.assertRaises(Refused):
                    self.call("checkpoint", **{**self.request(), **override})
            self.assertEqual(before, (self.task.read_bytes(), self.index.read_bytes()))

    def test_unsupported_edit_or_navigation_rejects_preflight(self):
        for edit in ([{"old": "##", "new": "#"}],
                     [{"old": "Finance", "new": "A"}, {"old": "Finance decides", "new": "B"}],
                     [{"old": "PDF", "new": "[oops](../gone.md)"}]):
            req = self.request()
            req["edits"] = edit
            with self.assertRaises(Refused):
                self.call("checkpoint", **req)
        for invalid in ({"new": "- [wrong](elsewhere.md)"}, {"group": "Next"},
                        {"new": self.line + "\nextra"}, {"old": None}):
            req = self.request()
            req["index"].update(invalid)
            with self.assertRaises(Refused):
                self.call("checkpoint", **req)
        self.assertEqual(TASK.encode(), self.task.read_bytes())

    def test_cannot_replace_a_closing_entry_with_unrelated_navigation(self):
        (self.tasks / "other.md").write_text("# Other")
        req = self.request()
        req["edits"] = [{"old": "Active", "new": "Closed"}]
        req["index"]["new"] = "- [Other](other.md) — Active"
        with self.assertRaises(Refused):
            self.call("checkpoint", **req)
        self.assertEqual(TASK.encode(), self.task.read_bytes())
        self.assertIn(self.line, self.index.read_text(encoding="utf-8"))

    def test_opaque_or_shared_index_entries_refuse_before_either_write(self):
        for line in (self.line + " · [other](other.md) — Active",
                     self.line.replace("(brief.md)", "(<brief.md>)")):
            original = ("## Now\n" + line + "\n").encode()
            self.index.write_bytes(original)
            req = self.request()
            if "other" in line:
                req["edits"] = [{"old": "Active", "new": "Closed"}]
                req["index"].update(old=line, new=None, group=None)
            else:
                req["index"]["old"] = None
            with self.assertRaises(Refused):
                self.call("checkpoint", **req)
            self.assertEqual(original, self.index.read_bytes())
            self.assertEqual(TASK.encode(), self.task.read_bytes())

    def test_existing_anchor_checked_against_candidate_not_original(self):
        for target in ("", "brief.md"):
            original = (TASK + f"\n**Required:** [Gate]({target}#permission-boundary)\n").encode()
            self.task.write_bytes(original)
            req = self.request()
            req["edits"] = [{"old": "## Permission Boundary", "new": "## Authority"}]
            with self.assertRaises(Refused):
                self.call("checkpoint", **req)
            self.assertEqual(original, self.task.read_bytes())
            req["edits"].append({"old": "#permission-boundary", "new": "#authority"})
            del req["index"]
            self.assertEqual("complete", self.call("checkpoint", **req)["status"])

    def test_reorder_close_reopen_by_explicit_spans(self):
        for old, new, group, remove in (("Now", "Later", "Later", False),
                                        ("Active", "Closed", None, True),
                                        ("Closed", "Active", "Later", False)):
            req = self.request()
            req["edits"] = [{"old": old, "new": new}]
            req["index"].update(old=None if old == "Closed" else self.line,
                                group=group, new=None if remove else self.line)
            self.assertEqual("complete", self.call("checkpoint", **req)["status"])
            self.assertEqual(int(not remove), self.index.read_text(encoding="utf-8").count("brief.md"))
            self.assertTrue(self.task.exists())

    def test_interruption_independent_edit_then_index_only_retry(self):
        replace = store._replace

        def fail_second(stage, dest):
            if dest == self.index:
                raise OSError("injected")
            replace(stage, dest)

        with patch.object(store, "_replace", side_effect=fail_second):
            result = self.call("checkpoint", **self.request())
        self.assertEqual("partial", result["status"])
        self.assertEqual("written", result["effects"][0]["status"])
        req = self.request()
        req["edits"] = []
        self.task.write_text(self.task.read_text().replace("Await Finance.", "Await Board."))
        self.assertEqual("conflict", self.call("checkpoint", **req)["status"])
        with self.index.open("ab") as f:
            f.write(b"- [other](other.md)\n")
        req = self.request()
        req["edits"] = []
        req["index"]["new"] = self.line.replace("compare examples", "await Board")
        result = self.call("checkpoint", **req)
        self.assertEqual("no_change", result["effects"][0]["status"])
        self.assertIn("await Board", self.index.read_text(encoding="utf-8"))
        self.assertIn("other.md", self.index.read_text(encoding="utf-8"))
        self.assertEqual(1, self.index.read_text(encoding="utf-8").count("brief.md"))


@unittest.skipUnless(runtime.fcntl and runtime._supported(), "Linux private runtime fixture")
class Acceleration(MemoryFixture):
    def setUp(self):
        super().setUp()
        self.rt = self.root / ".agent-builder"
        self.rt.mkdir(mode=0o700)
        self.base["runtime"] = str(self.rt)
        self.db = self.rt / "search.sqlite3"

    def test_no_write_exact_bypass_and_private_diagnostics(self):
        with patch.object(runtime, "approved", side_effect=AssertionError):
            self.call("search", query="PDF", no_write=True)
        self.assertEqual([], list(self.rt.iterdir()))
        self.call("resume", path="tasks/brief.md")
        self.call("read", sources=["docs/format.md"])
        self.assertFalse(self.db.exists())
        self.assertEqual(2, self.call("summary")["summary"]["observations"])
        data = (self.rt / "observations.json").read_text()
        for term in ("Finance", "brief.md", "PDF", str(self.root)):
            self.assertNotIn(term, data)
        with patch.object(runtime, "observe", side_effect=OSError):
            r = self.call("read", sources=["docs/format.md"])
        self.assertEqual("unavailable", r["diagnostics"])
        self.assertIn("Review", r["items"][0]["text"])

    def test_lazy_scope_refresh_rename_deletion_and_revoked_scope(self):
        r = self.call("search", query="Offline", type="tasks")
        self.assertEqual("indexed", r["route"], r)
        self.assertEqual(1, r["rebuilds"])
        with closing(sqlite3.connect(self.db)) as db:
            self.assertEqual([("tasks/brief.md",)], db.execute("select path from files").fetchall())
        self.assertFalse(self.call("search", query="Offline", type="docs")["items"])
        newer = self.tasks / "recent.md"
        self.task.rename(newer)
        self.assertEqual("tasks/recent.md", self.call("search", query="Offline")["items"][0]["path"])
        newer.write_text("offline --abc-123.4")
        r = self.call("search", query="--abc-123.4")
        self.assertEqual("indexed", r["route"])
        self.assertEqual(r["items"], self.call("search", query="--abc-123.4", no_write=True)["items"])
        newer.unlink()
        self.assertFalse(self.call("search", query="Offline")["items"])
        newer.write_text("Offline")
        self.assertTrue(self.call("search", query="Offline")["items"])
        self.base["roots"] = {"tasks": str(self.docs)}
        self.assertFalse(self.call("search", query="Offline")["items"])

    def test_filtered_warm_hits_do_not_trigger_a_corpus_reread(self):
        (self.tasks / "closed.md").write_text("# Offline\nStatus: Closed\n")
        for i in range(10):
            (self.tasks / f"other-{i}.md").write_text("# Different project\n")
        self.call("search", query="Offline")
        with patch.object(Scope, "read", autospec=True, side_effect=Scope.read) as read:
            result = self.call("search", query="Offline", status="Active")
        self.assertEqual("indexed", result["route"])
        self.assertEqual(["tasks/brief.md"], [hit["path"] for hit in result["items"]])
        self.assertEqual(2, read.call_count)

    def test_contended_interrupted_corrupt_and_missing_sqlite(self):
        self.call("search", query="Review")
        with closing(sqlite3.connect(self.db)) as db:
            db.execute("BEGIN IMMEDIATE")
            self.fmt.write_text("New version")
            r = self.call("search", query="version")
            self.assertEqual("fallback", r["route"])
            self.assertTrue(r["items"])
            db.rollback()
            db.execute("PRAGMA user_version=88")
        self.assertEqual(1, self.call("search", query="version")["rebuilds"])
        with patch.object(cache, "refresh", side_effect=sqlite3.OperationalError("failure")):
            self.assertEqual("fallback", self.call("search", query="version")["route"])
        self.db.write_bytes(b"corrupt header" * 20)
        r = self.call("search", query="version")
        self.assertEqual("fallback", r["route"])
        self.assertTrue(r["items"])
        with patch.dict(sys.modules, {"sqlite3": None}):
            self.assertEqual("fts", self.call("search", query="version")["fallback"])
        os.chmod(self.rt, 0o755)
        r = self.call("search", query="version")
        self.assertEqual("fallback", r["route"])
        self.assertTrue(r["unresolved"])

    def test_stale_hit_never_exposes_cached_text(self):
        self.call("search", query="Finance")
        self.task.write_text("Changed")
        self.fmt.write_text("Finance corrected")
        with patch.object(cache, "candidates", return_value={"tasks/brief.md"}):
            r = self.call("search", query="Finance")
        self.assertEqual("stale", r["fallback"])
        self.assertEqual("docs/format.md", r["items"][0]["path"])
        self.assertNotIn("customer contact", str(r))
