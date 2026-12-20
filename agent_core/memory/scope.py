"""Caller-declared local scope, exact path checks and working-content revisions."""
from __future__ import annotations

from collections import Counter, namedtuple
import hashlib
import os
from pathlib import Path, PureWindowsPath
import re
import stat


class Refused(ValueError):
    """Only constant, non-sensitive messages may be returned to the caller."""


def require(condition, reason="invalid request"):
    if not condition:
        raise Refused(reason)


def string(value):
    require(isinstance(value, str) and value.strip() and "\0" not in value)
    value.encode("utf-8")
    return value


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def plain(info: os.stat_result, directory: bool) -> bool:
    if getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        return False
    return stat.S_ISDIR(info.st_mode) if directory else (
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1
    )


def component(name):
    require(name not in ("", ".", "..") and name == name.rstrip(" .")
            and not re.search(r'[\x00-\x1f\\/:*?"<>|]', name)
            and not re.fullmatch(r"(?i)(con(in\$|out\$)?|prn|aux|nul|(com|lpt)[1-9¹²³])",
                                 name.partition(".")[0].rstrip()), "unsafe component")


def check_name(parent, name):
    component(name)
    matches = [n for n in os.listdir(parent) if n.casefold() == name.casefold()]
    require(matches == [name], "missing or ambiguous path")


def directory(value):
    path = Path(string(value))
    require(path.is_absolute() and ".." not in path.parts and not path.drive.startswith("\\\\"),
            "need absolute local root")
    parent = Path(path.anchor)
    for name in path.parts[1:]:
        component(name)
        if os.name == "nt" or parent == path.parent:
            check_name(parent, name)
        parent /= name
        require(plain(parent.lstat(), True), "unsafe root")
    return path


EXCLUDED = {".git", ".agent-builder", ".venv", "node_modules", "archive", "inbox",
            "repos", "__pycache__", "diagnostics"}


class Source(namedtuple("Source", "locator path raw")):
    __slots__ = ()

    @property
    def text(self):
        return self.raw.decode("utf-8-sig")

    @property
    def revision(self):
        return digest(self.raw)


class Scope:
    def __init__(self, request):
        self.workspace = directory(request["workspace"])
        self.project = string(request["project"])
        self.ref = string(request.get("ref", "working"))
        self.roots = {}
        self._names = {}
        roots = request["roots"]
        require(isinstance(roots, dict) and roots)
        for key, value in roots.items():
            require(re.fullmatch("[a-z][a-z0-9-]*", key))
            root = directory(value)
            require(root != self.workspace and root not in self.workspace.parents
                    and root.name.casefold() not in EXCLUDED
                    and not (EXCLUDED - {"repos"}).intersection(part.casefold() for part in root.parts),
                    "unsafe resource root")
            for other in self.roots.values():
                require(root != other and root not in other.parents and other not in root.parents,
                        "overlapping roots")
            self.roots[key] = root
        self.gaps = set()

    def path(self, locator):
        key, sep, rest = string(locator).partition("/")
        require(sep and key in self.roots, "outside scope")
        path = directory(str(self.roots[key]))
        parts = rest.split("/")
        require(parts[-1].lower().endswith(".md"), "unsupported source")
        for i, name in enumerate(parts):
            require(name.casefold() not in EXCLUDED, "excluded")
            component(name)
            # A live scan already checked every sibling. Reuse it only while
            # the directory identity and metadata still match this operation.
            listing = self._names.get(path)
            if listing and listing[0] == stamp(path.lstat()):
                require(name in listing[1], "missing or ambiguous path")
            else:
                check_name(path, name)
            path /= name
            require(plain(path.lstat(), i < len(parts)-1), "unsafe source")
        return path

    def relative(self, source, target):
        require(not PureWindowsPath(target).anchor and "\\" not in target and ":" not in target,
                "non-local reference")
        # Only leading '..' components: never collapse a possible redirect in x/../y.
        parts = Path(target).parts
        require(all(i == 0 or parts[i-1] == ".." for i, part in enumerate(parts) if part == ".."),
                "ambiguous reference")
        dest = Path(os.path.normpath(source.path.parent / target)) if target else source.path
        for key, root in self.roots.items():
            if dest.is_relative_to(root):
                locator = key + "/" + dest.relative_to(root).as_posix()
                self.path(locator)
                return locator
        raise Refused("outside scope")

    def read(self, locator):
        path = self.path(locator)
        with path.open("rb") as f:
            before = os.fstat(f.fileno())
            require(plain(before, False), "unsafe source")
            raw = f.read()
            after = path.lstat()
            require(os.path.samestat(before, after) and stamp(before) == stamp(after),
                    "source changed during read")
        require(b"\0" not in raw, "binary source")
        return Source(locator, path, raw)

    def files(self, key):
        """Do not follow symlinks or default Git ignores. Report unreadable/ambiguous subtrees."""
        def walk(path, prefix):
            try:
                before = stamp(path.lstat())
                with os.scandir(path) as entries:
                    children = sorted(entries, key=lambda e: e.name)
            except OSError:
                self.gaps.add("inaccessible directory")
                return
            counts = Counter(e.name.casefold() for e in children)
            if path != self.roots[key] and ".git" in counts:
                return
            self._names[path] = (before, {e.name for e in children if counts[e.name.casefold()] == 1})
            for entry in children:
                name = entry.name
                if name.casefold() in EXCLUDED:
                    continue
                try:
                    component(name)
                    require(counts[name.casefold()] == 1)
                    info = os.lstat(entry.path) if os.name == "nt" else entry.stat(follow_symlinks=False)
                    loc = prefix + "/" + name
                    if plain(info, True):
                        yield from walk(Path(entry.path), loc)
                    elif not plain(info, False):
                        self.gaps.add("unsafe entry skipped")
                    elif name.lower().endswith(".md") and name.casefold() != "index.md":
                        yield loc, stamp(info)
                except (OSError, Refused):
                    self.gaps.add("unavailable or ambiguous entry")
        yield from walk(directory(str(self.roots[key])), key)


def stamp(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)
