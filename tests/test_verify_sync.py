"""Outcome-level tests using disposable real Git repositories, no network."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/agent-builder-sync/scripts/verify-sync.py"


@unittest.skipUnless(shutil.which("git"), "Git required")
class VerifySyncTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.remote = root / "remote repo.git"
        self.repo = root / "context checkout"
        self.git(root, "init", "--bare", "-b", "main", str(self.remote))
        self.git(root, "init", "-b", "main", str(self.repo))
        self.git(self.repo, "config", "user.name", "Fixture")
        self.git(self.repo, "config", "user.email", "fixture@example.invalid")
        self.git(self.repo, "config", "core.autocrlf", "false")
        self.git(self.repo, "remote", "add", "origin", str(self.remote))
        (self.repo / "tasks").mkdir()
        self.task = self.repo / "tasks/task.md"
        self.task.write_text("Task\n", encoding="utf-8")
        (self.repo / "tasks/index.md").write_text("Index\n", encoding="utf-8")
        (self.repo / "other.md").write_text("Other\n", encoding="utf-8")
        self.git(self.repo, "add", ".")
        self.git(self.repo, "commit", "-m", "Initial")
        self.sha = self.git(self.repo, "rev-parse", "HEAD").strip()
        self.git(self.repo, "push", "origin", "main")

    def git(self, root, *args):
        return subprocess.run(["git", "-C", str(root), *args],
                              check=True, capture_output=True, text=True).stdout

    def invoke(self, *extra, scope=None, sha=None, url=None, ref="refs/heads/main"):
        args = [sys.executable, "-I", "-B", "-S", str(SCRIPT),
                "--repo", str(self.repo), "--remote", "origin",
                "--remote-url", str(url or self.remote), "--ref", ref,
                "--commit", sha or self.sha]
        return subprocess.run(args + (["--path", "tasks/task.md", "--path", "tasks/index.md"]
                                      if scope is None else scope) + list(extra),
                              capture_output=True, text=True, timeout=60)

    def blocked(self, result, message):
        self.assertNotEqual(0, result.returncode, result.stdout)
        self.assertIn(message, result.stderr)
        self.assertNotIn("Sync verified", result.stdout)

    def test_success_and_read_only_rerun_with_unrelated_changes(self):
        (self.repo / "other.md").write_text("Unrelated\n", encoding="utf-8")
        self.git(self.repo, "add", "other.md")
        before = self.git(self.repo, "status", "--porcelain")
        index = (self.repo / ".git/index").read_bytes()
        for _ in range(2):
            result = self.invoke()
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertIn("Published: tasks/task.md", result.stdout)
            self.assertIn("No unpublished changes in Sync scope", result.stdout)
            self.assertIn(self.sha, result.stdout)
        self.assertEqual(index, (self.repo / ".git/index").read_bytes())
        self.assertEqual(before, self.git(self.repo, "status", "--porcelain"))

    def test_dirty_task_and_staged_task_block(self):
        self.task.write_text("Changed\n", encoding="utf-8")
        self.blocked(self.invoke(), "Scope has")
        self.git(self.repo, "add", "tasks/task.md")
        self.blocked(self.invoke(), "Scope has")

    def test_unpublished_commit_blocks(self):
        self.task.write_text("Unpublished\n", encoding="utf-8")
        self.git(self.repo, "commit", "-am", "Unpublished")
        intended = self.git(self.repo, "rev-parse", "HEAD").strip()
        self.blocked(self.invoke(sha=intended), "Remote branch does not equal")
        self.blocked(self.invoke(), "HEAD differs")

    def test_wrong_destination_and_missing_ref(self):
        self.blocked(self.invoke(url=self.remote.parent / "wrong.git"), "Push destination differs")
        self.blocked(self.invoke(ref="refs/heads/absent"), "ls-remote failed")
        self.git(self.repo, "remote", "set-url", "--add", "--push", "origin", str(self.remote))
        self.git(self.repo, "remote", "set-url", "--add", "--push", "origin",
                 str(self.remote.parent / "wrong.git"))
        self.blocked(self.invoke(), "multiple endpoints")

    def test_invalid_scope_and_missing_file(self):
        self.blocked(self.invoke(scope=[]), "unique repo-relative")
        self.blocked(self.invoke(scope=["--path", "../outside"]), "unique repo-relative")
        self.blocked(self.invoke(scope=["--path", "tasks"]), "Not a regular tracked file")
        self.blocked(self.invoke(scope=["--path", "tasks/typo.md"]), "declared file state")

    def test_hidden_index_state_blocks(self):
        for flag in ("assume-unchanged", "skip-worktree"):
            self.git(self.repo, "update-index", "--" + flag, "tasks/task.md")
            self.blocked(self.invoke(), "skip-worktree or assume-unchanged")
            self.git(self.repo, "update-index", "--no-" + flag, "tasks/task.md")

    def test_published_deletion_and_reappearance(self):
        self.git(self.repo, "rm", "tasks/task.md")
        self.git(self.repo, "commit", "-m", "Delete")
        self.git(self.repo, "push", "origin", "main")
        sha = self.git(self.repo, "rev-parse", "HEAD").strip()
        scope = ["--deleted", "tasks/task.md", "--path", "tasks/index.md"]
        result = self.invoke(scope=scope, sha=sha)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("Deletion published: tasks/task.md", result.stdout)
        self.task.write_text("Local only\n", encoding="utf-8")
        self.blocked(self.invoke(scope=scope, sha=sha), "still exists")

    def test_remote_advance_blocks_even_if_scope_unchanged(self):
        self.git(self.repo, "commit", "--allow-empty", "-m", "Other remote change")
        self.git(self.repo, "push", "origin", "main")
        self.blocked(self.invoke(), "Remote branch does not equal")

    def test_unrelated_local_commit_does_not_block(self):
        (self.repo / "other.md").write_text("Local\n", encoding="utf-8")
        self.git(self.repo, "commit", "-am", "Unrelated local")
        result = self.invoke()
        self.assertEqual(0, result.returncode, result.stderr)

    def test_fetch_url_is_not_used_as_push_destination(self):
        self.git(self.repo, "remote", "set-url", "--push", "origin", str(self.remote))
        self.git(self.repo, "remote", "set-url", "origin", str(self.remote.parent / "wrong.git"))
        result = self.invoke()
        self.assertEqual(0, result.returncode, result.stderr)


if __name__ == "__main__":
    unittest.main()
