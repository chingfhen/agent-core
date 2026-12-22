"""Look up comparable scores and costs in one dated LiveBench 2.0 release."""

import argparse
import csv
from concurrent.futures import Future, TimeoutError as FutureTimeoutError
from datetime import date
from http.client import HTTPException
from io import StringIO
import json
import math
import re
import sys
from threading import Thread
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, build_opener


BOARD = "https://livebench.ai/"
DEFAULT_RELEASE = "20261216"
CATEGORIES = (
    "long_agentic", "reasoning", "coding", "browser", "data_analysis", "research", "design",
)
MAX_ASSET_BYTES = 256 * 1024
ASSET_TIMEOUT = 8  # seconds per public asset, including headers and body


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch_asset(source, filename):
    """Read only the named public asset; never follow a redirect."""
    asset = source + filename
    result = Future()

    def read():
        try:
            opener = build_opener(NoRedirect())
            with opener.open(asset, timeout=ASSET_TIMEOUT) as response:
                if response.status != 200:
                    raise ValueError(f"unexpected HTTP {response.status}")
                length = response.headers.get("Content-Length")
                if length is not None:
                    if not re.fullmatch(r"[0-9]+", length):
                        raise ValueError("invalid Content-Length")
                    if len(length) > 16 or int(length) > MAX_ASSET_BYTES:
                        raise ValueError("response exceeds size limit")
                body = response.read(MAX_ASSET_BYTES + 1)
                if len(body) > MAX_ASSET_BYTES:
                    raise ValueError("response exceeds size limit")
                if length is not None and len(body) != int(length):
                    raise ValueError("incomplete response")
                result.set_result(body.decode("utf-8-sig"))
        except Exception as error:
            result.set_exception(error)

    # A socket timeout alone does not bound DNS or a slow drip of response bytes.
    Thread(target=read, daemon=True).start()
    try:
        return result.result(timeout=ASSET_TIMEOUT)
    except (FutureTimeoutError, TimeoutError) as error:
        raise ValueError("request timed out") from error
    except HTTPError as error:
        error.close()
        raise ValueError(f"HTTP {error.code}") from error
    except (OSError, HTTPException, UnicodeError) as error:
        raise ValueError(f"could not read public asset ({type(error).__name__})") from error


def release_date(release):
    if re.fullmatch(r"[0-9]{8}", release):
        try:
            return date.fromisoformat(f"{release[:4]}-{release[4:6]}-{release[6:]}")
        except ValueError:
            pass
    raise ValueError("expected a valid release date in YYYYMMDD format")


def model_rows(text, value_columns):
    reader = csv.DictReader(StringIO(text, newline=""), strict=True)
    headers = reader.fieldnames or []
    if (
        "model" not in headers
        or not set(headers).intersection(value_columns)
        or "" in headers
        or len(headers) != len(set(headers))
    ):
        raise ValueError("invalid CSV headers")
    rows = {}
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"wrong number of CSV fields on line {reader.line_num}")
        model = row["model"]
        if not model or model != model.strip():
            raise ValueError(f"invalid model ID on line {reader.line_num}")
        if model in rows:
            raise ValueError(f"duplicate model ID on line {reader.line_num}")
        rows[model] = row
    if not rows:
        raise ValueError("no model rows")
    return rows


def number(value, maximum=math.inf):
    value = value.strip()
    if value.lower() in ("", "n/a"):
        return None
    numeric = float(value)
    if not math.isfinite(numeric) or not 0 <= numeric <= maximum:
        raise ValueError("number out of range")
    return numeric


def task_count(value):
    value = value.strip()
    if value.lower() in ("", "n/a"):
        return None
    if not re.fullmatch(r"[0-9]{1,16}", value) or int(value) > 2**53 - 1:
        raise ValueError("expected a nonnegative, JSON-safe integer")
    return int(value)


def parse_scores(text):
    scores = {}
    for model, row in model_rows(text, CATEGORIES).items():
        scores[model] = {}
        for category in CATEGORIES:
            try:
                scores[model][category] = number(row.get(category, ""), maximum=100)
            except ValueError as error:
                raise ValueError(f"invalid score for {model} / {category}") from error
    if not any(score is not None for row in scores.values() for score in row.values()):
        raise ValueError("no published scores")
    return scores


def parse_notes(text, categories):
    try:
        notes = json.loads(text)
    except RecursionError as error:
        raise ValueError("invalid notes JSON") from error
    if not isinstance(notes, list) or not notes or any(
        not isinstance(note, str) or not note.strip() for note in notes
    ):
        raise ValueError("expected a nonempty list of published notes")
    # Keep general notes verbatim; omit descriptions of suites outside the lookup.
    suite_labels = {category.replace("_", " "): category for category in CATEGORIES}
    suite_labels.update({"agentic": "long_agentic", "browser use": "browser"})
    relevant_suites = {None, *categories}
    return [
        note for note in notes
        if suite_labels.get(note.partition(":")[0].lower()) in relevant_suites
    ] or None


def cost_value(row, column, parse, model, warnings):
    try:
        return parse(row.get(column, ""))
    except ValueError:
        warnings.append(f"cost.csv: invalid {column} for {model}")
        return None


def lookup(release, categories, models):
    published_date = release_date(release)
    categories = tuple(dict.fromkeys(categories))
    source = f"{BOARD}data/{release}/"
    try:
        scores = parse_scores(fetch_asset(source, "table.csv"))
    except (ValueError, csv.Error) as error:
        raise ValueError(f"{source}table.csv: {error}") from error

    warnings = []
    costs = {}
    notes = None
    try:
        cost_columns = (*CATEGORIES, *(f"nq_{category}" for category in CATEGORIES))
        costs = model_rows(fetch_asset(source, "cost.csv"), cost_columns)
    except (ValueError, csv.Error) as error:
        warnings.append(f"cost.csv: {error}")
    try:
        notes = parse_notes(fetch_asset(source, "notes.json"), categories)
    except ValueError as error:
        warnings.append(f"notes.json: {error}")

    results = []
    for model in dict.fromkeys(models):
        for category in categories:
            score = scores.get(model, {}).get(category)
            count = normalized_cost = None
            if model in scores:
                row = costs.get(model, {})
                total = cost_value(row, category, number, model, warnings)
                count = cost_value(row, f"nq_{category}", task_count, model, warnings)
                if score and count and total is not None:
                    fraction = score / 100
                    normalized = (total / count) / fraction if fraction else math.inf
                    if math.isfinite(normalized):
                        normalized_cost = normalized
                    else:
                        warnings.append(f"cost.csv: normalized cost out of range for {model} / {category}")
            results.append({
                "model": model,
                "category": category,
                "model_found": model in scores,
                "score": score,
                "task_count": count,
                "normalized_cost_usd": normalized_cost,
            })
    return {
        "attribution": {"name": "LiveBench 2.0", "url": BOARD},
        "release": release,
        "release_date": published_date.isoformat(),
        "source": source,
        "notes": notes,
        "results": results,
        "warnings": warnings,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Example: python scripts/livebench.py --category coding --model gpt-6.2-sol",
        allow_abbrev=False,
    )
    parser.add_argument("--category", choices=CATEGORIES, action="append", required=True,
                        help="published suite header; repeat to compare suites")
    parser.add_argument("--model", action="append", required=True,
                        help="exact published benchmark model ID; repeat to compare models")
    parser.add_argument("--release", default=DEFAULT_RELEASE, metavar="YYYYMMDD",
                        help=f"official release date (default: {DEFAULT_RELEASE})")
    args = parser.parse_args(argv)
    if any(not model.strip() for model in args.model):
        parser.error("--model requires a nonempty benchmark ID")
    try:
        result = lookup(args.release, args.category, args.model)
    except ValueError as error:
        print(f"livebench: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, separators=(",", ":"), allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
