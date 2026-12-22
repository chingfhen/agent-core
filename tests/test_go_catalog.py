import ast
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timezone
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1] / "skills/ambitious-execution/scripts"
with patch.object(sys, "path", [str(SCRIPTS), *sys.path]), patch.object(sys, "dont_write_bytecode", True):
    import go_catalog


STANDARD = "opencode-go/deepseek-v4.1-flash"
FAST = STANDARD + "-fast"
CANONICAL = "deepseek/deepseek-v4.1-flash-1214"


def model(route, **fields):
    return {"id": route.split("/", 1)[1], "object": "model", **fields}


def catalog(*rows):
    return json.dumps({"object": "list", "data": rows})


class GoCatalogTests(unittest.TestCase):
    def test_projects_exact_routes_and_keeps_alias_economics_separate(self):
        condition = {"utc_days": {"in": ["mon"]}, "any": [
            {"all": [{"utc_hours": {"gte": "01:00"}}, {"utc_hours": {"lt": "04:00"}}]},
        ]}
        rows = [
            model(STANDARD, canonical_id=CANONICAL,
                  capabilities={"tools": {"supported": True}, "reasoning": {"effort": ["low", "max"]}},
                  cost={"text": {"input": {"price": 0.15, "cache": {"read": 0.003}}, "output": {"price": 0.6}},
                        "multipliers": [{"when": condition, "factor": 2}]},
                  go={"monthly_usage": {"go": 100, "go-plus": 200, "go-teams": 105}}),
            model(FAST, canonical_id=CANONICAL,
                  cost={"text": {"input": {"price": 0.3, "cache": {"read": 0.006}}, "output": {"price": 1.2}}},
                  go={"monthly_usage": {"go": 20}}),
            model("opencode-go/unrequested", description="Do not print whole catalog rows"),
        ]
        missing = STANDARD.upper().replace("OPENCODE-GO", "opencode-go")
        with patch.object(go_catalog, "fetch_text", return_value=catalog(*rows)) as fetch:
            with patch.object(go_catalog, "datetime") as clock:
                clock.now.return_value = datetime(2026, 12, 22, tzinfo=timezone.utc)
                result = go_catalog.lookup([FAST, STANDARD, missing, FAST])
        fetch.assert_called_once_with("https://opencode.ai/inference/go/v1/models")
        clock.now.assert_called_once_with(timezone.utc)
        self.assertEqual(result["source"], go_catalog.SOURCE)
        self.assertEqual(result["retrieved_utc_date"], "2026-12-22")
        fast, standard, absent = result["results"]
        self.assertEqual([fast["route"], standard["route"]], [FAST, STANDARD])
        self.assertEqual([fast["status"], standard["status"]], ["found", "found"])
        self.assertEqual([fast["canonical_id"], standard["canonical_id"]], [CANONICAL, CANONICAL])
        self.assertEqual(fast["monthly_included_usage"], {"go": 20})
        self.assertEqual(standard["monthly_included_usage"], {"go": 100, "go-plus": 200, "go-teams": 105})
        self.assertEqual(fast["base_text_usd_per_million_tokens"],
                         {"input": 0.3, "output": 1.2, "cache_read": 0.006, "cache_write": None})
        self.assertEqual(standard["base_text_usd_per_million_tokens"],
                         {"input": 0.15, "output": 0.6, "cache_read": 0.003, "cache_write": None})
        self.assertTrue(standard["tools_supported"])
        self.assertEqual(standard["efforts"], ["low", "max"])
        self.assertEqual(standard["price_multipliers"], [{"factor": 2, "when": condition}])
        self.assertIsNone(fast["price_multipliers"])
        self.assertEqual(absent, {"route": missing, "status": "missing"})

    def test_zero_false_and_unpublished_values_remain_distinct(self):
        free = model(STANDARD, capabilities={"tools": {"supported": False}},
                     cost={"text": {"input": {"price": 0, "cache": {"read": 0, "write": {"30m": 0, "12h": 0.5}}}},
                           "multipliers": []},
                     go={"monthly_usage": {"go": 0, "go-plus": None}})
        with patch.object(go_catalog, "fetch_text", return_value=catalog(free, model(FAST))):
            found, missing_fields = go_catalog.lookup([STANDARD, FAST])["results"]
        self.assertEqual(found["base_text_usd_per_million_tokens"],
                         {"input": 0, "output": None, "cache_read": 0, "cache_write": {"30m": 0, "12h": 0.5}})
        self.assertEqual(found["monthly_included_usage"], {"go": 0, "go-plus": None})
        self.assertIs(found["tools_supported"], False)
        self.assertEqual(found["price_multipliers"], [])
        self.assertIsNone(missing_fields["monthly_included_usage"])
        self.assertIsNone(missing_fields["canonical_id"])
        self.assertIsNone(missing_fields["tools_supported"])
        self.assertIsNone(missing_fields["efforts"])
        self.assertTrue(all(value is None for value in missing_fields["base_text_usd_per_million_tokens"].values()))

    def test_malformed_requested_metadata_does_not_hide_valid_routes(self):
        bad_fields = [
            {"cost": {"text": {"input": {"price": False}}}},
            {"cost": {"multipliers": [{"factor": 2}]}},
            {"cost": {"multipliers": [{"factor": -2, "when": {"utc_days": {"in": ["mon"]}}}]}},
            {"go": {"monthly_usage": {"go": "100"}}},
            {"capabilities": {"reasoning": {"effort": "max"}}},
        ]
        for fields in bad_fields:
            with self.subTest(fields=fields):
                with patch.object(go_catalog, "fetch_text", return_value=catalog(model(STANDARD, **fields), model(FAST))):
                    bad, good = go_catalog.lookup([STANDARD, FAST])["results"]
                self.assertEqual(bad["status"], "malformed")
                self.assertEqual(bad["route"], STANDARD)
                self.assertTrue(bad["error"])
                self.assertEqual(good["status"], "found")

    def test_ambiguous_or_invalid_catalog_fails(self):
        cases = [
            (catalog(model(STANDARD), model(STANDARD)), "duplicate model ID"),
            (catalog({"id": ""}), "invalid model ID"),
            (catalog(None), "invalid model ID"),
            ('{"object":"list","data":{}}', "data array"),
            ('{"object":"list","data":[],"data":[]}', "duplicate JSON field"),
            ('{"object":"list","data":[NaN]}', "non-finite"),
            ('{"object":"list","data":[1e999]}', "non-finite"),
            ("not json", "invalid catalog JSON"),
        ]
        for text, message in cases:
            with self.subTest(message=message), patch.object(go_catalog, "fetch_text", return_value=text):
                with self.assertRaisesRegex(ValueError, message):
                    go_catalog.lookup([STANDARD])

    def test_cli_rejects_invalid_routes_and_reports_transport_failure(self):
        with patch.object(go_catalog, "fetch_text", side_effect=ValueError("request timed out")) as fetch:
            for route in ("deepseek-v4.1-flash", "openai/gpt-6-luna", "opencode-go/", STANDARD + "#max"):
                with self.subTest(route=route), redirect_stderr(StringIO()):
                    with self.assertRaises(SystemExit) as error:
                        go_catalog.main(["--route", route])
                    self.assertEqual(error.exception.code, 2)
            fetch.assert_not_called()
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                self.assertEqual(go_catalog.main(["--route", STANDARD]), 1)
            self.assertEqual(out.getvalue(), "")
            self.assertIn(f"{go_catalog.SOURCE}: request timed out", err.getvalue())

    def test_cli_success_outputs_only_json(self):
        with patch.object(go_catalog, "fetch_text", return_value=catalog(model(STANDARD))):
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                self.assertEqual(go_catalog.main(["--route", STANDARD, "--route", FAST]), 0)
        self.assertEqual(err.getvalue(), "")
        self.assertEqual([row["status"] for row in json.loads(out.getvalue())["results"]], ["found", "missing"])

    def test_helper_parses_on_python_310(self):
        ast.parse((SCRIPTS / "go_catalog.py").read_text(encoding="utf-8"), feature_version=(3, 10))
