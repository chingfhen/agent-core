#!/usr/bin/env python3
"""Read-only receipt for an explicitly scoped Git context Sync."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit


class Blocked(Exception):
    pass


def git(repo, *args, timeout=10):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0",
               GCM_INTERACTIVE="Never", GIT_NO_REPLACE_OBJECTS="1",
               GIT_NO_LAZY_FETCH="1")
    try:
        result = subprocess.run(
            ["git", "-c", "core.fsmonitor=false", "--literal-pathspecs",
             "-C", str(repo), *args], env=env, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        raise Blocked(f"Git {args[0]} unavailable or timed out") from None
    if result.returncode:
        # Git diagnostics may include credential-bearing URLs; do not echo them.
        raise Blocked(f"Git {args[0]} failed (exit {result.returncode})")
    return result.stdout


def text(data):
    return data.decode("utf-8", errors="strict").rstrip("\n").rstrip("\r")


def valid_path(path):
    return (path and not any(ord(c) < 32 or ord(c) == 127 for c in path)
            and "\\" not in path and ":" not in path
            and all(p.casefold() not in ("", ".", "..", ".git") for p in path.split("/")))


def safe_url(url):
    # Only ordinary credential-free Git transports or an absolute fixture/local
    # destination. SSH may have a username, never an embedded password.
    if any(ord(c) < 32 or ord(c) == 127 for c in url) or url.startswith("-"):
        return False
    if Path(url).is_absolute():
        return True
    if "://" in url:
        parsed = urlsplit(url)
        return (parsed.scheme in ("https", "ssh", "file")
                and (parsed.hostname or parsed.scheme == "file")
                and not parsed.password and not parsed.query and not parsed.fragment
                and (parsed.scheme == "ssh" or parsed.username is None))
    return bool(re.fullmatch(r"[A-Za-z0-9._-]+@[A-Za-z0-9.-]+:[A-Za-z0-9._/-]+", url))


def tree_entry(repo, commit, path):
    records = git(repo, "ls-tree", "-z", commit, "--", path).split(b"\0")[:-1]
    if not records:
        return None
    if len(records) != 1:
        raise Blocked(f"Not an exact file scope: {path}")
    metadata, name = records[0].split(b"\t", 1)
    if name.decode("utf-8") != path or metadata.split()[0] not in (b"100644", b"100755"):
        raise Blocked(f"Not a regular tracked file: {path}")
    return metadata


def check_local(repo, commit, paths, deleted):
    scope = paths + deleted
    head = text(git(repo, "rev-parse", "--verify", "HEAD"))
    for path in scope:
        expected = tree_entry(repo, commit, path)
        if (expected is None) != (path in deleted):
            raise Blocked(f"Expected commit does not contain the declared file state: {path}")
        if tree_entry(repo, head, path) != expected:
            raise Blocked(f"Selected checkout HEAD differs from intended commit: {path}")
        target = repo / path
        # Avoid accepting a skipped file or an ignored reappearance of a deletion.
        if path in deleted:
            if os.path.lexists(target):
                raise Blocked(f"Deleted path still exists in selected checkout: {path}")
        elif (not target.is_file() or target.is_symlink()
              or any(parent.is_symlink() for parent in target.parents if parent != repo
                     and repo in parent.parents)):
            raise Blocked(f"Missing or unsupported working file: {path}")
    for record in git(repo, "ls-files", "-v", "-z", "--", *scope).split(b"\0"):
        if record and (record[:1] == b"S" or record[:1].islower()):
            raise Blocked("Scope contains skip-worktree or assume-unchanged entries")
    if git(repo, "status", "--porcelain=v1", "-z", "--untracked-files=all",
           "--ignored=matching", "--ignore-submodules=none", "--no-renames",
           "--", *scope):
        raise Blocked("Scope has staged, unstaged, untracked or ignored changes")


def verify(args):
    repo = Path(args.repo).resolve(strict=True)
    if any(os.environ.get(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                                      "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
                                      "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE")):
        raise Blocked("Git environment overrides the selected checkout; use ordinary checkout context")
    if Path(text(git(repo, "rev-parse", "--show-toplevel"))).resolve() != repo:
        raise Blocked("--repo must be the exact checkout root")
    scope = args.path + args.deleted
    if not scope or len(scope) != len(set(scope)) or not all(map(valid_path, scope)):
        raise Blocked("Supply unique repo-relative file paths with --path or --deleted")
    if not args.ref.startswith("refs/heads/"):
        raise Blocked("--ref must be a full refs/heads/ branch")
    git(repo, "check-ref-format", args.ref)
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", args.commit):
        raise Blocked("--commit must be the full intended Git commit ID")
    if text(git(repo, "rev-parse", "--verify", args.commit + "^{commit}")) != args.commit:
        raise Blocked("--commit must identify the intended commit itself")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", args.remote):
        raise Blocked("Invalid Git remote name")
    if not safe_url(args.remote_url):
        raise Blocked("Provide a credential-free canonical push URL")
    urls = text(git(repo, "remote", "get-url", "--push", "--all", args.remote)).splitlines()
    if urls != [args.remote_url]:
        raise Blocked("Push destination differs from approved URL or has multiple endpoints")
    # ls-remote on the explicit push URL, not the fetch URL or cached tracking ref.
    if text(git(repo, "ls-remote", "--get-url", "--", args.remote_url)) != args.remote_url:
        raise Blocked("Git rewrites the approved push URL; verify effective destination first")
    check_local(repo, args.commit, args.path, args.deleted)
    observed = text(git(repo, "ls-remote", "--exit-code", "--refs", "--",
                        args.remote_url, args.ref, timeout=30))
    if observed != args.commit + "\t" + args.ref:
        raise Blocked("Remote branch does not equal intended commit; reconcile and reverify")
    # One final scoped check after the network read; no claim of an atomic snapshot.
    check_local(repo, args.commit, args.path, args.deleted)
    print("Sync verified")
    print(f"Destination: {args.remote_url} · {args.ref.removeprefix('refs/heads/')}")
    for path in args.path:
        print(f"  Published: {path}")
    for path in args.deleted:
        print(f"  Deletion published: {path}")
    print("No unpublished changes in Sync scope (selected checkout)")
    m = re.fullmatch(r"(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)"
                     r"([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", args.remote_url)
    if m:
        print(f"Verified remote commit: https://github.com/{m[1].removesuffix('.git')}/commit/{args.commit}")
    else:
        print(f"Verified remote commit: {args.commit}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        "Example: verify-sync.py --repo /work/context --remote origin "
        "--remote-url https://github.com/owner/context.git --ref refs/heads/main "
        "--commit FULL_COMMIT_SHA --path tasks/task.md --path tasks/index.md"))
    parser.add_argument("--repo", required=True, help="exact selected checkout root")
    parser.add_argument("--remote", required=True, help="approved Git push remote name")
    parser.add_argument("--remote-url", required=True, help="approved effective credential-free push URL")
    parser.add_argument("--ref", required=True, help="full destination branch ref")
    parser.add_argument("--commit", required=True, help="full reviewed intended commit SHA")
    parser.add_argument("--path", action="append", default=[], help="expected published file, repeatable")
    parser.add_argument("--deleted", action="append", default=[], help="expected absent file, repeatable")
    args = parser.parse_args()
    try:
        verify(args)
        return 0
    except Blocked as exc:
        print(f"Sync not verified: {exc}", file=sys.stderr)
    except (OSError, UnicodeError, ValueError):
        print("Sync not verified: inaccessible checkout or unsupported Git/path data", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
