"""Structural checks on caller-selected documents and one directly affected task entry."""
from __future__ import annotations

import re
from urllib.parse import unquote

from .markdown import Document, LINK, references, resolve
from .scope import Refused, require, string


GROUPS = {"now", "next", "later"}
STATES = {"active", "on hold", "blocked", "closed"}


def task_state(doc):
    require(doc.source.locator.startswith("tasks/") and doc.source.path.name.casefold() != "index.md",
            "expected task")
    state = doc.field("status").casefold()
    priority = doc.field("priority").casefold()
    require(state in STATES and (priority in GROUPS or state == "closed"),
            "unknown or ambiguous task status/priority")
    return state, priority


def groups(doc):
    result = {}
    for line, level, title in doc.headings:
        name = title.casefold()
        if name in GROUPS:
            require(level == 2 and name not in result, "ambiguous index group")
            result[name] = line
    return result


def entry(scope, task, index):
    """Locate exactly one ordinary, single-line, first-link task entry or establish absence."""
    require(index.source.locator.startswith("tasks/") and
            index.source.path.name.casefold() == "index.md", "expected task index")
    require(not index.issues, "unsupported index syntax")
    headings = groups(index)
    found = None
    for i, target, _ in index.links:
        if unquote(target.split("#")[0]).replace("\\", "/").split("/")[-1].casefold() != task.source.path.name.casefold():
            continue
        if resolve(scope, index, target).partition("#")[0] != task.source.locator:
            continue
        line = index.lines[i]
        link = LINK.match(line, 2)
        require(len(LINK.findall(line)) == 1, "ambiguous multi-link task entry")
        require(line.startswith(("- ", "* ")) and link and link[2] == target and "#" not in target,
                "unsupported task entry")
        require(found is None, "duplicate navigation")
        current = next((j for j, depth, _ in reversed(index.headings) if j < i and depth <= 2), None)
        group = next((k for k, j in headings.items() if j == current), None)
        require(group, "missing index group")
        found = (i, group, line.rstrip("\r\n"))
    return found


def navigation(scope, task, index):
    state, priority = task_state(task)
    found = entry(scope, task, index)
    require(bool(found) == (state != "closed"), "task/index membership mismatch")
    if found:
        i, group, text = found
        require(group == priority, "task/index priority mismatch")
        suffix = text[LINK.match(text, 2).end():]
        match = re.match(r"[\s—:·-]*(active|on hold|blocked|closed)\b", suffix, re.I)
        require(match and match[1].casefold() == state, "missing or inconsistent index status")
        require(not references(scope, index, {i})[1], "unresolved entry reference")


def structure(doc, req):
    require(doc.source.text.strip(), "empty source")
    headings = [title.casefold() for _, _, title in doc.headings]
    if doc.source.locator.startswith("tasks/") and doc.source.path.name.casefold() != "index.md":
        task_state(doc)
        require(all(headings.count(t) <= 1 for t in ("current", "resume context")),
                "duplicate continuation section")
        if "current" in headings and "resume context" in headings:
            require(headings.index("current") < headings.index("resume context"),
                    "continuation section order")
    if doc.source.path.name.casefold() == "skill.md":
        require(doc.source.path.name == "SKILL.md", "wrong skill filename case")
        parts = doc.source.text.splitlines()
        require(parts[0] == "---" and "---" in parts[1:], "missing skill frontmatter")
        front = parts[1:parts.index("---", 1)]
        names = [x[5:].strip() for x in front if x.startswith("name:")]
        desc = [x[12:].strip() for x in front if x.startswith("description:")]
        name = doc.source.path.parent.name
        require(names == [name] and len(name) <= 64 and re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name)
                and len(desc) == 1 and desc[0] not in ("", ">", "|") and len(desc[0]) <= 1024,
                "invalid or unsupported skill identity/description")
        reserved = req.get("reserved", [])
        require(isinstance(reserved, list))
        require(name not in {string(n).casefold() for n in reserved}, "known skill collision")


def validate(scope, req):
    paths = req["paths"]
    require(isinstance(paths, list) and paths and len(set(paths)) == len(paths),
            "need unique changed paths")
    items = []
    for loc in paths:
        doc = Document(scope.read(loc))
        issues = references(scope, doc, range(len(doc.lines)))[1]
        try:
            structure(doc, req)
            if "index" in req:
                require(len(paths) == 1)
                navigation(scope, doc, Document(scope.read(req["index"])))
        except Refused as error:
            issues.append({"reason": str(error)})
        items.append({"path": loc, "revision": doc.source.revision, "unresolved": issues})
    return {"route": "direct", "items": items, "coverage": "structure and local references only"}
