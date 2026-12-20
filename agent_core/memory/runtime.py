"""Preflight for approved private storage and bounded local observations."""
from __future__ import annotations

from collections import Counter
from contextlib import contextmanager
import json
import os
from pathlib import Path
import stat
import sys
import time

from .scope import Refused, Scope, check_name, component, plain, require

try:
    import fcntl
except ImportError:
    fcntl = None


_UNAPPROVED = "unsafe or unavailable runtime storage"
_UNAVAILABLE = "runtime diagnostics unavailable"
_RUNTIME = ".agent-builder"
_DATA = "observations.json"
_LOCK = "observations.lock"
_STAGING = "observations.tmp"
_FILES = {
    "search.sqlite3", "search.sqlite3-journal", "search.sqlite3-wal",
    "search.sqlite3-shm", _DATA, _LOCK, _STAGING,
}
_GIT_OVERRIDES = {
    "GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE",
    "GIT_IMPLICIT_WORK_TREE", "GIT_LITERAL_PATHSPECS", "GIT_GLOB_PATHSPECS",
    "GIT_NOGLOB_PATHSPECS", "GIT_ICASE_PATHSPECS",
}
_MAX_ENTRIES = 64
_MAX_OBSERVATIONS = 128
_MAX_BYTES = 64 * 1024
_MAX_METRIC = 2**31 - 1
_LOCK_WAIT = 0.03


def _supported():
    return (sys.platform == "linux" and fcntl is not None) or os.name == "nt"


def _windows_private(path):
    """Conservative NTFS boundary: current user owns it; no grants to other users.

    Check inherited and inherit-only entries too, before creating any children.
    Unknown ACE types and absent DACLs fail closed.
    """
    import ctypes as c
    from ctypes import wintypes as w

    api = c.WinDLL("advapi32", use_last_error=True)
    kernel = c.WinDLL("kernel32", use_last_error=True)
    token = w.HANDLE()
    require(api.OpenProcessToken(w.HANDLE(-1), 8, c.byref(token)), _UNAPPROVED)
    try:
        size = w.DWORD()
        api.GetTokenInformation(token, 1, None, 0, c.byref(size))
        require(size.value, _UNAPPROVED)
        user = c.create_string_buffer(size.value)
        require(api.GetTokenInformation(token, 1, user, size, c.byref(size)), _UNAPPROVED)
    finally:
        kernel.CloseHandle(token)
    owner, acl, descriptor = c.c_void_p(), c.c_void_p(), c.c_void_p()
    require(api.GetNamedSecurityInfoW(str(path), 1, 5, c.byref(owner), None, c.byref(acl),
                                      None, c.byref(descriptor)) == 0, _UNAPPROVED)
    try:
        require(owner and acl and api.EqualSid(owner, c.c_void_p.from_buffer(user)), _UNAPPROVED)
        count = w.WORD.from_address(acl.value + 4).value
        for i in range(count):
            ace = c.c_void_p()
            require(api.GetAce(acl, i, c.byref(ace)), _UNAPPROVED)
            kind = c.c_ubyte.from_address(ace.value).value
            if kind == 1:  # ACCESS_DENIED_ACE
                continue
            require(kind == 0, _UNAPPROVED)
            sid = c.c_void_p(ace.value + 8)  # ACCESS_ALLOWED_ACE.SidStart
            require(api.EqualSid(owner, sid) or api.IsWellKnownSid(sid, 22)  # LocalSystem
                    or api.IsWellKnownSid(sid, 26), _UNAPPROVED)  # BuiltinAdministrators
    finally:
        kernel.LocalFree(descriptor)


def _private_dir(info):
    return (plain(info, True) and info.st_uid == os.geteuid()
            and stat.S_IMODE(info.st_mode) == 0o700)


def _private_file(info):
    return (plain(info, False) and info.st_uid == os.geteuid()
            and not stat.S_IMODE(info.st_mode) & ~0o600)


def _git(repo, *args, data=None):
    import subprocess
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_TRACE")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0",
               GIT_TRACE2="0", GIT_TRACE2_EVENT="0", GIT_TRACE2_PERF="0")
    try:
        result = subprocess.run(
            ["git", "--no-pager", "-c", "core.fsmonitor=false", "-C", str(repo), *args], input=data,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=2,
            check=False,
        )
    except subprocess.SubprocessError:
        raise Refused(_UNAPPROVED) from None
    require(not result.stderr, _UNAPPROVED)
    return result


def _git_excluded(repo, path, names):
    top = _git(repo, "rev-parse", "--show-toplevel")
    require(top.returncode == 0 and Path(os.fsdecode(top.stdout.removesuffix(b"\n"))) == repo,
            _UNAPPROVED)
    relative = path.relative_to(repo).as_posix()
    tracked = _git(repo, "ls-files", "-z", "--cached", "--", ":(icase,literal)" + relative)
    require(tracked.returncode == 0 and not tracked.stdout, _UNAPPROVED)
    expected = [os.fsencode(relative + "/")]
    expected.extend(os.fsencode(relative + "/" + name) for name in sorted(names))
    probes = b"\0".join(expected) + b"\0"
    ignored = _git(repo, "check-ignore", "--no-index", "-z", "--stdin", data=probes)
    require(ignored.returncode == 0 and ignored.stdout == probes, _UNAPPROVED)


def approved(scope: Scope, value: str) -> Path:
    """Return an existing approved runtime or a constant, path-free refusal."""
    try:
        require(_supported() and isinstance(value, str), _UNAPPROVED)
        path = Path(value)
        require(path.is_absolute() and path == scope.workspace / _RUNTIME, _UNAPPROVED)
        require(not _GIT_OVERRIDES.intersection(os.environ), _UNAPPROVED)
        repos = []
        for parent in reversed(path.parents):
            info = parent.lstat()
            # A trusted sticky parent (e.g. /tmp) cannot have its next
            # component replaced by an unrelated user.
            require(plain(info, True), _UNAPPROVED)
            if os.name != "nt":
                require(info.st_uid in (0, os.geteuid())
                        and (not info.st_mode & 0o022 or info.st_mode & stat.S_ISVTX), _UNAPPROVED)
            try:
                (parent / ".git").lstat()
            except FileNotFoundError:
                continue
            repos.append(parent)
        check_name(scope.workspace, _RUNTIME)
        if os.name == "nt":
            require(plain(path.lstat(), True), _UNAPPROVED)
            _windows_private(path)
        else:
            require(_private_dir(path.lstat()), _UNAPPROVED)
        names = set()
        folded = {name.casefold(): name for name in _FILES}
        with os.scandir(path) as entries:
            for index, entry in enumerate(entries):
                require(index < _MAX_ENTRIES, _UNAPPROVED)
                try:
                    # Windows DirEntry.stat lacks file identity/link count.
                    info = os.lstat(entry.path) if os.name == "nt" else entry.stat(follow_symlinks=False)
                except FileNotFoundError:  # A diagnostic staging file or journal can disappear.
                    continue
                name = entry.name
                component(name)
                alias = name.casefold()
                require(folded.get(alias, name) == name and plain(info, False), _UNAPPROVED)
                if os.name == "nt":
                    _windows_private(entry.path)
                else:
                    require(_private_file(info), _UNAPPROVED)
                folded[alias] = name
                names.add(name)
        for repo in repos:
            _git_excluded(repo, path, names | _FILES)
        return path
    except (OSError, ValueError, AttributeError):
        raise Refused(_UNAPPROVED) from None


_CHOICES = {
    "operation": {"search", "read", "resume", "checkpoint", "validate"},
    "route": {"live", "direct", "index", "indexed", "fallback"},
    "status": {"complete", "incomplete", "no_change", "refused", "conflict",
               "partial", "unknown", "unavailable"},
    "fallback": {"none", "fts", "cache", "stale", "weak"},
}
_COUNTS = ("count", "output_bytes", "warnings", "rebuilds")
_TIMES = ("duration_ms", "refresh_ms")


def _observation(metrics):
    require(type(metrics) is dict, _UNAVAILABLE)
    row = {}
    for field, options in _CHOICES.items():
        value = metrics.get(field, "none" if field == "fallback" else None)
        require(type(value) is str and value in options, _UNAVAILABLE)
        row[field] = value
    for field in _COUNTS:
        value = metrics.get(field, 0)
        require(type(value) is int and 0 <= value <= _MAX_METRIC, _UNAVAILABLE)
        row[field] = value
    for field in _TIMES:
        value = metrics.get(field, 0)
        require(type(value) in (int, float) and 0 <= value <= _MAX_METRIC, _UNAVAILABLE)
        row[field] = round(value, 3)
    truncated = metrics.get("truncated", False)
    version = metrics.get("version", 1)
    require(type(truncated) is bool and type(version) is int and version == 1, _UNAVAILABLE)
    row.update(truncated=truncated, version=version)
    return row


@contextmanager
def _directory_fd(directory):
    require(_supported(), _UNAVAILABLE)
    if os.name == "nt":
        require(plain(directory.lstat(), True), _UNAVAILABLE)
        _windows_private(directory)
        yield directory
        return
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        require(_private_dir(os.fstat(fd)), _UNAVAILABLE)
        yield fd
    finally:
        os.close(fd)


@contextmanager
def _entry(directory_fd, name, flags):
    if os.name == "nt":
        path = directory_fd / name
        fd = os.open(path, flags | os.O_BINARY, 0o600)
        try:
            require(plain(path.lstat(), False), _UNAVAILABLE)
            _windows_private(path)
            yield fd
        finally:
            os.close(fd)
        return
    fd = os.open(name, flags | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600, dir_fd=directory_fd)
    try:
        require(_private_file(os.fstat(fd)), _UNAVAILABLE)
        yield fd
    finally:
        os.close(fd)


def _observations(directory_fd, *, recover=False):
    try:
        with _entry(directory_fd, _DATA, os.O_RDONLY) as fd:
            with os.fdopen(fd, "rb", closefd=False) as stream:
                data = stream.read(_MAX_BYTES + 1)
    except FileNotFoundError:
        return []
    try:
        require(len(data) <= _MAX_BYTES, _UNAVAILABLE)
        rows = json.loads(data)
        require(type(rows) is list and len(rows) <= _MAX_OBSERVATIONS, _UNAVAILABLE)
        return [_observation(row) for row in rows]
    except (ValueError, RecursionError):
        if not recover:
            raise
        return []


def _lock(fd):
    if os.name == "nt":
        import msvcrt
        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
        return
    deadline = time.monotonic() + _LOCK_WAIT
    while True:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return
        except BlockingIOError:
            require(time.monotonic() < deadline, _UNAVAILABLE)
            time.sleep(0.005)


def observe(directory: Path, metrics: dict) -> None:
    """Append to the fixed-size window, or raise a path-free diagnostic failure."""
    try:
        row = _observation(metrics)
        with _directory_fd(directory) as directory_fd:
            with _entry(directory_fd, _LOCK, os.O_RDWR | os.O_CREAT) as lock:
                _lock(lock)
                rows = _observations(directory_fd, recover=True)
                rows = rows[-(_MAX_OBSERVATIONS - 1):] + [row]
                data = json.dumps(rows, separators=(",", ":"), allow_nan=False).encode("ascii")
                require(len(data) <= _MAX_BYTES, _UNAVAILABLE)
                with _entry(directory_fd, _STAGING, os.O_WRONLY | os.O_CREAT) as staging:
                    os.ftruncate(staging, 0)
                    with os.fdopen(staging, "wb", closefd=False) as stream:
                        stream.write(data)
                if os.name == "nt":
                    os.replace(directory / _STAGING, directory / _DATA)
                else:
                    os.replace(_STAGING, _DATA, src_dir_fd=directory_fd, dst_dir_fd=directory_fd)
    except (OSError, ValueError, RecursionError, NotImplementedError):
        raise Refused(_UNAVAILABLE) from None


def summary(directory: Path) -> dict:
    """Read a complete retained window without touching the writer lock."""
    try:
        with _directory_fd(directory) as directory_fd:
            rows = _observations(directory_fd)
    except (OSError, ValueError, RecursionError, NotImplementedError):
        raise Refused(_UNAVAILABLE) from None
    return {
        "version": 1,
        "observations": len(rows),
        "operations": dict(Counter(row["operation"] for row in rows)),
        "routes": dict(Counter(row["route"] for row in rows)),
        "statuses": dict(Counter(row["status"] for row in rows)),
        "fallbacks": dict(Counter(row["fallback"] for row in rows)),
        "duration_ms": round(sum(row["duration_ms"] for row in rows), 3),
        "refresh_ms": round(sum(row["refresh_ms"] for row in rows), 3),
        "count": sum(row["count"] for row in rows),
        "output_bytes": sum(row["output_bytes"] for row in rows),
        "warnings": sum(row["warnings"] for row in rows),
        "rebuilds": sum(row["rebuilds"] for row in rows),
        "truncated": sum(row["truncated"] for row in rows),
    }
