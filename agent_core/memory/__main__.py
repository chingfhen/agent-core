"""Offline workspace memory. UTF-8 JSON on stdin and stdout; no authority inference."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .markdown import extract
from .scope import Refused, Scope, digest, require
from .search import resume, search
from .validation import validate


FIELDS = {
    "read": "sources",
    "resume": "path query index limit",
    "search": "query type limit status date_field since until",
    "validate": "paths index reserved",
}
COMMON = {"workspace", "project", "roots", "ref", "no_write"}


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
    require(isinstance(req, dict) and set(req) <= COMMON.union(FIELDS[op].split()),
            "unsupported request fields")
    require(type(req.get("no_write", False)) is bool)
    scope = Scope(req)
    result = {"read": read, "resume": resume, "search": search, "validate": validate}[op](scope, req)
    items = result.get("items", [])
    result["project"] = scope.project
    result["ref"] = scope.ref
    result["unresolved"] = sorted(scope.gaps)
    result["truncated"] = any(i.get("truncated") for i in items)
    incomplete = (scope.gaps or not items or result["truncated"] or result.get("ambiguous")
                  or any(i.get("unresolved") or i.get("coverage") == "partial" for i in items))
    result.setdefault("status", "incomplete" if incomplete else "complete")
    return result


def main():
    parser = argparse.ArgumentParser(prog="agent-core memory", description=__doc__,
                                     allow_abbrev=False)
    parser.add_argument("operation", choices=[*FIELDS, "capabilities"])
    parser.add_argument("--no-write", action="store_true", help="Disable all persistent effects")
    args = parser.parse_args()
    op = args.operation
    try:
        if op == "capabilities":
            package = Path(__file__).parent
            revision = digest(b"".join(f.read_bytes() for f in sorted(package.glob("*.py"))))
            result = {"status": "complete", "implementation": "agent_core.memory",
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
