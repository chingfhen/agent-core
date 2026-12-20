"""A deliberately narrow Markdown reader. Never render, execute or recursively follow links."""
from __future__ import annotations

import re
from urllib.parse import unquote

from .scope import Refused, Source, require, string


HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.+?)\s*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
LINK = re.compile(r"(?<!!)\[([^\[\]]*)\]\(([^()<>\s]+)\)(?!\))")
CLASS = re.compile(r"^(required|conditional)\b", re.I)
GATE = re.compile(r"permission|execution gate|authori[sz]|restriction|blocker|do not|must not", re.I)


def slug(title):
    return re.sub(r"[^\w -]", "", title.casefold()).replace(" ", "-")


def kind(line):
    match = CLASS.match(line.lstrip("-* \t"))
    return match[1].lower() if match else None


class Document:
    def __init__(self, source: Source):
        self.source = source
        self.lines = source.text.splitlines(keepends=True)
        self.headings = []  # start line (zero based), depth, title
        self.visible = {}
        self.labels = {}
        self.links = []  # line, raw target, explicit classification
        self.issues = []
        fence = ""
        classes = {}
        group = None
        for i, line in enumerate(self.lines):
            if fence:
                if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                    fence = ""
                continue
            start = FENCE.match(line)
            if start:
                fence = start[1]
                continue
            self.visible[i] = line
            h = HEADING.match(line)
            if h:
                group = None
                depth = len(h[1])
                title = re.sub(r"\s+#+$", "", h[2])
                self.headings.append((i, depth, title))
                classes = {k: v for k, v in classes.items() if k < depth}
                if kind(title):
                    classes[depth] = kind(title)
            bold = re.fullmatch(r"\s*\*\*([^*]+)\*\*:?\s*", line)
            if bold:
                group = kind(bold[1])
            label = kind(line) or group or classes.get(max(classes, default=0))
            if label:
                self.labels[i] = label
            prose = re.sub(r"`[^`]*`", "", line)
            for match in LINK.finditer(prose):
                self.links.append((i, match[2], label))
            if re.search(r"\]\s*[\[(]|^\s*\[.+?\]:|<a\s", LINK.sub("", prose), re.I):
                self.issues.append((i, "unsupported link syntax"))
        if fence:
            self.issues.append((i, "unclosed fence"))

    def sections(self):
        """Non-overlapping slices for search, including preamble."""
        starts = [(i, title) for i, _, title in self.headings]
        if not starts or starts[0][0]:
            starts.insert(0, (0, ""))
        for (i, title), (j, _) in zip(starts, starts[1:] + [(len(self.lines), "")]):
            yield i, title, "".join(self.lines[i:j])

    def section(self, name, anchor=False):
        matches = [(i, level) for i, level, title in self.headings
                   if (slug(title) if anchor else title.casefold()) == name.casefold()]
        require(len(matches) == 1, "missing or ambiguous heading")
        start, level = matches[0]
        end = next((i for i, n, _ in self.headings if i > start and n <= level), len(self.lines))
        return range(start, end)

    def values(self, label):
        pattern = re.compile(r"^(?:\*\*)?(?:" + label + r")\s*:(?:\*\*)?\s*(.+?)\s*$", re.I)
        return [m[1].strip("\"'") for line in self.visible.values() if (m := pattern.match(line))]

    def field(self, label):
        values = self.values(label)
        return values[0] if len(values) == 1 else ""

    def metadata(self):
        title = self.field("title") or next((t for _, n, t in self.headings if n == 1), "")
        result = {"title": title, "status": self.field("status"),
                  "aliases": self.field("aliases|alias"), "description": self.field("description")}
        for field, label in (("created", "created"), ("updated", "last updated|updated"),
                             ("event", "event date")):
            date = self.field(label)
            if re.fullmatch(r"\d{4}-\d\d-\d\d", date):
                result[field] = date
        return {k: v for k, v in result.items() if v}


def resolve(scope, doc, target):
    require(not re.search(r"%(?![\da-fA-F]{2})|[?]", target), "unsupported reference")
    path, sep, anchor = target.partition("#")
    path, anchor = (unquote(x, errors="strict") for x in (path, anchor))
    require(not sep or anchor, "empty fragment")
    locator = scope.relative(doc.source, path)
    if anchor:
        dest = doc if locator == doc.source.locator else Document(scope.read(locator))
        dest.section(anchor, anchor=True)
    return locator + ("#" + anchor if sep else "")


def references(scope, doc, selected):
    pointers, issues = [], []
    for line, reason in doc.issues:
        if line in selected:
            issues.append({"line": line+1, "reason": reason, "kind": doc.labels.get(line)})
    seen = {}
    resolved = {}
    for line, target, label in doc.links:
        if line not in selected:
            continue
        if target not in resolved:
            try:
                resolved[target] = resolve(scope, doc, target)
            except (OSError, ValueError):
                resolved[target] = None
        locator = resolved[target]
        if locator is None:
            issues.append({"line": line+1, "kind": label, "reason": "unresolved reference"})
            continue
        key = (label, locator)
        if key in seen:
            seen[key].setdefault("also_at", []).append(line+1)
        else:
            pointer = {"kind": label or "optional", "path": locator, "line": line+1}
            seen[key] = pointer
            pointers.append(pointer)
    return pointers, issues


def extract(scope, selector, resume=False):
    if isinstance(selector, str):
        selector = {"path": selector}
    require(isinstance(selector, dict) and set(selector) <= {"path", "section", "max_chars"})
    locator, sep, anchor = string(selector["path"]).partition("#")
    require(not sep or (anchor and "section" not in selector))
    doc = Document(scope.read(locator))
    selected = range(len(doc.lines))
    result = {"path": locator, "revision": doc.source.revision}
    if sep or "section" in selector:
        selected = doc.section(string(anchor or selector["section"]), bool(sep))
    if resume:
        require(locator.startswith("tasks/") and doc.source.path.name.casefold() != "index.md"
                and not sep and "section" not in selector, "expected exact task")
        # Keep preamble, Current and Resume context. Legacy briefs remain readable.
        names = {"current", "resume context", "relevant context"}
        starts = [(i, t.casefold()) for i, n, t in doc.headings if n == 2]
        if any(t in names for _, t in starts):
            selected = set(range(starts[0][0]))
            for name in names:
                if any(t == name for _, t in starts):
                    try:
                        selected.update(doc.section(name))
                    except Refused:
                        selected = set(range(len(doc.lines)))
                        result["ambiguous"] = True
                        break
    limit = selector.get("max_chars", 3200 if resume else None)
    require(limit is None or type(limit) is int and limit > 0)
    text = "".join(doc.lines[i] for i in sorted(selected))
    result["text"] = text[:limit]
    result["truncated"] = len(text) != len(result["text"])
    result["coverage"] = "full"
    if result["truncated"] or (resume and len(selected) < len(doc.lines)):
        result["coverage"] = "partial"
    elif len(selected) < len(doc.lines):
        result["coverage"] = "section"
    covered = selected
    if result["truncated"]:
        covered = set()
        remaining = len(result["text"])
        for line in sorted(selected):
            remaining -= len(doc.lines[line])
            if remaining < 0:
                break
            covered.add(line)
    result["references"], result["unresolved"] = references(scope, doc, covered)
    if resume and result["coverage"] == "partial":
        result["additional"] = [{"line": i+1, "title": t} for i, n, t in doc.headings
                                if i not in covered and n <= 2]
        result["check_lines"] = [i+1 for i, line in doc.visible.items()
                                 if i not in covered and GATE.search(line)]
    deferred = sorted({i+1 for i, _, label in doc.links
                       if label == "required" and i not in covered and (i in selected or resume)})
    if deferred:
        result["unresolved"].append({"kind": "required", "lines": deferred,
                                     "reason": "required references outside extract"})
    if result.get("ambiguous"):
        result["unresolved"].append({"reason": "ambiguous continuation heading"})
    return result
