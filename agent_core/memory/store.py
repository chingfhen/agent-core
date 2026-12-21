"""Cooperative task-root serialization. Each replacement is atomic, the pair is not."""
from __future__ import annotations

from contextlib import ExitStack, contextmanager
from dataclasses import dataclass
import os
from pathlib import Path
import stat
import sys
import tempfile
import time

from .scope import Refused, Scope, Source, directory, plain, require, stamp


class _Conflict(Refused):
    pass


_WAIT = 0.5


@contextmanager
def _locked(root: Path):
    """Lock a stable directory, never a task or index inode about to be replaced."""
    directory(str(root))
    identity = root.lstat()
    deadline = time.monotonic() + _WAIT
    with ExitStack() as stack:
        if sys.platform.startswith("linux"):
            import fcntl

            fd = os.open(root, os.O_DIRECTORY | os.O_NOFOLLOW)
            stack.callback(os.close, fd)
            require(os.path.samestat(identity, os.fstat(fd)))
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    require(time.monotonic() < deadline, "checkpoint busy")
                    time.sleep(0.02)
        elif os.name == "nt":
            # Exclusive creation + delete on last close, including process exit.
            flags = os.O_CREAT | os.O_EXCL | os.O_RDWR | os.O_TEMPORARY
            while True:
                try:
                    fd = os.open(root / ".agent-core-checkpoint.lock", flags, 0o600)
                    stack.callback(os.close, fd)
                    break
                except FileExistsError:
                    require(time.monotonic() < deadline, "checkpoint busy")
                    time.sleep(0.02)
        else:
            raise Refused("unsupported checkpoint platform")
        require(os.path.samestat(identity, directory(str(root)).lstat()))
        yield identity


def _access(path: Path, info: os.stat_result):
    if os.name == "nt":
        import ctypes

        # Only stage data when the new sibling already has identical owner,
        # group and DACL. Do not rely on the final ReplaceFileW merge alone.
        require(not info.st_file_attributes & stat.FILE_ATTRIBUTE_ENCRYPTED)
        get = ctypes.WinDLL("advapi32").GetFileSecurityW
        owner_group_dacl = 1 | 2 | 4
        size = ctypes.c_ulong()
        get(str(path), owner_group_dacl, None, 0, ctypes.byref(size))
        require(size.value > 0)
        descriptor = ctypes.create_string_buffer(size.value)
        require(get(str(path), owner_group_dacl, descriptor, size, ctypes.byref(size)))
        return descriptor.raw
    attrs = {name: os.getxattr(path, name, follow_symlinks=False)
             for name in os.listxattr(path, follow_symlinks=False)}
    return info.st_uid, info.st_gid, stat.S_IMODE(info.st_mode), attrs


def _windows_replacement_access(before: bytes, after: bytes) -> bool:
    """Allow only the NTFS conversion to automatic inheritance on replacement.

    ReplaceFileW can mark a legacy DACL as auto-inherited and mark existing
    ACEs as inherited or append identical inherited copies. Keep owner,
    group, original ACE order, types, masks and SIDs, and all other
    control/inheritance flags exact. This is a post-write
    check for completed replacement; original pre-write checks stay exact.
    """
    if before == after:
        return True
    import struct

    def parts(raw):
        revision, reserved, control, owner, group, sacl, dacl = struct.unpack_from(
            "<BBHIIII", raw)
        if not (owner and group and dacl) or sacl:
            raise ValueError
        def sid(offset):
            return raw[offset:offset + 8 + 4 * raw[offset + 1]]
        acl_revision, _, size, count, _ = struct.unpack_from("<BBHHH", raw, dacl)
        pos = dacl + 8
        aces = []
        for _ in range(count):
            _, _, length = struct.unpack_from("<BBH", raw, pos)
            if length < 4 or pos + length > dacl + size or pos + length > len(raw):
                raise ValueError
            aces.append(raw[pos:pos + length])
            pos += length
        return (revision, reserved, sid(owner), sid(group), acl_revision), control, aces

    try:
        old, old_control, old_aces = parts(before)
        new, new_control, new_aces = parts(after)
    except (ValueError, IndexError, struct.error):
        return False
    auto_inherited = 0x0400
    inherited_ace = 0x10
    def same_ace(a, b):
        return (a[0] == b[0] and a[2:] == b[2:]
                and b[1] in (a[1], a[1] | inherited_ace))

    # Windows may append inherited copies of ordinary allow/deny entries
    # already present explicitly. Such exact duplicates add no access.
    # Never accept a new principal, mask, ACE type or reordered original ACE.
    return (
        old == new
        and not old_control & auto_inherited
        and new_control == old_control | auto_inherited
        and len(old_aces) <= len(new_aces)
        and all(same_ace(a, b) for a, b in zip(old_aces, new_aces))
        and all(b[0] in (0, 1) and b[1] & inherited_ace
                and any(not a[1] & inherited_ace and same_ace(a, b)
                        for a in old_aces)
                for b in new_aces[len(old_aces):])
    )


def _stage_access_matches(expected, actual):
    # A later checkpoint of an already converted Windows file may create a
    # fresh sibling with the legacy form of the same DACL. It is still safe to
    # stage only when the access entries are identical under that conversion.
    return expected == actual or (
        os.name == "nt" and _windows_replacement_access(actual, expected))


def _replace(stage: Path, path: Path):
    if os.name == "nt":
        import ctypes

        # No IGNORE_ACL_ERRORS / IGNORE_MERGE_ERRORS flags.
        replace = ctypes.WinDLL("kernel32", use_last_error=True).ReplaceFileW
        if not replace(str(path), str(stage), None, 0, None, None):
            raise ctypes.WinError(ctypes.get_last_error())
    else:
        os.replace(stage, path)


@dataclass
class _Target:
    source: Source
    data: bytes
    original: os.stat_result
    access: tuple | bytes | None
    stage: Path | None = None
    staged: os.stat_result | None = None
    attempted: bool = False


def _target(scope, source, data):
    require(source.locator.startswith("tasks/") and scope.path(source.locator) == source.path)
    info = source.path.lstat()
    access = None
    if source.raw != data:
        require(info.st_mode & 0o222 and not info.st_mode & 0o7000
                and os.access(source.path, os.W_OK), "unsupported access")
        access = _access(source.path, info)
    return _Target(source, data, info, access)


@contextmanager
def _stage(scope, target):
    require(scope.path(target.source.locator) == target.source.path)
    fd, name = tempfile.mkstemp(dir=target.source.path.parent, prefix=".checkpoint-")
    path = Path(name)
    created = os.fstat(fd)
    try:
        with os.fdopen(fd, "wb") as stream:
            if os.name != "nt":
                uid, gid, mode, attrs = target.access
                if (uid, gid) != (created.st_uid, created.st_gid):
                    os.fchown(fd, uid, gid)
                # Replace any inherited ACL before chmod can widen its mask.
                acl = "system.posix_acl_access"
                if acl in attrs:
                    os.setxattr(fd, acl, attrs[acl])
                elif acl in os.listxattr(fd):
                    os.removexattr(fd, acl)
                os.fchmod(fd, mode)
            info = path.lstat()
            require(plain(info, False) and os.path.samestat(created, info)
                    and _stage_access_matches(target.access, _access(path, info)), "unsupported access")
            stream.write(target.data)
            stream.flush()
            os.fsync(fd)
        target.stage = path
        target.staged = path.lstat()
        require(os.path.samestat(created, target.staged))
        _verify_stage(target)
        yield
    finally:
        directory(str(path.parent))
        try:
            current = path.lstat()
        except FileNotFoundError:
            pass
        else:
            require(os.path.samestat(created, current)
                    and (target.staged is None or stamp(target.staged) == stamp(current)),
                    "staging identity changed")
            path.unlink()


def _verify_stage(target):
    path = target.stage
    directory(str(path.parent))
    info = path.lstat()
    require(plain(info, False) and stamp(target.staged) == stamp(info)
            and _stage_access_matches(target.access, _access(path, info))
            and path.read_bytes() == target.data,
            "staging verification failed")


def _observe(scope, root, target):
    """Classify the current version, including a replace that raised after landing."""
    source = target.source
    require(os.path.samestat(root, directory(str(scope.roots["tasks"])).lstat()))
    current = scope.read(source.locator)
    require(current.path == source.path)
    info = current.path.lstat()
    require(plain(info, False))
    access = _access(current.path, info) if target.access is not None else None
    access_ok = access == target.access
    if access_ok and stamp(target.original) == stamp(info) and current.raw == source.raw:
        state = "no_change" if target.data == source.raw else "not_written"
    elif (target.attempted and os.path.samestat(target.staged, info)
          and current.raw == target.data
          and (access_ok or (os.name == "nt" and _windows_replacement_access(target.access, access)))):
        state = "written"
    else:
        state = "unknown" if target.attempted else "conflict"
    return {"locator": source.locator, "status": state, "revision": current.revision}


def _guard(scope, root, targets):
    effects = [_observe(scope, root, target) for target in targets]
    for target, effect in zip(targets, effects):
        expected = "written" if target.attempted else (
            "no_change" if target.data == target.source.raw else "not_written")
        if effect["status"] != expected:
            raise _Conflict("destination changed")
    return effects


def _failure(scope, root, targets, error):
    effects = []
    for target in targets:
        try:
            effects.append(_observe(scope, root, target))
        except (OSError, Refused):
            effects.append({"locator": target.source.locator,
                            "status": "unknown" if target.attempted else "not_written"})
    states = {effect["status"] for effect in effects}
    if "unknown" in states:
        status = "unknown"
    elif "written" in states:
        status = "partial"
    elif isinstance(error, _Conflict) or "conflict" in states:
        status = "conflict"
    else:
        status = "refused"
    reason = str(error) if isinstance(error, Refused) else "checkpoint I/O failed"
    return {"status": status, "effects": effects, "unresolved": [reason]}


def _save(scope, root, targets):
    try:
        effects = _guard(scope, root, targets)
        changed = [t for t in targets if t.source.raw != t.data]
        with ExitStack() as stages:
            for target in changed:
                stages.enter_context(_stage(scope, target))
            for target in changed:
                _verify_stage(target)
                _guard(scope, root, targets)
                target.attempted = True
                _replace(target.stage, target.source.path)
                effects = _guard(scope, root, targets)
        return {"status": "complete" if changed else "no_change",
                "effects": effects, "unresolved": []}
    except (OSError, Refused) as error:
        return _failure(scope, root, targets, error)


def commit(scope: Scope, changes: list[tuple[Source, bytes]]) -> dict:
    """Persist preflighted task, then optional navigation. Keep no-ops as guards."""
    result = None
    try:
        require("tasks" in scope.roots and 1 <= len(changes) <= 2)
        with _locked(scope.roots["tasks"]) as root:
            targets = [_target(scope, source, data) for source, data in changes]
            require(len({t.source.path for t in targets}) == len(targets))
            result = _save(scope, root, targets)
        return result
    except (OSError, Refused, ImportError) as error:
        if result is not None:
            result["status"] = "unknown"
            result["unresolved"].append("lock release failed")
            return result
        reason = str(error) if isinstance(error, Refused) else "checkpoint unavailable"
        return {"status": "refused", "unresolved": [reason],
                "effects": [{"status": "not_written"} for _ in changes]}
