"""Offline workspace memory. UTF-8 JSON on stdin and stdout; no authority inference."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time

from .markdown import extract
from .scope import Refused, Scope, digest, require
from .search import resume, search
from .validation import validate


FIELDS = {
    "read": "sources",
    "resume": "path query index limit",
    "search": "query type limit status date_field since until",
    "validate": "paths index reserved",
    "checkpoint": "maintenance path revision edits index",
    "summary": "",
}
COMMON = {"workspace", "project", "roots", "ref", "no_write", "runtime"}


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate request field")
    return result


def read(scope, req):
    sources = req["sources"]
    require(isinstance(sources, list) and sources)
    items, seen = [], set()
    for i, item in enumerate(sources):
        key = json.dumps({"path": item} if isinstance(item, str) else item, sort_keys=True)
        if key in seen:
            continue
        seen.add(key)
        try:
            items.append(extract(scope, item))
        except (OSError, ValueError, KeyError, TypeError):
            items.append({"position": i, "unresolved": ["unavailable source or section"]})
    return {"route": "direct", "items": items}


def run(op, req, no_write=False):
    started = time.monotonic()
    require(isinstance(req, dict) and set(req) <= COMMON.union(FIELDS[op].split()),
            "unsupported request fields")
    require(type(req.get("no_write", False)) is bool)
    no_write = no_write or req.get("no_write", False)
    require(not (no_write and op in ("checkpoint", "summary")), "persistent state disabled")
    scope = Scope(req)
    directory = None
    if not no_write and "runtime" in req:
        from . import runtime
        try:
            directory = runtime.approved(scope, req["runtime"])
        except Refused:
            scope.gaps.add("private runtime unavailable; diagnostics disabled")
    if op == "summary":
        require(directory is not None, "approved runtime required")
        return {"status": "complete", "route": "direct", "summary": runtime.summary(directory)}
    if op == "checkpoint":
        from .checkpoint import checkpoint
        result = checkpoint(scope, req)
        result["route"] = "direct"
    elif op in ("resume", "search"):
        result = (resume if op == "resume" else search)(scope, req, directory)
        if "runtime" in req and not no_write and not directory and result["route"] == "live":
            result.update(route="fallback", fallback="cache")
    else:
        result = (read if op == "read" else validate)(scope, req)
    items = result.get("items", [])
    result["project"] = scope.project
    result["ref"] = scope.ref
    result.setdefault("unresolved", []).extend(sorted(scope.gaps))
    result["truncated"] = any(i.get("truncated") for i in items)
    incomplete = (scope.gaps or not items or result["truncated"] or result.get("ambiguous")
                  or any(i.get("unresolved") or i.get("coverage") == "partial" for i in items))
    result.setdefault("status", "incomplete" if incomplete else "complete")
    result.setdefault("effects", [])
    result["operation"] = op
    if directory:
        result["diagnostics"] = "recorded"
        metrics = {"operation": op, "route": result["route"],
                   "status": result["status"], "fallback": result.get("fallback", "none"),
                   "count": len(items), "truncated": result["truncated"],
                   "warnings": len(result["unresolved"]) + sum(len(i.get("unresolved", [])) for i in items),
                   "duration_ms": (time.monotonic()-started)*1000, "refresh_ms": result.get("refresh_ms", 0),
                   "output_bytes": len(json.dumps(result, separators=(",", ":"))) + 1,
                   "rebuilds": result.get("rebuilds", 0)}
        try:
            runtime.observe(directory, metrics)
        except (OSError, ValueError):
            result["diagnostics"] = "unavailable"
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(prog="agent-core memory", description=__doc__,
                                     epilog="Probe capabilities without input. Otherwise supply workspace "
                                     "and roots (absolute local paths), project and operation fields. "
                                     "Example read: {\"workspace\":\"/w\",\"project\":\"demo\","
                                     "\"roots\":{\"docs\":\"/w/docs\"},\"sources\":[\"docs/guide.md\"]}. "
                                     "No runtime state by default. Inspect JSON also on exit 2.",
                                     allow_abbrev=False)
    parser.add_argument("operation", choices=[*FIELDS, "capabilities"])
    parser.add_argument("--no-write", action="store_true", help="Disable all persistent effects")
    args = parser.parse_args(argv)
    op = args.operation
    try:
        if op == "capabilities":
            package = Path(__file__).parent
            revision = digest(b"".join(f.read_bytes() for f in sorted(package.glob("*.py"))))
            result = {"status": "complete", "implementation": "agent_core.memory",
                      "options": ["--no-write"], "guards": ["whole-file-sha256", "task-root-lock"],
                      "source_sha256": revision, "common": sorted(COMMON), "operations": FIELDS}
        else:
            req = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"), object_pairs_hook=unique)
            result = run(op, req, args.no_write)
    except Refused as exc:
        result = {"status": "refused", "unresolved": [str(exc)]}
    except OSError:
        result = {"status": "unavailable", "unresolved": ["inaccessible input or destination"]}
    except (ValueError, KeyError, TypeError, RecursionError, OverflowError):
        result = {"status": "refused", "unresolved": ["malformed request or unsupported content"]}
    result.setdefault("effects", [])
    result["operation"] = op
    sys.stdout.buffer.write((json.dumps(result, separators=(",", ":")) + "\n").encode())
    return 0 if result["status"] in ("complete", "no_change") else 2


if __name__ == "__main__":
    raise SystemExit(main())
