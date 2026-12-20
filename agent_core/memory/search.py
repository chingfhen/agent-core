"""Shared literal and lexical ranking. Indexes only nominate paths, never supply results."""
from __future__ import annotations

from datetime import date
import re
import time

from .markdown import Document, extract, resolve
from .scope import require, string


def words(text):
    return re.findall(r"[^\W_]+", text.casefold())


def match(query, text):
    text = text.casefold()
    if query in text:
        return 2
    tokens = words(query)
    return int(bool(tokens) and set(tokens).issubset(words(text)))


def candidate(doc, req):
    meta = doc.metadata()
    query = req["query"].casefold()
    loc = doc.source.locator
    status = meta.get("status", "").casefold()
    field = req.get("date_field", "updated")
    when = meta.get(field, "")
    primary = "\n".join([loc, meta.get("title", ""), meta.get("aliases", "")])
    description = meta.get("description", "")
    best = None
    for start, heading, body in doc.sections():
        combined = match(query, "\n".join((primary, description, heading, body)))
        if not combined:
            continue
        score = (combined * 100 + match(query, primary) * 24 + match(query, heading) * 10
                 + match(query, description) * 6 + match(query, body) * 3)
        if best is None or (score, bool(heading)) > (best[0], bool(best[2])):
            best = (score, start, heading, body)
    if not best:
        return None
    if (("status" in req and status != req["status"].casefold())
            or ("since" in req and when < req["since"])
            or ("until" in req and (not when or when > req["until"]))):
        return FILTERED
    score, start, heading, body = best
    at = body.casefold().find(query)
    if at < 0:
        at = next((body.casefold().find(w) for w in words(query) if w in body.casefold()), 0)
    line = start + 1 + body.count("\n", 0, at)
    item = {"path": loc, "revision": doc.source.revision, "line": line,
            "excerpt": body[max(0, at-35):at+90].strip()}
    if heading:
        item["section"] = heading[:100]
    for k in ("title", "status", "updated", "created", "event"):
        if k in meta and meta[k] != heading:
            item[k] = meta[k][:100]
    if req.get("continuation") and status == "closed":
        score -= 300
    return (score, when or meta.get("created", ""), item)


FILTERED = object()


def rank(scope, locators, req):
    found = []
    filtered = 0
    for loc in locators:
        try:
            hit = candidate(Document(scope.read(loc)), req)
        except (OSError, ValueError):
            scope.gaps.add("unreadable or changed source")
            continue
        if hit is FILTERED:
            filtered += 1
        elif hit:
            found.append(hit)
    found.sort(key=lambda row: row[2]["path"])
    found.sort(key=lambda row: row[:2], reverse=True)
    return found, filtered


def search(scope, req, runtime=None):
    query = string(req["query"])
    require(len(query) <= 512)
    limit = req.get("limit", 5)
    require(type(limit) is int and 1 <= limit <= 100)
    keys = [string(req["type"])] if "type" in req else list(scope.roots)
    require(all(key in scope.roots for key in keys), "unknown resource")
    require(req.get("date_field", "updated") in ("updated", "created", "event"))
    for field in ("since", "until"):
        if field in req:
            date.fromisoformat(string(req[field]))
    if "status" in req:
        string(req["status"])
    metrics = {"start": time.monotonic()}
    files = {loc: stamp for key in keys for loc, stamp in scope.files(key)}
    hits = None
    route = "live"
    fallback = "none"
    if runtime:
        try:
            import sqlite3
            from .cache import candidates
            try:
                hits = candidates(runtime, scope, keys, files, query, metrics)
            except sqlite3.Error as exc:
                fallback = "fts" if "fts5" in str(exc) or "trigram" in str(exc) else "cache"
        except ImportError:
            fallback = "fts"
        except (OSError, ValueError):
            fallback = "cache"
    if hits is not None:
        found, filtered = rank(scope, hits, req)
        if not hits or scope.gaps or len(found) + filtered < len(hits):
            fallback = "stale" if hits else "weak"
        else:
            route = "indexed"
    if fallback != "none":
        route = "fallback"
    if route != "indexed":
        found, _ = rank(scope, files, req)
    return {"route": route, "items": [v for _, _, v in found[:limit]],
            "fallback": fallback, "refresh_ms": metrics.get("refresh_ms", 0),
            "rebuilds": metrics.get("rebuilds", 0),
            "coverage": {"resources": keys, "files": len(files)},
            "more": len(found) > limit}


def resume(scope, req, runtime=None):
    require(("path" in req) != ("query" in req), "choose exact task or query")
    if "path" in req:
        require("index" not in req)
        return {"route": "direct", "items": [extract(scope, req["path"], resume=True)]}
    query = string(req["query"]).casefold()
    if "index" in req:
        try:
            index = string(req["index"])
            require(index.startswith("tasks/"))
            doc = Document(scope.read(index))
            hits = {}
            for line, target, _ in doc.links:
                if not match(query, doc.lines[line]):
                    continue
                loc = resolve(scope, doc, target).split("#")[0]
                require(loc.startswith("tasks/") and loc not in hits)
                task = Document(scope.read(loc))
                if (task.field("status").casefold() == "closed"
                        or not match(query, loc + "\n" + task.source.text)):
                    scope.gaps.add("stale index entry")
                    continue
                hits[loc] = doc.lines[line].strip()
            if len(hits) == 1 and not scope.gaps and not doc.issues:
                return {"route": "index", "coverage": "unfinished index only",
                        "items": [extract(scope, next(iter(hits)), resume=True)]}
        except (OSError, ValueError):
            scope.gaps.add("unavailable or ambiguous index entry")
    result = search(scope, {**req, "type": "tasks", "continuation": True}, runtime)
    if len(result["items"]) == 1 and not result["more"]:
        result["items"] = [extract(scope, result["items"][0]["path"], resume=True)]
    else:
        result["ambiguous"] = bool(result["items"])
    return result
