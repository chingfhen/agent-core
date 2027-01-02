from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from agent_core import apply, sync
from agent_core.targets import DEFAULT_HARNESS, HARNESSES, SKILL_ROOTS
from test_agent_core import REPOSITORY_ROOT, commit_all, initialize_repo, write_config, write_skill


class MultiHarnessSyncTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.checkout = self.root / "canonical"
        self.home = self.root / "home"
        self.home.mkdir()
        self.app_data = self.root / "AppData/Roaming"
        initialize_repo(self.checkout)
        for name in ("keep", "retire", "edited", "missing", "unsafe"):
            write_skill(self.checkout, name, "original")
        write_config(self.checkout, ["keep", "retire", "edited", "missing", "unsafe"])
        commit_all(self.checkout, "baseline")

    def publish(self, harness=DEFAULT_HARNESS):
        return sync.sync_checkout(self.checkout, self.home, harness, app_data=self.app_data)

    def target(self, harness, name):
        base = self.app_data / "devin/skills" if harness == "devin" else self.home / SKILL_ROOTS[harness]
        return base / name

    def state(self):
        return json.loads(sync.global_state_path(self.home).read_text(encoding="utf-8"))

    def test_default_publishes_only_opencode(self):
        result = sync.sync_checkout(self.checkout, self.home)
        self.assertEqual(result.harness, "opencode")
        self.assertTrue(self.target("opencode", "keep").is_dir())
        for other in HARNESSES:
            if other != "opencode":
                self.assertFalse(self.target(other, "keep").exists())

    def test_packages_selected_ambitious_execution_with_its_lookups(self):
        name = "ambitious-execution"
        source = REPOSITORY_ROOT / "skills" / name
        fixture = self.checkout / "skills" / name
        files = ("SKILL.md", "references/routes-and-lookups.md", "scripts/livebench.py",
                 "scripts/go_catalog.py", "scripts/_public_https.py")
        for path in files:
            destination = fixture / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / path, destination)
        write_config(self.checkout, ["keep", name])
        commit_all(self.checkout, "select Ambitious Execution with packaged lookups")

        self.publish("opencode")

        installed = self.target("opencode", name)
        for path in files:
            with self.subTest(path=path):
                self.assertEqual((installed / path).read_bytes(), (source / path).read_bytes())

    def test_packages_sync_contract_with_owning_skill(self):
        name = "agent-builder-sync"
        source = REPOSITORY_ROOT / "skills" / name
        fixture = self.checkout / "skills" / name
        files = ("SKILL.md", "references/remote.md", "scripts/verify-sync.py")
        for path in files:
            destination = fixture / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / path, destination)
        write_config(self.checkout, ["keep", name])
        commit_all(self.checkout, "select Sync with packaged verifier")

        for harness in HARNESSES:
            with self.subTest(harness=harness):
                self.publish(harness)
                installed = self.target(harness, name)
                for path in files:
                    self.assertEqual((installed / path).read_bytes(), (source / path).read_bytes())

    def test_consolidated_git_package_and_owned_retirement(self):
        name = "git-workflow"
        source = REPOSITORY_ROOT / "skills" / name
        fixture = self.checkout / "skills" / name
        write_skill(self.checkout, "git-stewardship", "previous")
        write_config(self.checkout, ["keep", "git-stewardship"])
        commit_all(self.checkout, "select predecessor")
        for harness in HARNESSES:
            self.publish(harness)
        files = ("SKILL.md", "scripts/verify-git-delivery.py",
                 "references/branch-lifecycle.md", "references/reconcile-and-recover.md",
                 "references/review-and-integration.md", "references/providers/github.md",
                 "references/providers/gitlab.md", "references/providers/bitbucket.md")
        for path in files:
            destination = fixture / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / path, destination)
        shutil.rmtree(self.checkout / "skills/git-stewardship")
        write_config(self.checkout, ["keep", name])
        commit_all(self.checkout, "consolidate Git skill")
        for harness in HARNESSES:
            with self.subTest(harness=harness):
                result = self.publish(harness)
                self.assertIn("git-stewardship", [p.name for p in result.removed])
                self.assertFalse(self.target(harness, "git-stewardship").exists())
                installed = self.target(harness, name)
                for path in files:
                    self.assertEqual((installed / path).read_bytes(), (source / path).read_bytes())

    def test_all_targets_safe_retirement_and_isolation(self):
        for harness in HARNESSES:
            self.publish(harness)
            custom = self.target(harness, "ocbc-work-systems")
            custom.mkdir()
            (custom / "SKILL.md").write_text("unmanaged", encoding="utf-8")
            (self.target(harness, "edited") / "SKILL.md").write_text("custom edit", encoding="utf-8")
            shutil.rmtree(self.target(harness, "missing"))
            shutil.rmtree(self.target(harness, "unsafe"))
            self.target(harness, "unsafe").write_text("not a skill directory", encoding="utf-8")

        write_skill(self.checkout, "keep", "new")
        write_config(self.checkout, ["keep"])
        commit_all(self.checkout, "retire four")
        remaining = set(HARNESSES)
        for harness in HARNESSES:
            with self.subTest(harness=harness):
                before = self.state()
                result = self.publish(harness)
                remaining.remove(harness)
                self.assertEqual([p.name for p in result.removed], ["retire"])
                self.assertEqual([p.name for p in result.cleared], ["missing"])
                self.assertEqual(len(result.warnings), 2)
                self.assertFalse(self.target(harness, "retire").exists())
                self.assertEqual((self.target(harness, "edited") / "SKILL.md").read_text(), "custom edit")
                self.assertEqual(self.target(harness, "unsafe").read_text(), "not a skill directory")
                self.assertEqual((self.target(harness, "ocbc-work-systems") / "SKILL.md").read_text(), "unmanaged")
                self.assertIn("new", (self.target(harness, "keep") / "SKILL.md").read_text())
                key = "skills" if harness == "pi" else f"{harness}_skills"
                after = self.state()
                self.assertIn("edited", after[key])
                self.assertIn("unsafe", after[key])
                self.assertNotIn("retire", after[key])
                self.assertNotIn("missing", after[key])
                for other in HARNESSES:
                    if other != harness:
                        other_key = "skills" if other == "pi" else f"{other}_skills"
                        self.assertEqual(before[other_key], after[other_key])
                for other in remaining:
                    self.assertTrue(self.target(other, "retire").exists())
                with patch.object(shutil, "copytree", side_effect=AssertionError("copied unchanged skill")), patch.object(apply, "_atomic_write", side_effect=AssertionError("rewrote unchanged state")):
                    repeat = self.publish(harness)
                self.assertEqual(repeat.removed, [])
                self.assertEqual(len(repeat.warnings), 2)

        write_config(self.checkout, ["keep", "retire"])
        commit_all(self.checkout, "reselect")
        self.publish("codex")
        self.assertTrue(self.target("codex", "retire").is_dir())
        self.assertFalse(self.target("opencode", "retire").exists())

    def test_selected_collision_receipts(self):
        target = self.target("codex", "keep")
        target.mkdir(parents=True)
        (target / "SKILL.md").write_text("unowned", encoding="utf-8")
        result = self.publish("codex")
        self.assertIn("unmanaged", result.skills[0].replacement_notice)
        (target / "SKILL.md").write_text("local edit", encoding="utf-8")
        result = self.publish("codex")
        self.assertIn("locally modified", result.skills[0].replacement_notice)

    def test_old_shared_ownership_claimed_by_codex_not_later_retired_by_pi(self):
        self.publish("pi")
        state = self.state()
        old = self.target("codex", "retire")
        old.parent.mkdir(parents=True)
        shutil.move(str(self.target("pi", "retire")), old)
        state["skills"]["retire"]["destination"] = str(old)
        state["version"] = 6
        state.pop("codex_skills")
        state.pop("claude_skills")
        sync.global_state_path(self.home).write_text(json.dumps(state), encoding="utf-8")
        result = self.publish("codex")
        self.assertTrue(any("Transferred" in warning for warning in result.warnings))
        self.assertNotIn("retire", self.state()["skills"])
        self.assertIn("retire", self.state()["codex_skills"])
        write_config(self.checkout, ["keep", "edited", "missing", "unsafe"])
        commit_all(self.checkout, "deselect retire")
        self.publish("pi")
        self.assertTrue(old.is_dir())
        self.publish("codex")
        self.assertFalse(old.exists())

    def test_historical_claude_alias_replaced_without_mutating_shared_target(self):
        self.publish("pi")
        state = self.state()
        old = self.target("codex", "keep")
        old.parent.mkdir(parents=True)
        shutil.move(str(self.target("pi", "keep")), old)
        state["skills"]["keep"]["destination"] = str(old)
        alias = self.target("claude", "keep")
        alias.parent.mkdir(parents=True)
        if os.name == "nt":
            result = subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(alias), str(old)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            alias.symlink_to(old, target_is_directory=True)
        state["aliases"]["keep"] = {"destination": str(alias), "target": str(old)}
        sync.global_state_path(self.home).write_text(json.dumps(state), encoding="utf-8")
        self.publish("codex")
        before = apply.fingerprint_directory(old)
        self.publish("claude")
        self.assertEqual(apply._entry_kind(alias), "directory")
        self.assertEqual(apply.fingerprint_directory(old), before)
        self.assertNotIn("keep", self.state()["aliases"])
        self.publish("pi")
        self.assertTrue(old.exists())
        self.assertTrue(alias.exists())

    def test_invalid_ownership_and_lock_fail_before_mutation(self):
        self.publish("opencode")
        state_file = sync.global_state_path(self.home)
        state = self.state()
        state["opencode_skills"]["retire"]["destination"] = str(self.root / "foreign")
        state_file.write_text(json.dumps(state), encoding="utf-8")
        write_config(self.checkout, ["keep"])
        commit_all(self.checkout, "deselect")
        with self.assertRaisesRegex(sync.SyncError, "Invalid opencode"):
            self.publish("opencode")
        self.assertTrue(self.target("opencode", "retire").exists())
        state_file.write_text('{"version": 7, "version": 7}', encoding="utf-8")
        with self.assertRaisesRegex(sync.SyncError, "Duplicate"):
            self.publish("opencode")
        lock = state_file.parent / "sync.lock"
        lock.mkdir()
        with self.assertRaisesRegex(sync.SyncError, "active or was interrupted"):
            self.publish("codex")
        self.assertFalse(self.target("codex", "keep").exists())

    def test_empty_transaction_left_after_cleanup_does_not_block_devin_sync(self):
        self.publish("devin")
        state_file = sync.global_state_path(self.home)
        before = state_file.read_bytes()
        transaction = state_file.parent / ("transaction-" + "a" * 32)
        transaction.mkdir()
        result = self.publish("devin")
        self.assertFalse(transaction.exists())
        self.assertEqual(state_file.read_bytes(), before)
        self.assertTrue(all(p.classification == "unchanged" for p in result.skills))
        self.assertFalse(self.target("opencode", "keep").exists())

    def test_nonempty_or_unexpected_transaction_is_preserved(self):
        self.publish("devin")
        state_file = sync.global_state_path(self.home)
        before = state_file.read_bytes()
        transaction = state_file.parent / ("transaction-" + "b" * 32)
        transaction.mkdir()
        journal = transaction / "recovery.json"
        journal.write_text("recovery evidence", encoding="utf-8")
        with self.assertRaisesRegex(sync.SyncError, "Unresolved sync transaction"):
            self.publish("opencode")
        self.assertEqual(journal.read_text(encoding="utf-8"), "recovery evidence")
        self.assertEqual(state_file.read_bytes(), before)
        self.assertFalse(self.target("opencode", "keep").exists())
        journal.unlink()
        transaction.rmdir()
        unexpected = state_file.parent / "transaction-unknown"
        unexpected.mkdir()
        with self.assertRaisesRegex(sync.SyncError, "Unresolved sync transaction"):
            self.publish("opencode")
        self.assertTrue(unexpected.is_dir())

    def test_transaction_alias_is_not_removed(self):
        self.publish("devin")
        state_dir = sync.global_state_path(self.home).parent
        target = self.root / "outside-transaction"
        target.mkdir()
        alias = state_dir / ("transaction-" + "c" * 32)
        if os.name == "nt":
            result = subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(alias), str(target)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            alias.symlink_to(target, target_is_directory=True)
        try:
            with self.assertRaisesRegex(sync.SyncError, "Unresolved sync transaction"):
                self.publish("opencode")
            self.assertTrue(alias.exists())
            self.assertTrue(target.is_dir())
        finally:
            if os.name == "nt":
                alias.rmdir()
            else:
                alias.unlink()

    def test_general_retirement_rolls_back_with_state_failure(self):
        self.publish("claude")
        before = sync.global_state_path(self.home).read_bytes()
        write_config(self.checkout, ["keep"])
        commit_all(self.checkout, "deselect")
        with patch.object(apply, "_atomic_write", side_effect=OSError("injected")), self.assertRaisesRegex(sync.SyncError, "injected"):
            self.publish("claude")
        self.assertEqual(sync.global_state_path(self.home).read_bytes(), before)
        self.assertTrue(self.target("claude", "retire").is_dir())

    def test_incomplete_rollback_keeps_recovery_and_refuses_retry(self):
        self.publish("opencode")
        target = self.target("opencode", "retire")
        write_config(self.checkout, ["keep"])
        commit_all(self.checkout, "deselect")
        replace = os.replace
        def fail_restore(source, destination):
            if Path(destination) == target and "backup" in Path(source).parts:
                raise OSError("injected restore failure")
            return replace(source, destination)
        with patch.object(sync.os, "replace", side_effect=fail_restore), patch.object(apply, "_atomic_write", side_effect=OSError("injected state failure")):
            with self.assertRaisesRegex(sync.SyncError, "rollback incomplete"):
                self.publish("opencode")
        transactions = list(sync.global_state_path(self.home).parent.glob("transaction-*"))
        self.assertEqual(len(transactions), 1)
        self.assertTrue((transactions[0] / "recovery.json").is_file())
        self.assertTrue(any(p.name == "retire" for p in (transactions[0] / "backup").rglob("retire")))
        with self.assertRaisesRegex(sync.SyncError, "Unresolved sync transaction"):
            self.publish("codex")

    def test_interrupted_state_write_rolls_back(self):
        self.publish("claude")
        before = sync.global_state_path(self.home).read_bytes()
        write_config(self.checkout, ["keep"])
        commit_all(self.checkout, "deselect")
        with patch.object(apply, "_atomic_write", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.publish("claude")
        self.assertEqual(sync.global_state_path(self.home).read_bytes(), before)
        self.assertTrue(self.target("claude", "retire").is_dir())
        self.assertEqual(list(sync.global_state_path(self.home).parent.glob("transaction-*")), [])

    def test_nonportable_name_fails_before_publication(self):
        write_skill(self.checkout, "bad_name", "invalid")
        write_config(self.checkout, ["keep", "bad_name"])
        commit_all(self.checkout, "invalid name")
        with self.assertRaisesRegex(sync.SyncError, "portable"):
            self.publish("opencode")
        self.assertFalse(self.target("opencode", "keep").exists())

    def test_local_reconciliation_timings(self):
        names = [f"fixture-{i:02}" for i in range(24)]
        for name in names:
            write_skill(self.checkout, name, "synthetic fixture")
        write_config(self.checkout, names)
        commit_all(self.checkout, "representative manifest size")
        self.publish("opencode")
        start = time.perf_counter()
        self.publish("opencode")
        unchanged = time.perf_counter() - start
        write_skill(self.checkout, names[0], "changed")
        commit_all(self.checkout, "incremental change")
        start = time.perf_counter()
        self.publish("opencode")
        incremental = time.perf_counter() - start
        print(f"Local synthetic 24-skill sync (no pull): unchanged={unchanged:.3f}s; one update={incremental:.3f}s")
