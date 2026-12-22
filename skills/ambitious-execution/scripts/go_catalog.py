"""Look up published OpenCode Go metadata for exact routes (no account data)."""

import argparse
from datetime import datetime, timezone
import json
import math
import re
import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True

from _public_https import fetch_text


SOURCE = "https://opencode.ai/inference/go/v1/models"
PREFIX = "opencode-go/"
MODEL_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def unique_object(pairs):
    obj = {}
    for name, value in pairs:
        if name in obj:
            raise ValueError("duplicate JSON field")
        obj[name] = value
    return obj


def finite_float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("non-finite number in catalog JSON")
    return number


def catalog_rows(text):
    try:
        catalog = json.loads(text, object_pairs_hook=unique_object, parse_float=finite_float,
                             parse_constant=finite_float)
    except (ValueError, RecursionError) as error:
        raise ValueError(f"invalid catalog JSON: {error}") from error
    if not isinstance(catalog, dict) or catalog.get("object") != "list":
        raise ValueError("expected a model catalog list")
    data = catalog.get("data")
    if not isinstance(data, list):
        raise ValueError("expected a data array")
    rows = {}
    for index, row in enumerate(data, start=1):
        model_id = row.get("id") if isinstance(row, dict) else None
        if not isinstance(model_id, str) or not MODEL_ID.fullmatch(model_id):
            raise ValueError(f"invalid model ID in row {index}")
        route = PREFIX + model_id
        if route in rows:
            raise ValueError(f"duplicate model ID: {model_id}")
        rows[route] = row
    return rows


def optional_object(value, field):
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise ValueError(f"invalid {field}: expected an object")
    return value


def optional_number(value, field):
    if value is None:
        return None
    # JSON booleans are not prices or usage values.
    if type(value) not in (int, float) or value < 0:
        raise ValueError(f"invalid {field}: expected a nonnegative number")
    return value


def number_map(value, field):
    if value is None:
        return None
    return {key: optional_number(amount, field)
            for key, amount in optional_object(value, field).items()}


def multiplier_rows(value):
    if value is None:
        return None
    if not isinstance(value, list):
        raise ValueError("invalid cost.multipliers: expected a list")
    rows = []
    for rule in value:
        item = optional_object(rule, "cost.multipliers entry")
        factor = optional_number(item.get("factor"), "cost.multipliers factor")
        condition = optional_object(item.get("when"), "cost.multipliers condition")
        if not factor or not condition:
            raise ValueError("cost.multipliers requires a positive factor and a condition")
        # Preserve the published predicate; never decide when a rate applies.
        rows.append({"factor": factor, "when": condition})
    return rows


def model_metadata(row):
    if row.get("object") != "model":
        raise ValueError("expected a model row")
    canonical = row.get("canonical_id")
    if canonical is not None and (
        not isinstance(canonical, str) or not canonical or any(char.isspace() for char in canonical)
    ):
        raise ValueError("invalid canonical_id")
    capabilities = optional_object(row.get("capabilities"), "capabilities")
    tools = optional_object(capabilities.get("tools"), "tools").get("supported")
    if tools is not None and not isinstance(tools, bool):
        raise ValueError("invalid tools.supported: expected a boolean")
    efforts = optional_object(capabilities.get("reasoning"), "reasoning").get("effort")
    if efforts is not None and (
        not isinstance(efforts, list)
        or any(not isinstance(effort, str) or not effort.strip() for effort in efforts)
    ):
        raise ValueError("invalid reasoning.effort: expected a list of names")

    cost = optional_object(row.get("cost"), "cost")
    text = optional_object(cost.get("text"), "cost.text")
    input_price = optional_object(text.get("input"), "cost.text.input")
    output_price = optional_object(text.get("output"), "cost.text.output")
    cache = optional_object(input_price.get("cache"), "cost.text.input.cache")
    write = cache.get("write")
    if isinstance(write, dict):
        write = number_map(write, "cache.write")
    else:
        write = optional_number(write, "cache.write")
    go = optional_object(row.get("go"), "go")

    return {
        "canonical_id": canonical,
        "tools_supported": tools,
        "efforts": efforts,
        "base_text_usd_per_million_tokens": {
            "input": optional_number(input_price.get("price"), "input price"),
            "output": optional_number(output_price.get("price"), "output price"),
            "cache_read": optional_number(cache.get("read"), "cache.read"),
            "cache_write": write,
        },
        "price_multipliers": multiplier_rows(cost.get("multipliers")),
        "monthly_included_usage": number_map(go.get("monthly_usage"), "go.monthly_usage"),
    }


def lookup(routes):
    try:
        rows = catalog_rows(fetch_text(SOURCE))
    except ValueError as error:
        raise ValueError(f"{SOURCE}: {error}") from error
    retrieved = datetime.now(timezone.utc).date().isoformat()
    results = []
    for route in dict.fromkeys(routes):
        row = rows.get(route)
        if row is None:
            results.append({"route": route, "status": "missing"})
            continue
        try:
            metadata = model_metadata(row)
        except ValueError as error:
            results.append({"route": route, "status": "malformed", "error": str(error)})
        else:
            results.append({"route": route, "status": "found", **metadata})
    return {"source": SOURCE, "retrieved_utc_date": retrieved, "results": results}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--route", action="append", required=True, metavar="opencode-go/MODEL",
                        help="exact provider-qualified route; repeat to compare routes")
    args = parser.parse_args(argv)
    if any(not route.startswith(PREFIX) or not MODEL_ID.fullmatch(route[len(PREFIX):])
           for route in args.route):
        parser.error("--route requires an exact opencode-go/MODEL ID without an effort suffix")
    try:
        result = lookup(args.route)
    except ValueError as error:
        print(f"go_catalog: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, separators=(",", ":"), allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
