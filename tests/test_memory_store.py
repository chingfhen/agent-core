"""Synthetic filesystem tests for cooperative task/index checkpoints."""
from concurrent.futures import ThreadPoolExecutor
import errno
import os
from pathlib import Path
import stat
import struct
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

from agent_core.memory import store
from agent_core.memory.scope import Scope


@unittest.skipUnless(sys.platform.startswith("linux") or os.name == "nt", "unsupported platform")
class CheckpointTests(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(sandbox.cleanup)
        workspace = Path(sandbox.name)
        self.root = workspace / "tâsks here"
        self.root.mkdir()
        self.scope = Scope({"workspace": str(workspace), "project": "test",
                            "roots": {"tasks": str(self.root)}})
        self.task = self.root / "month" / "first.md"
        self.task.parent.mkdir()
        self.index = self.root / "Index.md"
        self.task.write_bytes(b"draft\r\n")
        self.index.write_bytes(b"first\n")
        self.pair = [(self.scope.read("tasks/month/first.md"), b"saved\r\n"),
                     (self.scope.read("tasks/Index.md"), b"first updated\n")]

    def assert_files(self, task, index):
        self.assertEqual(self.task.read_bytes(), task)
        self.assertEqual(self.index.read_bytes(), index)
        self.assertEqual(set(self.root.iterdir()), {self.task.parent, self.index})
        self.assertEqual(set(self.task.parent.iterdir()), {self.task})

    @unittest.skipUnless(os.name == "nt", "Windows replacement")
    def test_windows_replace_preserves_staged_identity_and_access(self):
        stage = self.task.parent / "staged"
        stage.write_bytes(b"saved\r\n")
        original = store._access(self.task, self.task.lstat())
        staged = stage.lstat()
        self.assertTrue(store._stage_access_matches(original, store._access(stage, staged)))
        store._replace(stage, self.task)
        current = self.task.lstat()
        self.assertEqual(self.task.read_bytes(), b"saved\r\n")
        self.assertTrue(os.path.samestat(staged, current), "replacement identity changed")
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
        a, b = details(original), details(actual)
        self.assertTrue(store._windows_replacement_access(original, actual),
                        f"Security conversion: {a[:3]} -> {b[:3]}, "
                        f"ACE payload equal: {[x == y for x, y in zip(a[3], b[3])]}")
        # A change in an ACE's mask must not qualify as an inheritance conversion.
        changed = bytearray(actual)
        dacl = struct.unpack_from("<I", actual, 16)[0]
        changed[dacl + 12] ^= 1
        self.assertFalse(store._windows_replacement_access(original, bytes(changed)))
        # The next edit of the same file must also work after conversion.
        source = self.scope.read("tasks/month/first.md")
        result = store.commit(self.scope, [(source, b"saved again\n")])
        self.assertEqual(result["status"], "complete", result)
        self.assertEqual(self.task.read_bytes(), b"saved again\n")


    def test_shared_root_serializes_distinct_tasks_and_stale_loser_cannot_land(self):
        other = self.root / "second.md"
        other.write_bytes(b"other")
        second = [(self.scope.read("tasks/second.md"), b"changed"),
                  (self.pair[1][0], b"first\nsecond\n")]
        started, release = threading.Event(), threading.Event()
        replace = store._replace

        def wait_before_first_replace(stage, path):
            if path == self.task:
                started.set()
                self.assertTrue(release.wait(5))
            replace(stage, path)

        with patch.object(store, "_replace", wait_before_first_replace), \
                ThreadPoolExecutor(max_workers=1) as pool:
            writer = pool.submit(store.commit, self.scope, self.pair)
            try:
                self.assertTrue(started.wait(5))
                with patch.object(store, "_WAIT", 0):
                    busy = store.commit(self.scope, second)
                self.assertEqual(busy["status"], "refused")
                self.assertEqual(other.read_bytes(), b"other")
            finally:
                release.set()
            self.assertEqual(writer.result()["status"], "complete")
        stale = store.commit(self.scope, second)
        self.assertEqual(stale["status"], "conflict")
        self.assertEqual(other.read_bytes(), b"other")
        self.assertEqual(self.index.read_bytes(), self.pair[1][1])

    def test_stale_task_blocks_index_only_repair(self):
        task = self.pair[0][0]
        self.task.write_bytes(b"newer")
        result = store.commit(self.scope, [(task, task.raw), self.pair[1]])
        self.assertEqual(result["status"], "conflict")
        self.assertEqual(result["effects"][0]["revision"], self.scope.read(task.locator).revision)
        self.assert_files(b"newer", b"first\n")

    def test_unchanged_index_is_guarded_after_staging_even_for_identical_replacement(self):
        index = self.pair[1][0]
        sync = os.fsync

        def swap_index(fd):
            sync(fd)
            scratch = self.root / "new"
            scratch.write_bytes(index.raw)
            scratch.replace(self.index)

        with patch.object(os, "fsync", swap_index):
            result = store.commit(self.scope, [self.pair[0], (index, index.raw)])
        self.assertEqual(result["status"], "conflict")
        self.assert_files(b"draft\r\n", index.raw)

    def test_replaced_staging_file_is_neither_published_nor_removed(self):
        verify = store._verify_stage

        def swap_stage(target):
            verify(target)
            scratch = self.root / "other"
            scratch.write_bytes(b"another writer")
            scratch.replace(target.stage)

        with patch.object(store, "_verify_stage", swap_stage):
            result = store.commit(self.scope, self.pair[:1])
        self.assertEqual(result["status"], "refused")
        self.assertEqual(self.task.read_bytes(), self.pair[0][0].raw)
        self.assertEqual([p.read_bytes() for p in self.task.parent.iterdir() if p != self.task],
                         [b"another writer"])

    def test_out_of_scope_source_is_not_disclosed(self):
        private = self.root.parent / "private.md"
        private.write_bytes(b"unrelated")
        source = store.Source("tasks/../private.md", private, private.read_bytes())
        result = store.commit(self.scope, [(source, b"changed")])
        self.assertEqual(result["status"], "refused")
        self.assertNotIn("private", repr(result))
        self.assertEqual(private.read_bytes(), b"unrelated")

    def test_index_failure_then_scoped_repair_and_no_churn(self):
        replace = store._replace

        def fail_index(stage, path):
            if path == self.index:
                raise PermissionError("outside/private/path")
            replace(stage, path)

        with patch.object(store, "_replace", fail_index):
            result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "partial")
        self.assertNotIn("private", repr(result))
        self.assertEqual([e["status"] for e in result["effects"]], ["written", "not_written"])
        self.assert_files(b"saved\r\n", b"first\n")
        task = self.scope.read(self.pair[0][0].locator)
        saved = self.task.stat()
        result = store.commit(self.scope, [(task, task.raw), self.pair[1]])
        self.assertEqual(result["status"], "complete")
        self.assertTrue(os.path.samestat(saved, self.task.stat()))
        self.assert_files(task.raw, self.pair[1][1])
        index = self.scope.read(self.pair[1][0].locator)
        with patch.object(store, "_replace", side_effect=AssertionError("unexpected rewrite")):
            result = store.commit(self.scope, [(task, task.raw), (index, index.raw)])
        self.assertEqual(result["status"], "no_change")
        self.assertEqual([e["status"] for e in result["effects"]], ["no_change", "no_change"])

    def test_ambiguous_replace_is_inspected_without_replay(self):
        replace = store._replace

        def raise_after_replace(stage, path):
            replace(stage, path)
            raise OSError

        with patch.object(store, "_replace", raise_after_replace):
            result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["effects"][0]["status"], "written")
        self.assert_files(b"saved\r\n", b"first\n")

    def test_independent_task_edit_after_replacement_stops_navigation(self):
        replace = store._replace

        def advance_task(stage, path):
            replace(stage, path)
            self.task.write_bytes(b"advanced")

        with patch.object(store, "_replace", advance_task):
            result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "unknown")
        self.assertEqual(result["effects"][0]["status"], "unknown")
        self.assert_files(b"advanced", b"first\n")

    def test_index_changes_after_task_replace(self):
        replace = store._replace

        def advance_index(stage, path):
            replace(stage, path)
            self.index.write_bytes(b"concurrent edit")

        with patch.object(store, "_replace", advance_index):
            result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["effects"][1]["status"], "conflict")
        self.assert_files(b"saved\r\n", b"concurrent edit")

    def test_hardlink_on_index_denies_pair(self):
        other = self.root.parent / "other"
        os.link(self.index, other)
        result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "refused")
        self.assert_files(b"draft\r\n", b"first\n")

    @unittest.skipUnless(sys.platform.startswith("linux"), "POSIX symlink")
    def test_redirected_parent_is_not_followed(self):
        outside = self.root.parent / "private"
        self.task.parent.rename(outside)
        self.task.parent.symlink_to(outside, target_is_directory=True)
        result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "refused")
        self.assertNotIn("private", repr(result))
        self.assertEqual((outside / self.task.name).read_bytes(), b"draft\r\n")
        self.assertEqual(self.index.read_bytes(), b"first\n")

    def test_read_only_index_blocks_pair_before_writing(self):
        self.index.chmod(0o444)
        self.addCleanup(self.index.chmod, 0o600)
        result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "refused")
        self.assert_files(b"draft\r\n", b"first\n")

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux POSIX ACL")
    def test_access_acl_owner_and_mode_preserved_or_pair_refused(self):
        # Extended POSIX ACL with a named user and a group mask.
        entries = [(1, 6, -1), (2, 4, 12345), (4, 0, -1), (16, 4, -1), (32, 0, -1)]
        acl = struct.pack("<I", 2) + b"".join(struct.pack("<HHi", *item) for item in entries)
        name = "system.posix_acl_access"
        try:
            os.setxattr(self.index, name, acl)
        except OSError as error:
            if error.errno in (errno.ENOTSUP, errno.EPERM):
                self.skipTest("ACL unavailable")
            raise
        self.task.chmod(0o640)
        previous = self.index.stat()
        with patch.object(os, "setxattr", side_effect=PermissionError):
            self.assertEqual(store.commit(self.scope, self.pair)["status"], "refused")
        self.assert_files(b"draft\r\n", b"first\n")
        result = store.commit(self.scope, self.pair)
        self.assertEqual(result["status"], "complete")
        current = self.index.stat()
        self.assertEqual((current.st_uid, current.st_gid, current.st_mode),
                         (previous.st_uid, previous.st_gid, previous.st_mode))
        self.assertEqual(os.getxattr(self.index, name), acl)
        self.assertEqual(stat.S_IMODE(self.task.stat().st_mode), 0o640)
