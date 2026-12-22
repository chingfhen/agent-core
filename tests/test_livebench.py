import ast
from contextlib import redirect_stderr, redirect_stdout
import csv
from io import BytesIO, StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import MagicMock, call, patch
from urllib.error import HTTPError, URLError


SCRIPTS = Path(__file__).resolve().parents[1] / "skills/ambitious-execution/scripts"
# Loading the helper must not create bytecode inside the tracked skill payload.
with patch.object(sys, "path", [str(SCRIPTS), *sys.path]), patch.object(sys, "dont_write_bytecode", True):
    import _public_https
    import livebench

CATEGORIES = ("long_agentic", "reasoning", "coding", "browser", "data_analysis", "research", "design")
RELEASE = "20261106"
SOURCE = "https://livebench.ai/data/20261106/"
MODEL = "example-v2"


def csv_text(header, *rows):
    stream = StringIO(newline="")
    csv.writer(stream).writerows((header, *rows))
    return stream.getvalue()


def assets_for(scores=None, costs=None, notes=None):
    return {
        "table.csv": scores if scores is not None else csv_text(("model", *CATEGORIES),
                                                               (MODEL, *(50,) * 7)),
        "cost.csv": costs if costs is not None else csv_text(
            ("model", *CATEGORIES, *(f"nq_{category}" for category in CATEGORIES)),
            ("unrelated", *(999,) * 14),
            (MODEL, *(12,) * 7, *(4,) * 7),
        ),
        "notes.json": notes if notes is not None else json.dumps([
            "Models run at their highest supported effort.",
            "New in this release: design grading changed.",
        ]),
    }


class LiveBenchTests(unittest.TestCase):
    def run_lookup(self, assets, categories=("coding",), models=(MODEL,), release=RELEASE):
        def fetch(source, filename):
            asset = assets[filename]
            if isinstance(asset, Exception):
                raise asset
            return asset

        with patch.object(livebench, "fetch_asset", side_effect=fetch) as requested:
            result = livebench.lookup(release, categories, models)
        return result, requested.call_args_list

    def test_selects_exact_ids_and_all_seven_categories_in_one_release(self):
        result, requests = self.run_lookup(assets_for(), CATEGORIES + ("coding",),
                                           (MODEL, "Example-v2", "example-v2-fast", MODEL))
        self.assertEqual(result["source"], SOURCE)
        self.assertEqual(result["release_date"], "2026-11-06")
        self.assertEqual(result["attribution"]["name"], "LiveBench 2.0")
        self.assertEqual(requests, [call(SOURCE, name) for name in
                                    ("table.csv", "cost.csv", "notes.json")])
        rows = result["results"]
        self.assertEqual(len(rows), 21)
        self.assertEqual([row["category"] for row in rows[:7]], list(CATEGORIES))
        self.assertTrue(all(row["model_found"] and row["score"] == 50
                            and row["task_count"] == 4 and row["normalized_cost_usd"] == 6
                            for row in rows[:7]))
        self.assertTrue(all(not row["model_found"] and row["score"] is None
                            and row["task_count"] is None and row["normalized_cost_usd"] is None
                            for row in rows[7:]))
        self.assertEqual(result["warnings"], [])

    def test_zeroes_missing_metrics_and_missing_cost_rows_are_distinct(self):
        scores = "model,coding,browser,research\nexample-v2,0,N/A,65\nother,50,,80\n"
        costs = "model,coding,nq_coding,browser,nq_browser,research,nq_research\nexample-v2,0,5,0,0,0,5\n"
        result, _ = self.run_lookup(assets_for(scores, costs),
                                    ("coding", "browser", "research", "design"), (MODEL, "other"))
        rows = result["results"]
        self.assertEqual([(row["score"], row["task_count"], row["normalized_cost_usd"]) for row in rows],
                         [(0, 5, None), (None, 0, None), (65, 5, 0), (None, None, None),
                          (50, None, None), (None, None, None), (80, None, None), (None, None, None)])
        self.assertTrue(all(row["model_found"] for row in rows))

    def test_unusable_required_score_asset_fails_without_fallback(self):
        cases = (
            (ValueError("HTTP 404"), "HTTP 404"),
            ("model,coding\nexample-v2,\n", "no published scores"),
            ("model,unknown\nexample-v2,50\n", "invalid CSV headers"),
            ("model,coding,coding\nexample-v2,50,50\n", "invalid CSV headers"),
            ("model,coding\nexample-v2\n", "wrong number of CSV fields"),
            ("model,coding\nexample-v2,50\nexample-v2,55\n", "duplicate model ID"),
            *((f"model,coding\nexample-v2,{value}\n", "invalid score")
              for value in ("NaN", "Inf", "-1", "101", "broken")),
        )
        for asset, message in cases:
            with self.subTest(asset=asset), patch.object(livebench, "fetch_asset") as fetch:
                if isinstance(asset, Exception):
                    fetch.side_effect = asset
                else:
                    fetch.return_value = asset
                with self.assertRaisesRegex(ValueError, message):
                    livebench.lookup(RELEASE, ("coding",), (MODEL,))
                fetch.assert_called_once_with(SOURCE, "table.csv")

    def test_bad_optional_assets_warn_without_discarding_scores(self):
        for costs, notes in (
            (ValueError("HTTP 404"), ValueError("request timed out")),
            ("model,coding\nexample-v2,12\nexample-v2,15\n", '{"wrong": "shape"}'),
            ("model,unrecognized\nexample-v2,12\n", "{invalid JSON"),
        ):
            with self.subTest(costs=costs, notes=notes):
                assets = assets_for()
                assets.update({"cost.csv": costs, "notes.json": notes})
                result, _ = self.run_lookup(assets)
                self.assertEqual(result["results"][0]["score"], 50)
                self.assertIsNone(result["results"][0]["normalized_cost_usd"])
                self.assertIsNone(result["results"][0]["task_count"])
                self.assertIsNone(result["notes"])
                self.assertEqual([warning.split(":")[0] for warning in result["warnings"]],
                                 ["cost.csv", "notes.json"])

    def test_bad_optional_values_affect_only_corresponding_metrics(self):
        costs = ("model,coding,nq_coding,research,nq_research,browser,nq_browser,design,nq_design\n"
                 "example-v2,NaN,4,10,2.5,-1,-1,8,0\n")
        result, _ = self.run_lookup(assets_for(costs=costs), ("coding", "research", "browser", "design"))
        self.assertEqual([row["task_count"] for row in result["results"]], [4, None, None, 0])
        self.assertTrue(all(row["normalized_cost_usd"] is None for row in result["results"]))
        self.assertEqual(len(result["warnings"]), 4)

    def test_notes_keep_published_effort_and_release_text(self):
        notes = ["Design: unrelated suite.", "Coding: relevant suite.", "Models run at max effort.",
                 "New in this release: coding changed."]
        result, _ = self.run_lookup(assets_for(notes=json.dumps(notes)))
        self.assertEqual(result["notes"], notes[1:])

    def test_cli_help_invalid_inputs_and_failure(self):
        arguments = ["--category", "coding", "--model", MODEL]
        with patch.object(livebench, "fetch_asset", side_effect=ValueError("HTTP 404")) as fetch:
            for args, exit_code in [
                (["--help"], 0), ([], 2), (["--category", "unknown", "--model", MODEL], 2),
                (["--category", "coding", "--model", ""], 2),
            ]:
                with self.subTest(args=args), redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()):
                    with self.assertRaises(SystemExit) as error:
                        livebench.main(args)
                    self.assertEqual(error.exception.code, exit_code)
                    if exit_code == 0:
                        self.assertIn("Example:", out.getvalue())
            for invalid in ("20260229", "../20261216", "２０２６１２１６"):
                with self.subTest(release=invalid), redirect_stderr(StringIO()) as err:
                    self.assertEqual(livebench.main([*arguments, "--release", invalid]), 1)
                    self.assertIn("YYYYMMDD", err.getvalue())
            fetch.assert_not_called()
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                self.assertEqual(livebench.main(arguments), 1)
            self.assertEqual(out.getvalue(), "")
            self.assertIn(f"/{livebench.DEFAULT_RELEASE}/table.csv: HTTP 404", err.getvalue())

    def test_explicit_release_failure_never_fetches_the_pin(self):
        arguments = ["--category", "coding", "--model", MODEL, "--release", RELEASE]
        with patch.object(livebench, "fetch_asset", side_effect=ValueError("HTTP 404")) as fetch:
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                self.assertEqual(livebench.main(arguments), 1)
        fetch.assert_called_once_with(SOURCE, "table.csv")
        self.assertEqual(out.getvalue(), "")
        self.assertIn(f"/{RELEASE}/table.csv: HTTP 404", err.getvalue())

    def test_cli_success_outputs_only_json(self):
        with patch.object(livebench, "fetch_asset", side_effect=lambda _, name: assets_for()[name]):
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                self.assertEqual(livebench.main(["--category", "coding", "--model", MODEL]), 0)
        self.assertEqual(err.getvalue(), "")
        self.assertEqual(json.loads(out.getvalue())["results"][0]["score"], 50)

    def test_fetch_limits_and_redirect_policy(self):
        response = MagicMock()
        response.status = 200
        response.headers = {"Content-Length": "4"}
        response.read.return_value = b"text"
        with patch.object(_public_https, "build_opener") as build:
            opener = build.return_value
            opener.open.return_value.__enter__.return_value = response
            self.assertEqual(livebench.fetch_asset(SOURCE, "table.csv"), "text")
            opener.open.assert_called_once()
            request = opener.open.call_args.args[0]
            self.assertEqual(request.full_url, SOURCE + "table.csv")
            self.assertEqual(request.get_method(), "GET")
            self.assertIsNone(request.data)
            self.assertEqual(dict(request.header_items()), {"User-agent": "AgentCore-AmbitiousExecution/1.0"})
            self.assertEqual(opener.open.call_args.kwargs, {"timeout": _public_https.ASSET_TIMEOUT})
            response.read.assert_called_once_with(_public_https.MAX_ASSET_BYTES + 1)
            self.assertIsNone(build.call_args.args[0].redirect_request(
                None, None, 302, "", {}, "https://example.invalid/"))

            response.read.return_value = b"bad"
            with self.assertRaisesRegex(ValueError, "incomplete response"):
                livebench.fetch_asset(SOURCE, "table.csv")
            response.headers = {}
            response.read.return_value = b"x" * (_public_https.MAX_ASSET_BYTES + 1)
            with self.assertRaisesRegex(ValueError, "size limit"):
                livebench.fetch_asset(SOURCE, "table.csv")
            for error, message in (
                (HTTPError(SOURCE, 302, "Found", {}, BytesIO()), "HTTP 302"),
                (URLError("unavailable"), "URLError"),
                (TimeoutError(), "timed out"),
            ):
                with self.subTest(error=error):
                    opener.open.side_effect = error
                    with self.assertRaisesRegex(ValueError, message):
                        livebench.fetch_asset(SOURCE, "table.csv")

        with patch.object(_public_https, "Thread") as worker, patch.object(_public_https, "Future") as future:
            result = future.return_value.result
            result.side_effect = _public_https.FutureTimeoutError()
            with self.assertRaisesRegex(ValueError, "request timed out"):
                livebench.fetch_asset(SOURCE, "table.csv")
            self.assertTrue(worker.call_args.kwargs["daemon"])
            result.assert_called_once_with(timeout=_public_https.ASSET_TIMEOUT)

    def test_helper_parses_on_python_310(self):
        for name in ("livebench.py", "_public_https.py"):
            ast.parse((SCRIPTS / name).read_text(encoding="utf-8"), feature_version=(3, 10))
