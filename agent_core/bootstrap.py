from __future__ import annotations

import sys
from pathlib import Path

# Isolated direct script: already running from the fixed trusted source. Avoid a
# second interpreter startup without letting a packaged entry import mixed code.
if (__name__ == "__main__" and sys.flags.isolated and sys.flags.no_site
        and sys.argv[1:2] == ["memory"]
        and Path(__file__).resolve() == Path.home() / ".agent-core/agent_core/bootstrap.py"):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from agent_core.memory.__main__ import main as memory_main
    raise SystemExit(memory_main(sys.argv[2:]))

import argparse
import subprocess
from typing import Sequence

# The installed shim executes this file directly, not as a package.
if __package__:
    from .targets import DEFAULT_HARNESS, HARNESSES
else:
    sys.dont_write_bytecode = True
    if sys.flags.isolated:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    from targets import DEFAULT_HARNESS, HARNESSES


class AgentCoreError(RuntimeError):
    pass


def canonical_checkout() -> Path:
    return Path.home() / ".agent-core"


def _git(checkout: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(checkout), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def _git_output(checkout: Path, *args: str) -> str:
    result = _git(checkout, *args)
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or f"exit code {result.returncode}"
        raise AgentCoreError(f"Git command failed for canonical checkout: {detail}")
    return result.stdout.strip()


def _validate_checkout(checkout: Path) -> None:
    if not checkout.is_dir():
        raise AgentCoreError(f"Canonical checkout does not exist: {checkout}")

    root = Path(_git_output(checkout, "rev-parse", "--show-toplevel")).resolve()
    if root != checkout.resolve():
        raise AgentCoreError(f"Canonical path is not the root of its Git worktree: {checkout}")

    required_files = (
        checkout / "pyproject.toml",
        checkout / "personal-skills.toml",
        checkout / "personal-pi.toml",
        checkout / "personal-devin.toml",
        checkout / "agent_core" / "bootstrap.py",
        checkout / "agent_core" / "apply.py",
        checkout / "agent_core" / "sync.py",
        checkout / "agent_core" / "retire.py",
        checkout / "agent_core" / "manifest.py",
        checkout / "agent_core" / "devin_manifest.py",
    )
    required_directories = (checkout / "agent_core", checkout / "skills")
    missing = [str(path) for path in required_files if not path.is_file()]
    missing.extend(str(path) for path in required_directories if not path.is_dir())
    if missing:
        raise AgentCoreError("Canonical checkout is incomplete; missing: " + ", ".join(missing))


def _ensure_project_worktree(project_cwd: Path) -> None:
    result = subprocess.run(
        ["git", "-C", str(project_cwd), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or f"exit code {result.returncode}"
        raise AgentCoreError(f"Current directory is not in a Git worktree: {detail}")


def _ensure_clean(checkout: Path) -> None:
    status = _git_output(checkout, "status", "--porcelain", "--untracked-files=all")
    if status:
        raise AgentCoreError("Canonical checkout has staged, unstaged, or untracked changes; refusing to pull")


def _ensure_no_git_operation(checkout: Path) -> None:
    for name in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply", "sequencer", "BISECT_START", "index.lock", "HEAD.lock"):
        location = Path(_git_output(checkout, "rev-parse", "--git-path", name))
        if not location.is_absolute():
            location = checkout / location
        if location.exists():
            raise AgentCoreError(f"Unfinished Git operation or lock in canonical checkout: {location}")


def refresh_and_launch(
    checkout: Path,
    project_cwd: Path,
    *,
    command: str = "sync",
    here: bool = False,
    home: Path | None = None,
    no_pull: bool = False,
    harness: str = DEFAULT_HARNESS,
) -> int:
    if command in {"apply", "retire-local"}:
        if here:
            if not project_cwd.is_dir():
                raise AgentCoreError(f"Target directory does not exist: {project_cwd}")
        else:
            _ensure_project_worktree(project_cwd)
    _validate_checkout(checkout)
    _ensure_clean(checkout)
    _ensure_no_git_operation(checkout)
    original_commit = _git_output(checkout, "rev-parse", "HEAD")

    if no_pull and command != "sync":
        raise AgentCoreError("--no-pull is supported only for sync")
    if not no_pull:
        pull = _git(checkout, "pull", "--ff-only")
        if pull.returncode != 0:
            detail = pull.stderr.strip() or pull.stdout.strip() or f"exit code {pull.returncode}"
            if command != "sync":
                raise AgentCoreError(f"Could not refresh canonical checkout: {detail}")
            _validate_checkout(checkout)
            _ensure_clean(checkout)
            _ensure_no_git_operation(checkout)
            if _git_output(checkout, "rev-parse", "HEAD") != original_commit:
                raise AgentCoreError("Failed refresh changed HEAD; refusing local sync fallback")
            print(
                f"agent-core: warning: Could not refresh canonical checkout: {detail}\n"
                f"Publishing existing local commit {original_commit}; remote freshness is unverified.",
                file=sys.stderr,
            )

    _validate_checkout(checkout)
    _ensure_clean(checkout)
    _ensure_no_git_operation(checkout)
    if command == "sync":
        if no_pull:
            print("Git refresh: skipped; remote freshness unverified.", flush=True)
        elif pull.returncode == 0:
            print("Git refresh: successful against configured upstream.", flush=True)
        module = "agent_core.sync"
        arguments = [
            "--checkout",
            str(checkout),
            "--home",
            str(home or Path.home()),
            "--harness",
            harness,
        ]
    elif command == "apply":
        module = "agent_core.apply"
        arguments = ["--checkout", str(checkout), "--cwd", str(project_cwd)]
        if here:
            arguments.append("--here")
    elif command == "retire-local":
        module = "agent_core.retire"
        arguments = ["--cwd", str(project_cwd)]
        if here:
            arguments.append("--here")
    else:
        raise AgentCoreError(f"Unsupported internal command: {command}")

    result = subprocess.run(
        [sys.executable, "-B", "-m", module, *arguments],
        cwd=checkout,
        check=False,
    )
    return result.returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agent-core",
        description="Refresh the private Agent Core checkout and publish personal agent resources.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("memory", help="Offline workspace memory operations (memory --help).")
    sync_parser = subparsers.add_parser(
        "sync", help="Publish declared resources to one harness (OpenCode by default)."
    )
    sync_parser.add_argument(
        "--no-pull",
        action="store_true",
        help="Skip the remote refresh and publish from the current clean committed checkout.",
    )
    sync_parser.add_argument(
        "--harness",
        choices=HARNESSES,
        default=DEFAULT_HARNESS,
        help="Publish only to this harness (default: opencode).",
    )
    apply_parser = subparsers.add_parser(
        "apply", help="Deprecated: copy configured skills into one project or directory."
    )
    apply_parser.add_argument(
        "--here",
        action="store_true",
        help="Use the current directory exactly, whether or not it is a Git worktree.",
    )
    retire_parser = subparsers.add_parser(
        "retire-local", help="Safely remove a legacy project-local Agent Core installation."
    )
    retire_parser.add_argument(
        "--here",
        action="store_true",
        help="Use the current directory exactly; also recognizes prior plain-apply state at a Git root.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "memory":
        # No publication checks, caller import path, site packages or Git dependency.
        checkout = canonical_checkout()
        if not (checkout / "agent_core/memory/__main__.py").is_file():
            print("agent-core: offline memory helper unavailable in fixed checkout", file=sys.stderr)
            return 1
        try:
            return subprocess.call(
                [sys.executable, "-B", "-E", "-S", "-m", "agent_core.memory", *argv[1:]],
                cwd=checkout,
            )
        except OSError:
            print("agent-core: could not launch fixed-checkout memory helper", file=sys.stderr)
            return 1
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "apply":
        print(
            "agent-core: warning: 'apply' is deprecated; use 'agent-core sync' for personal skills",
            file=sys.stderr,
        )
    try:
        return refresh_and_launch(
            canonical_checkout(),
            Path.cwd(),
            command=args.command,
            here=getattr(args, "here", False),
            no_pull=getattr(args, "no_pull", False),
            harness=getattr(args, "harness", DEFAULT_HARNESS),
        )
    except AgentCoreError as exc:
        print(f"agent-core: error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
