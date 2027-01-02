#!/usr/bin/env python3
"""Read-only proof of an explicitly scoped Git branch or GitHub PR delivery."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit


class Blocked(Exception):
    """A required observation is missing or differs from the intended outcome."""


def run(command, repo, label, timeout=10):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0",
               GCM_INTERACTIVE="Never", GIT_NO_REPLACE_OBJECTS="1",
               GIT_NO_LAZY_FETCH="1", GH_PROMPT_DISABLED="1",
               GH_NO_UPDATE_NOTIFIER="1", GH_PAGER="cat")
    try:
        result = subprocess.run(command, cwd=repo, env=env, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        raise Blocked(f"{label} unavailable or timed out") from None
    if result.returncode:
        # Diagnostics can contain credentials; do not echo them.
        raise Blocked(f"{label} failed (exit {result.returncode})")
    return result.stdout


def git(repo, *args, timeout=10):
    return run(["git", "-c", "core.fsmonitor=false", "--literal-pathspecs", *args],
               repo, f"Git {args[0]}", timeout)


def text(data):
    return data.decode("utf-8", errors="strict").rstrip("\n").rstrip("\r")


def full_sha(value):
    return bool(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", value or ""))


def valid_path(path):
    return (path and not any(ord(c) < 32 or ord(c) == 127 for c in path)
            and "\\" not in path and ":" not in path
            and all(p.casefold() not in ("", ".", "..", ".git") for p in path.split("/")))


def safe_url(url):
    if not url or any(ord(c) < 32 or ord(c) == 127 for c in url) or url.startswith("-"):
        return False
    if Path(url).is_absolute():
        return True
    if "://" in url:
        p = urlsplit(url)
        return (p.scheme in ("https", "ssh", "file")
                and (p.hostname or p.scheme == "file") and not p.password
                and not p.query and not p.fragment
                and (p.scheme == "ssh" or p.username is None))
    return bool(re.fullmatch(r"[A-Za-z0-9._-]+@[A-Za-z0-9.-]+:[A-Za-z0-9._/-]+", url))


def github_slug(url):
    m = re.fullmatch(r"(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)"
                     r"([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", url or "")
    return m[1].removesuffix(".git") if m else None


def validate_ref(repo, ref):
    if not ref or not ref.startswith("refs/heads/"):
        raise Blocked("Use a full refs/heads/ ref")
    git(repo, "check-ref-format", ref)


def effective_url(repo, url):
    if not safe_url(url):
        raise Blocked("Provide a credential-free approved Git URL")
    if text(git(repo, "ls-remote", "--get-url", "--", url)) != url:
        raise Blocked("Git rewrites the approved URL; resolve effective endpoint first")


def check_remote(repo, url, ref, commit):
    observed = text(git(repo, "ls-remote", "--exit-code", "--refs", "--",
                        url, ref, timeout=30))
    if observed != f"{commit}\t{ref}":
        raise Blocked("Live remote branch differs from intended commit; reconcile and reverify")


def check_local(repo, commit, paths):
    if text(git(repo, "rev-parse", "--verify", "HEAD")) != commit:
        raise Blocked("Selected checkout HEAD differs from intended full commit")
    git_dir = Path(text(git(repo, "rev-parse", "--absolute-git-dir")))
    if any((git_dir / marker).exists() for marker in (
            "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge",
            "rebase-apply", "sequencer", "BISECT_LOG")):
        raise Blocked("Selected checkout has an unfinished Git operation")
    scope = ["--", *paths] if paths else []
    # Prevent falsely clean status for Git index entries explicitly hidden from status.
    for record in git(repo, "ls-files", "-v", "-z", *scope).split(b"\0"):
        if record and (record[:1] == b"S" or record[:1].islower()):
            raise Blocked("Scope contains skip-worktree or assume-unchanged files")
    opts = ["--ignored=matching"] if paths else []
    if git(repo, "status", "--porcelain=v1", "-z", "--untracked-files=all",
           "--ignore-submodules=none", "--no-renames", *opts, *scope):
        raise Blocked("Unpublished staged, unstaged or untracked changes remain in scope"
                      + (" (including ignored selected paths)" if paths else ""))


def read_pr(repo, target, number):
    payload = run(["gh", "api", "--hostname", "github.com",
                   f"repos/{target}/pulls/{number}"], repo, "GitHub PR read", 30)
    try:
        return json.loads(payload)
    except (UnicodeError, ValueError):
        raise Blocked("GitHub returned invalid PR evidence") from None


def check_pr(repo, args, source, target):
    p = read_pr(repo, target, args.pr)
    try:
        head, base = p["head"], p["base"]
        if (p["number"] != args.pr or head["repo"]["full_name"].casefold() != source.casefold()
                or head["ref"] != args.ref.removeprefix("refs/heads/")
                or head["sha"] != args.commit
                or base["repo"]["full_name"].casefold() != target.casefold()
                or base["ref"] != args.target_ref.removeprefix("refs/heads/")):
            raise Blocked("GitHub PR source revision/repository/ref or target differs from approved route")
        state, draft, merged = p["state"], p["draft"], p["merged"]
        expected_url = f"https://github.com/{target}/pull/{args.pr}"
        if p["html_url"].casefold() != expected_url.casefold():
            raise Blocked("GitHub PR link differs from intended repository/request")
        if type(draft) is not bool or type(merged) is not bool:
            raise Blocked("GitHub PR state is incomplete")
        if args.pr_state == "merged":
            if state != "closed" or not merged or p["merge_commit_sha"] != args.integration_commit:
                raise Blocked("GitHub PR not merged at the intended integration revision")
            actual = "merged"
        else:
            if state != "open" or merged:
                raise Blocked("GitHub PR is not open")
            actual = "draft" if draft else "ready"
            if args.pr_state != "open" and actual != args.pr_state:
                raise Blocked(f"GitHub PR is {actual}, not {args.pr_state}")
        return p["html_url"], actual
    except (KeyError, TypeError, AttributeError):
        raise Blocked("GitHub PR evidence is missing required fields") from None


def verify(args):
    repo = Path(args.repo).resolve(strict=True)
    if any(os.environ.get(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                                      "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
                                      "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE")):
        raise Blocked("Git environment overrides selected checkout")
    if Path(text(git(repo, "rev-parse", "--show-toplevel"))).resolve() != repo:
        raise Blocked("--repo must be the exact checkout root")
    if not full_sha(args.commit) or text(git(repo, "rev-parse", "--verify",
                                             args.commit + "^{commit}")) != args.commit:
        raise Blocked("--commit must be the full reviewed commit ID")
    if len(args.path) != len(set(args.path)) or not all(map(valid_path, args.path)):
        raise Blocked("Use unique literal repository-relative --path values")
    validate_ref(repo, args.ref)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", args.remote):
        raise Blocked("Invalid Git remote name")
    effective_url(repo, args.remote_url)
    urls = text(git(repo, "remote", "get-url", "--push", "--all", args.remote)).splitlines()
    if urls != [args.remote_url]:
        raise Blocked("Actual push destination differs or has multiple endpoints")
    pr_args = (args.target_url, args.target_ref, args.pr_state)
    if args.pr is None:
        if any(pr_args) or args.integration_commit:
            raise Blocked("PR arguments require --pr")
    elif args.pr <= 0 or not all(pr_args):
        raise Blocked("PR proof requires positive --pr, --target-url, --target-ref and --pr-state")
    elif (args.pr_state == "merged") != bool(args.integration_commit):
        raise Blocked("Only merged PR proof requires --integration-commit")
    elif args.integration_commit and not full_sha(args.integration_commit):
        raise Blocked("--integration-commit must be a full commit ID")
    source = github_slug(args.remote_url)
    target = github_slug(args.target_url)
    if args.pr is not None:
        if not source or not target:
            raise Blocked("Executable PR proof supports github.com via authorized gh; use provider evidence otherwise")
        validate_ref(repo, args.target_ref)
        effective_url(repo, args.target_url)

    check_local(repo, args.commit, args.path)
    # The open PR head is checked independently of source branch readback.
    # After integration the source may have been deleted by an approved host
    # policy; prove reviewed head from PR and exact integration on target instead.
    is_merged = args.pr_state == "merged"
    if not is_merged:
        check_remote(repo, args.remote_url, args.ref, args.commit)
    pr_url = pr_state = None
    if args.pr is not None:
        try:
            pr_url, pr_state = check_pr(repo, args, source, target)
        except Blocked as exc:
            if not is_merged:
                print("Partial evidence: intended source branch tip verified; PR proof incomplete",
                      file=sys.stderr)
            raise exc
    if is_merged:
        check_remote(repo, args.target_url, args.target_ref, args.integration_commit)
    # Recheck local state after the live reads; not an atomic snapshot.
    try:
        check_local(repo, args.commit, args.path)
    except Blocked:
        print("Partial evidence: remote delivery observed; selected checkout changed", file=sys.stderr)
        raise
    branch = args.ref.removeprefix("refs/heads/")
    print("Git delivery verified")
    print(f"Destination: {source or args.remote_url} · {branch}")
    print("No unpublished changes in scope (selected checkout; "
          + ("declared paths)" if args.path else "tracked and nonignored untracked files)"))
    print("Verified revision: " + (f"https://github.com/{source}/commit/{args.commit}"
                                  if source else args.commit))
    if pr_url:
        print(f"PR #{args.pr} → {target} · {args.target_ref.removeprefix('refs/heads/')} "
              f"· {pr_state}: {pr_url}")
    if is_merged:
        print(f"Verified integration: https://github.com/{target}/commit/{args.integration_commit}")


def parser():
    p = argparse.ArgumentParser(description=__doc__, epilog=(
        "Use an independently approved credential-free push URL and reviewed commit. "
        "Default checks the selected checkout; paths are for a pre-established bounded scope. "
        "Proof is limited to declared delivery, not tests, deployment or other checkouts."))
    p.add_argument("--repo", required=True, help="exact selected checkout root")
    p.add_argument("--remote", required=True, help="approved push remote name")
    p.add_argument("--remote-url", required=True, help="approved credential-free push URL")
    p.add_argument("--ref", required=True, help="full destination/source branch ref")
    p.add_argument("--commit", required=True, help="full reviewed intended commit SHA")
    p.add_argument("--path", action="append", default=[], help="literal scoped path, repeatable")
    p.add_argument("--pr", type=int, help="GitHub PR number; requires authorized gh")
    p.add_argument("--target-url", help="approved GitHub PR destination repo URL")
    p.add_argument("--target-ref", help="full PR target branch ref")
    p.add_argument("--pr-state", choices=("open", "draft", "ready", "merged"))
    p.add_argument("--integration-commit", help="full intended merge/squash/rebase result SHA")
    return p


def main():
    args = parser().parse_args()
    try:
        verify(args)
        return 0
    except Blocked as exc:
        print(f"Git delivery incomplete: {exc}", file=sys.stderr)
    except (OSError, UnicodeError, ValueError):
        print("Git delivery incomplete: inaccessible checkout or unsupported evidence", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
