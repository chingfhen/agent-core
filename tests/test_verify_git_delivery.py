"""Fixtures for the independent Git delivery contract; no real provider writes."""
import contextlib
import importlib.util
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "skills/git-workflow/scripts/verify-git-delivery.py"
spec = importlib.util.spec_from_file_location("verify_git_delivery", SCRIPT)
delivery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(delivery)


@unittest.skipUnless(shutil.which("git"), "Git required for local fixture")
class GitDeliveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root / "checkout"
        self.remote = self.root / "remote.git"
        self.repo.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.git("init", "--bare", str(self.remote))
        (self.repo / "app.py").write_text("first\n", encoding="utf-8")
        (self.repo / ".gitignore").write_text("ignored.txt\n", encoding="utf-8")
        self.git("add", "app.py", ".gitignore")
        self.git("commit", "-m", "first")
        self.sha = self.git("rev-parse", "HEAD").strip()
        self.url = self.remote.resolve().as_posix()
        self.git("remote", "add", "origin", self.url)
        self.git("push", "origin", "HEAD:refs/heads/main")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True).stdout

    def args(self, **overrides):
        opts = dict(repo=str(self.repo), remote="origin", remote_url=self.url,
                    ref="refs/heads/main", commit=self.sha)
        opts.update(overrides)
        flags = []
        for key, value in opts.items():
            if isinstance(value, list):
                for v in value:
                    flags.extend(["--" + key.replace("_", "-"), str(v)])
            elif value is not None:
                flags.extend(["--" + key.replace("_", "-"), str(value)])
        return flags

    def cli(self, **kwargs):
        return subprocess.run([sys.executable, str(SCRIPT), *self.args(**kwargs)],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                              timeout=30)

    def assert_blocked(self, result, message):
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertNotIn("Git delivery verified", result.stdout)
        self.assertIn(message, result.stderr)

    def test_exact_delivery_and_read_only(self):
        before = self.git("status", "--porcelain")
        r = self.cli()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Git delivery verified", r.stdout)
        self.assertIn(self.sha, r.stdout)
        self.assertEqual(before, self.git("status", "--porcelain"))
        self.assertEqual(self.sha, self.git("rev-parse", "HEAD").strip())

    def test_wrong_destination(self):
        self.assert_blocked(self.cli(remote_url=(self.root / "elsewhere.git").as_posix()),
                            "Actual push destination differs")

    def test_wrong_ref(self):
        self.assert_blocked(self.cli(ref="main"), "full refs/heads/")
        self.assert_blocked(self.cli(ref="refs/heads/missing"), "Git ls-remote failed")

    def test_wrong_checkout(self):
        sub = self.repo / "sub"
        sub.mkdir()
        self.assert_blocked(self.cli(repo=str(sub)), "exact checkout root")

    def test_in_scope_dirty_and_untracked(self):
        (self.repo / "app.py").write_text("different\n", encoding="utf-8")
        self.assert_blocked(self.cli(), "Unpublished")
        self.git("add", "app.py")
        self.assert_blocked(self.cli(), "Unpublished")
        self.git("restore", "--staged", "--worktree", "app.py")
        (self.repo / "new.py").write_text("new\n", encoding="utf-8")
        self.assert_blocked(self.cli(), "Unpublished")

    def test_explicit_scope_and_ignored_file(self):
        (self.repo / "unrelated.txt").write_text("protected\n", encoding="utf-8")
        (self.repo / "ignored.txt").write_text("build\n", encoding="utf-8")
        self.assertEqual(self.cli(path=["app.py"]).returncode, 0)
        self.assert_blocked(self.cli(path=["ignored.txt"]), "including ignored selected paths")
        self.assert_blocked(self.cli(path=["../app.py"]), "repository-relative")

    def test_hidden_index_entries(self):
        self.git("update-index", "--assume-unchanged", "app.py")
        self.assert_blocked(self.cli(), "assume-unchanged")

    def test_unpublished_commit_and_stale_remote(self):
        (self.repo / "app.py").write_text("second\n", encoding="utf-8")
        self.git("commit", "-am", "second")
        new = self.git("rev-parse", "HEAD").strip()
        self.assert_blocked(self.cli(), "HEAD differs")
        self.assert_blocked(self.cli(commit=new), "Live remote branch differs")
        self.git("push", "origin", "HEAD:refs/heads/main")
        self.assertEqual(self.cli(commit=new).returncode, 0)

    def test_multiple_push_endpoints(self):
        self.git("remote", "set-url", "--add", "--push", "origin", self.url)
        self.git("remote", "set-url", "--add", "--push", "origin", self.url + "-2")
        self.assert_blocked(self.cli(), "multiple endpoints")

    def test_incomplete_pr_input_is_not_a_branch_success(self):
        self.assert_blocked(self.cli(pr=42), "PR proof requires")

    def test_pr_delivery_entire_verifier_checks_source_and_blocks_bad_review(self):
        url = "https://github.com/owner/code.git"
        self.git("remote", "set-url", "origin", url)
        self.git("switch", "-c", "feature")
        args = delivery.parser().parse_args(self.args(
            remote_url=url, ref="refs/heads/feature", pr=42, target_url=url, target_ref="refs/heads/main", pr_state="draft"))
        payload = {"number": 42, "head": {"repo": {"full_name": "owner/code"},
                                          "ref": "feature", "sha": self.sha},
                   "base": {"repo": {"full_name": "owner/code"}, "ref": "main"},
                   "html_url": "https://github.com/owner/code/pull/42",
                   "state": "open", "draft": True, "merged": False}
        with mock.patch.object(delivery, "check_remote") as remote, \
                mock.patch.object(delivery, "read_pr", return_value=payload), \
                contextlib.redirect_stdout(io.StringIO()) as receipt:
            delivery.verify(args)
            remote.assert_called_once_with(self.repo.resolve(), url, "refs/heads/feature", self.sha)
            self.assertIn("Git delivery verified", receipt.getvalue())
            self.assertIn("PR #42", receipt.getvalue())
        payload["head"]["sha"] = "e" * 40
        with mock.patch.object(delivery, "check_remote"), \
                mock.patch.object(delivery, "read_pr", return_value=payload), \
                contextlib.redirect_stdout(io.StringIO()) as receipt, \
                contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(delivery.Blocked):
                delivery.verify(args)
            self.assertEqual(receipt.getvalue(), "")

    def test_modified_git_environment_blocks(self):
        with mock.patch.dict(os.environ, {"GIT_INDEX_FILE": str(self.root / "fake")}):
            self.assert_blocked(self.cli(), "Git environment overrides")


class GitHubEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.sha = "a" * 40
        self.merge = "b" * 40
        self.source = "owner/code"
        self.target = "owner/code"
        self.payload = {
            "number": 42, "head": {"repo": {"full_name": self.source},
                                   "ref": "feature", "sha": self.sha},
            "base": {"repo": {"full_name": self.target}, "ref": "main"},
            "html_url": "https://github.com/owner/code/pull/42",
            "state": "open", "draft": True, "merged": False, "merge_commit_sha": None,
        }

    def args(self, state="draft"):
        argv = ["--repo", ".", "--remote", "origin", "--remote-url",
                "https://github.com/owner/code.git", "--ref", "refs/heads/feature",
                "--commit", self.sha, "--pr", "42", "--target-url",
                "https://github.com/owner/code.git", "--target-ref", "refs/heads/main",
                "--pr-state", state]
        if state == "merged":
            argv.extend(["--integration-commit", self.merge])
        return delivery.parser().parse_args(argv)

    def check(self, state="draft"):
        with mock.patch.object(delivery, "read_pr", return_value=self.payload):
            return delivery.check_pr(Path("."), self.args(state), self.source, self.target)

    def test_draft_and_open(self):
        self.assertEqual(self.check()[1], "draft")
        self.assertEqual(self.check("open")[1], "draft")

    def test_wrong_head_and_target(self):
        self.payload["head"]["sha"] = "c" * 40
        with self.assertRaisesRegex(delivery.Blocked, "source revision"):
            self.check()
        self.payload["head"]["sha"] = self.sha
        self.payload["base"]["ref"] = "elsewhere"
        with self.assertRaisesRegex(delivery.Blocked, "target differs"):
            self.check()

    def test_wrong_source_repo(self):
        self.payload["head"]["repo"]["full_name"] = "other/code"
        with self.assertRaises(delivery.Blocked):
            self.check()

    def test_ready_and_missing_state(self):
        with self.assertRaisesRegex(delivery.Blocked, "not ready"):
            self.check("ready")
        self.payload["draft"] = False
        self.assertEqual(self.check("ready")[1], "ready")
        del self.payload["merged"]
        with self.assertRaisesRegex(delivery.Blocked, "missing"):
            self.check("ready")

    def test_merge_requires_actual_integration(self):
        with self.assertRaisesRegex(delivery.Blocked, "not merged"):
            self.check("merged")
        self.payload.update(state="closed", draft=False, merged=True,
                            merge_commit_sha=self.merge)
        self.assertEqual(self.check("merged")[1], "merged")
        self.payload["merge_commit_sha"] = "c" * 40
        with self.assertRaisesRegex(delivery.Blocked, "not merged"):
            self.check("merged")

    def test_host_response_not_a_claimed_receipt(self):
        with mock.patch.object(delivery, "run", return_value=b'{"number": 42}') as run:
            self.assertEqual(delivery.read_pr(Path("."), self.target, 42), {"number": 42})
            self.assertEqual(run.call_args.args[0],
                             ["gh", "api", "--hostname", "github.com", "repos/owner/code/pulls/42"])


if __name__ == "__main__":
    unittest.main()
