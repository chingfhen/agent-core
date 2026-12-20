"""Preflight one agent-selected task patch and (optionally) its navigation entry."""
from __future__ import annotations

from collections import Counter
import re
from urllib.parse import unquote

from . import store
from .markdown import Document, LINK, resolve
from .scope import Source, require, string
from .validation import GROUPS, entry, groups, navigation, structure, task_state


def newline(doc):
    endings = set(re.findall(r"\r\n|\r|\n", doc.source.text))
    require(len(endings) <= 1 and "\r" not in endings, "unsupported mixed line endings")
    return next(iter(endings), "\n")


def revised(doc, text):
    source = doc.source
    encoding = "utf-8-sig" if source.raw.startswith(b"\xef\xbb\xbf") else "utf-8"
    return Document(Source(source.locator, source.path, text.encode(encoding)))


def edit_task(scope, doc, edits):
    original = doc.source.text
    eol = newline(doc)
    spans = []
    require(isinstance(edits, list))
    for edit in edits:
        require(isinstance(edit, dict) and set(edit) == {"old", "new"})
        old = string(edit["old"]).replace("\r\n", "\n").replace("\n", eol)
        new = edit["new"]
        require(isinstance(new, str) and "\0" not in new and "\r" not in new.replace("\r\n", ""))
        new = new.replace("\r\n", "\n").replace("\n", eol)
        start = original.find(old)
        require(start >= 0 and original.find(old, start+1) < 0, "missing or ambiguous task span")
        spans.append((start, start+len(old), new))
    end = len(original)
    text = original
    for start, stop, new in sorted(spans, reverse=True):
        require(stop <= end, "overlapping task spans")
        text = text[:start] + new + text[stop:]
        end = start
    result = revised(doc, text)
    structure(result, {})
    require(not result.issues, "unsupported task syntax")
    # An unchanged link can break when its target heading is edited.
    old_links = Counter((target, label) for _, target, label in doc.links)
    headings_changed = [h[2] for h in doc.headings] != [h[2] for h in result.headings]
    for _, target, label in result.links:
        old_links[target, label] -= 1
        path, sep, _ = target.partition("#")
        possible_self = not path or unquote(path).split("/")[-1] == doc.source.path.name
        if old_links[target, label] < 0 or (headings_changed and sep and possible_self):
            resolve(scope, result, target)
    return result


def edit_index(scope, task, index, spec):
    eol = newline(index)
    current = entry(scope, task, index)
    require(spec["old"] == (current[2] if current else None), "unexpected index entry")
    new = spec["new"]
    group = spec.get("group")
    if new is not None:
        require(string(new).splitlines() == [new] and new.startswith(("- ", "* "))
                and LINK.match(new, 2), "unsupported new entry")
        require(resolve(scope, index, LINK.match(new, 2)[2]) == task.source.locator,
                "new entry must point to this task")
        group = string(group).casefold()
        require(group in GROUPS and group in groups(index), "unknown destination group")
    else:
        require(group is None)
    lines = list(index.lines)
    if current:
        i, existing, old = current
        require(i+1 == len(lines) or not lines[i+1].strip()
                or lines[i+1].startswith(("- ", "* ", "#")), "unsupported multiline entry")
        if existing == group:
            lines[i] = new + lines[i][len(old):]
        else:
            del lines[i]
    if new is not None and (not current or current[1] != group):
        after = groups(revised(index, "".join(lines)))[group] + 1
        if not lines[after-1].endswith(eol):
            lines[after-1] += eol
        lines.insert(after, new + eol)
    result = revised(index, "".join(lines))
    navigation(scope, task, result)
    require((new is None) == (task_state(task)[0] == "closed"), "unexpected index mutation")
    return result


def checkpoint(scope, req):
    require(req.get("maintenance") is True, "explicit maintenance required")
    task = Document(scope.read(req["path"]))
    prior = task_state(task)
    spec = req.get("index")
    index = None
    if spec is not None:
        require(isinstance(spec, dict) and {"path", "revision", "old", "new"} <= set(spec)
                <= {"path", "revision", "old", "new", "group"})
        index = Document(scope.read(spec["path"]))
    if task.source.revision != req["revision"] or (index and index.source.revision != spec["revision"]):
        return {"status": "conflict", "unresolved": ["stale working revision"],
                "effects": [{"locator": d.source.locator, "revision": d.source.revision,
                             "status": "not_written"} for d in (task, index) if d]}
    updated = edit_task(scope, task, req["edits"])
    changes = [(task.source, updated.source.raw)]
    if index:
        changes.append((index.source, edit_index(scope, updated, index, spec).source.raw))
    else:
        require(prior == task_state(updated), "status/priority change needs navigation")
    return store.commit(scope, changes)
