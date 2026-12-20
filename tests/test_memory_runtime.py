import concurrent.futures
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import time
import unittest
from unittest import mock

from agent_core.memory import runtime
from agent_core.memory.scope import Refused, Scope


def metrics(**overrides):
    return {
        "operation": "search",
        "route": "indexed",
        "status": "complete",
        "duration_ms": 11.5,
        "refresh_ms": 3.125,
        "count": 2,
        "output_bytes": 152,
        "warnings": 1,
        "fallback": "none",
        "rebuilds": 0,
        "truncated": False,
        "version": 1,
        **overrides,
    }


def write_observation(directory, index):
    try:
        runtime.observe(directory, metrics(count=index))
    except Refused:
        return None
    return index


class RuntimePlatformTests(unittest.TestCase):
    def test_unsupported_permission_boundary_refuses(self):
        with mock.patch.object(runtime, "_supported", return_value=False):
            with self.assertRaisesRegex(Refused, "^unsafe or unavailable runtime storage$"):
                runtime.approved(None, str(Path.cwd() / ".agent-builder"))
            with self.assertRaisesRegex(Refused, "^runtime diagnostics unavailable$"):
                runtime.summary(Path.cwd() / ".agent-builder")


@unittest.skipUnless(runtime.fcntl and runtime._supported(), "requires Linux permissions and flock")
class RuntimeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.workspace = self.root / "workspace"
        self.workspace.mkdir()
        tasks = self.workspace / "tasks"
        tasks.mkdir()
        self.scope = Scope({
            "workspace": str(self.workspace), "project": "example", "roots": {"tasks": str(tasks)},
        })
        self.directory = self.workspace / ".agent-builder"
        self.directory.mkdir(mode=0o700)
        git_env = mock.patch.dict(os.environ, {
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": str(self.root / "missing-global-config"),
        })
        git_env.start()
        self.addCleanup(git_env.stop)

    def approved(self):
        return runtime.approved(self.scope, str(self.directory))

    def assert_refused(self, value=None):
        with self.assertRaisesRegex(Refused, "^unsafe or unavailable runtime storage$"):
            runtime.approved(self.scope, str(self.directory) if value is None else value)

    def git(self, where, *args):
        return subprocess.run(
            ["git", "-C", str(where), *args], check=True, capture_output=True,
        )

    def init_git(self, where):
        if not shutil.which("git"):
            self.skipTest("Git unavailable")
        self.git(where, "init", "--quiet", "--template=")

    def test_existing_approved_non_git_storage_and_read_only_summary(self):
        self.assertEqual(self.approved(), self.directory)
        self.assertEqual(runtime.summary(self.directory)["observations"], 0)
        self.assertEqual(list(self.directory.iterdir()), [])
        self.assert_refused(".agent-builder")
        self.assert_refused(str(self.workspace))
        self.directory.rmdir()
        self.assert_refused()
        self.assertFalse(self.directory.exists())

    def test_runtime_directory_permissions_and_unsafe_parent(self):
        self.directory.chmod(0o750)
        self.assert_refused()
        self.directory.chmod(0o700)
        self.workspace.chmod(0o777)
        self.assert_refused()
        self.workspace.chmod(0o755)
        self.assertEqual(self.approved(), self.directory)

    def test_symlinked_runtime_and_case_alias_are_refused(self):
        self.directory.rmdir()
        other = self.root / "other"
        other.mkdir(mode=0o700)
        self.directory.symlink_to(other, target_is_directory=True)
        self.assert_refused()
        self.directory.unlink()
        self.directory.mkdir(mode=0o700)
        (self.workspace / ".Agent-Builder").mkdir(mode=0o700)
        self.assert_refused()

    def test_unsafe_entries_and_sqlite_sidecar_redirects(self):
        protected = self.root / "protected"
        protected.touch(mode=0o600)
        for name in ("search.sqlite3", "search.sqlite3-journal", "search.sqlite3-wal",
                     "search.sqlite3-shm", "observations.json", "observations.tmp"):
            with self.subTest(name=name):
                entry = self.directory / name
                entry.symlink_to(protected)
                self.assert_refused()
                entry.unlink()
        entry = self.directory / "search.sqlite3"
        os.link(protected, entry)
        self.assert_refused()
        entry.unlink()
        entry.touch(mode=0o660)
        entry.chmod(0o660)
        self.assert_refused()
        entry.unlink()
        entry = self.directory / "Search.sqlite3"
        entry.touch(mode=0o600)
        self.assert_refused()
        entry.unlink()
        os.mkfifo(entry, 0o600)
        self.assert_refused()
        self.assertEqual(protected.read_bytes(), b"")

    def test_private_sqlite_delete_journal_is_accepted(self):
        db = self.directory / "search.sqlite3"
        db.touch(mode=0o600)
        conn = sqlite3.connect(db)
        self.addCleanup(conn.close)
        conn.execute("PRAGMA journal_mode=DELETE")
        conn.execute("CREATE TABLE fixture (value INTEGER)")
        conn.execute("INSERT INTO fixture VALUES (1)")
        journal = self.directory / "search.sqlite3-journal"
        self.assertTrue(journal.exists())
        self.assertEqual(journal.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.approved(), self.directory)
        conn.rollback()

    def test_git_rejects_unexcluded_negated_and_force_tracked_paths(self):
        self.init_git(self.workspace)
        self.assert_refused()
        excludes = self.workspace / ".git/info/exclude"
        excludes.parent.mkdir(exist_ok=True)
        excludes.write_text("/.agent-builder/\n", encoding="utf-8")
        self.assertEqual(self.approved(), self.directory)
        gitignore = self.workspace / ".gitignore"
        gitignore.write_text("!/.agent-builder/\n", encoding="utf-8")
        self.assert_refused()
        gitignore.unlink()
        tracked = self.directory / "already-staged"
        tracked.touch(mode=0o600)
        self.git(self.workspace, "add", "--force", "--", ".agent-builder/already-staged")
        tracked.unlink()
        self.assert_refused()
        self.assertEqual(excludes.read_text(encoding="utf-8"), "/.agent-builder/\n")

    def test_git_reports_unavailable_verification_and_redirected_index(self):
        self.init_git(self.workspace)
        (self.workspace / ".gitignore").write_text("/.agent-builder/\n", encoding="utf-8")
        with mock.patch.dict(os.environ, {"PATH": ""}):
            self.assert_refused()
        with mock.patch.dict(os.environ, {"GIT_INDEX_FILE": str(self.root / "empty-index")}):
            self.assert_refused()

    def test_git_rejects_case_aliased_tracked_entries(self):
        self.init_git(self.workspace)
        (self.workspace / ".gitignore").write_text("/.agent-builder/\n", encoding="utf-8")
        alias = self.workspace / ".Agent-Builder"
        alias.mkdir(mode=0o700)
        (alias / "Search.sqlite3").touch(mode=0o600)
        self.git(self.workspace, "add", "--", ".Agent-Builder/Search.sqlite3")
        (alias / "Search.sqlite3").unlink()
        alias.rmdir()
        self.assert_refused()

    def test_nested_workspace_must_be_excluded_from_each_containing_git_root(self):
        self.init_git(self.root)
        ignores = self.root / ".gitignore"
        ignores.write_text("/.agent-builder/\n", encoding="utf-8")
        self.assert_refused()
        ignores.write_text("/workspace/.agent-builder/\n", encoding="utf-8")
        self.assertEqual(self.approved(), self.directory)
        self.init_git(self.workspace)
        self.assert_refused()
        excludes = self.workspace / ".git/info/exclude"
        excludes.parent.mkdir(exist_ok=True)
        excludes.write_text("/.agent-builder/\n", encoding="utf-8")
        self.assertEqual(self.approved(), self.directory)
        ignores.unlink()
        self.assert_refused()

    def test_git_worktree_marker_is_checked(self):
        repo = self.root / "repo"
        repo.mkdir()
        self.init_git(repo)
        self.git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "commit", "--quiet", "--allow-empty", "--message", "fixture")
        self.directory.rmdir()
        (self.workspace / "tasks").rmdir()
        self.workspace.rmdir()
        self.git(repo, "worktree", "add", "--quiet", "--detach", str(self.workspace))
        (self.workspace / "tasks").mkdir()
        self.directory.mkdir(mode=0o700)
        self.assertTrue((self.workspace / ".git").is_file())
        self.assert_refused()
        (self.workspace / ".gitignore").write_text("/.agent-builder/\n", encoding="utf-8")
        self.assertEqual(self.approved(), self.directory)

    def test_observations_are_bounded_and_store_only_approved_metrics(self):
        self.approved()
        for index in range(runtime._MAX_OBSERVATIONS + 9):
            runtime.observe(self.directory, metrics(
                count=index, route="fallback", fallback="weak", truncated=True,
                query="private-query", body="private-body", path="private-path",
            ))
        data = self.directory / "observations.json"
        raw = data.read_bytes()
        self.assertNotIn(b"private-", raw)
        self.assertLessEqual(len(raw), runtime._MAX_BYTES)
        values = json.loads(raw)
        self.assertEqual(values[0]["count"], 9)
        retained = runtime._MAX_OBSERVATIONS
        self.assertEqual(len(values), retained)
        self.assertEqual(set(values[0]), set(metrics()))
        result = runtime.summary(self.directory)
        self.assertEqual(result["operations"], {"search": retained})
        self.assertEqual(result["routes"], {"fallback": retained})
        self.assertEqual(result["fallbacks"], {"weak": retained})
        self.assertEqual(result["statuses"], {"complete": retained})
        self.assertEqual(result["truncated"], retained)
        self.assertEqual(result["duration_ms"], retained * 11.5)
        self.assertEqual(result["refresh_ms"], retained * 3.125)
        self.assertEqual(result["count"], sum(range(9, retained + 9)))
        self.assertEqual({path.name for path in self.directory.iterdir()},
                         {"observations.json", "observations.lock"})
        self.assertEqual(self.approved(), self.directory)

    def test_invalid_metrics_and_oversized_or_redirected_diagnostics(self):
        for invalid in (
            metrics(status="/private/path"), metrics(warnings=["private text"]),
            metrics(version=True), metrics(duration_ms=float("nan")),
        ):
            with self.assertRaisesRegex(Refused, "^runtime diagnostics unavailable$"):
                runtime.observe(self.directory, invalid)
        self.assertEqual(list(self.directory.iterdir()), [])
        data = self.directory / "observations.json"
        data.touch(mode=0o600)
        with data.open("wb") as stream:
            stream.truncate(runtime._MAX_BYTES + 1)
        with self.assertRaises(Refused):
            runtime.summary(self.directory)
        runtime.observe(self.directory, metrics())
        self.assertEqual(runtime.summary(self.directory)["observations"], 1)
        data.unlink()
        protected = self.root / "protected"
        protected.touch(mode=0o600)
        data.symlink_to(protected)
        with self.assertRaises(Refused):
            runtime.observe(self.directory, metrics())
        self.assertEqual(protected.read_bytes(), b"")

    def test_concurrent_successful_observations_are_preserved(self):
        indexes = range(1, 65)
        with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:
            writes = list(pool.map(write_observation, [self.directory] * len(indexes), indexes))
        saved = [index for index in writes if index is not None]
        self.assertGreater(len(saved), 1)
        result = runtime.summary(self.directory)
        self.assertEqual(result["observations"], len(saved))
        self.assertEqual(result["count"], sum(saved))

    def test_contention_is_bounded_and_summary_does_not_wait_for_writers(self):
        fd = os.open(self.directory / "observations.lock", os.O_CREAT | os.O_RDWR, 0o600)
        try:
            runtime.fcntl.flock(fd, runtime.fcntl.LOCK_EX | runtime.fcntl.LOCK_NB)
            start = time.monotonic()
            with self.assertRaisesRegex(Refused, "^runtime diagnostics unavailable$"):
                runtime.observe(self.directory, metrics())
            self.assertEqual(runtime.summary(self.directory)["observations"], 0)
            self.assertLess(time.monotonic() - start, 1)
        finally:
            os.close(fd)
        runtime.observe(self.directory, metrics())
        self.assertEqual(runtime.summary(self.directory)["observations"], 1)
