import csv
import io
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import cleaning_bid_estimator as cleaning  # noqa: E402
import permit_scope_tagger as tagger  # noqa: E402
import signage_budget_estimator as signage  # noqa: E402

SAMPLE_CSV = os.path.join(ROOT, "samples", "us_commercial_permits_sample.csv")
SAMPLE_JSON = os.path.join(ROOT, "samples", "us_commercial_permits_sample.json")


def run_cli(script, *args, stdin=None):
    return subprocess.run([sys.executable, os.path.join(ROOT, "tools", script), *args],
                          input=stdin, capture_output=True, text=True, check=False)


class CleaningTests(unittest.TestCase):
    def test_office_rough_and_final(self):
        r = cleaning.estimate(10000, "office", ["rough", "final"])
        self.assertEqual((r["low_usd"], r["high_usd"]), (3000, 6000))
        self.assertEqual([ln["phase"] for ln in r["lines"]], ["rough", "final"])

    def test_facility_multiplier_and_minimum(self):
        med = cleaning.estimate(10000, "medical", ["final"])
        off = cleaning.estimate(10000, "office", ["final"])
        self.assertGreater(med["low_usd"], off["low_usd"])
        small = cleaning.estimate(500, "warehouse", ["touchup"])
        self.assertEqual(small["low_usd"], cleaning.MIN_PER_PHASE)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            cleaning.estimate(100, "office")
        with self.assertRaises(ValueError):
            cleaning.estimate(5000, "spaceship")
        with self.assertRaises(ValueError):
            cleaning.estimate(5000, "office", ["deep"])

    def test_cli_text_and_json(self):
        out = run_cli("cleaning_bid_estimator.py", "--sqft", "12000", "--facility", "restaurant")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("Total", out.stdout)
        out = run_cli("cleaning_bid_estimator.py", "--sqft", "12000", "--phase", "final", "--json")
        self.assertEqual(json.loads(out.stdout)["low_usd"], 2400)


class SignageTests(unittest.TestCase):
    def test_channel_letters(self):
        r = signage.estimate("channel_lit", 20, "strip", "retail", addons=False)
        # 20 ft x 2.5 ft = 50 sq ft at $90 to $160, plus permit allowance
        self.assertEqual(r["lines"][0]["low_usd"], 4500)
        self.assertEqual(r["low_usd"], 4900)
        self.assertEqual(r["high_usd"], 9500)

    def test_fixed_sign_and_addons(self):
        r = signage.estimate("pylon", 20, "standalone", "auto", addons=True)
        self.assertEqual(len(r["lines"]), 3)
        self.assertEqual(r["lines"][1]["low_usd"], 1500)

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            signage.estimate("neon_bird", 20)
        with self.assertRaises(ValueError):
            signage.estimate("channel_lit", 200)

    def test_cli(self):
        out = run_cli("signage_budget_estimator.py", "--sign", "monument", "--facade", "office", "--json")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertGreater(json.loads(out.stdout)["high_usd"], 0)
        out = run_cli("signage_budget_estimator.py", "--sign", "blade", "--business", "restaurant")
        self.assertIn("Total", out.stdout)


class TaggerTests(unittest.TestCase):
    def test_restaurant_fit_out(self):
        keys = tagger.tag("Tenant improvement for a new restaurant with kitchen hood, sprinkler and channel letter signage")
        for k in ("signage", "fire_protection", "cleaning", "hvac"):
            self.assertIn(k, keys)

    def test_roof_and_demo(self):
        keys = tagger.tag("Tear-off and replace existing roof with new TPO membrane, remove debris")
        self.assertIn("roofing", keys)
        self.assertIn("dumpster", keys)

    def test_low_voltage_and_paving(self):
        self.assertIn("low_voltage", tagger.tag("Install access control, CCTV and data cabling on the fifth floor"))
        self.assertIn("paving", tagger.tag("New parking lot with asphalt paving and curb work"))

    def test_empty_text(self):
        self.assertEqual(tagger.tag(""), [])

    def test_csv_tagging(self):
        src = io.StringIO("id,description\n1,New construction of a retail store with signage\n2,Replace water heater\n")
        dst = io.StringIO()
        counts = tagger.tag_csv(csv.DictReader(src), dst)
        rows = list(csv.DictReader(io.StringIO(dst.getvalue())))
        self.assertIn("Commercial signage", rows[0]["likely_trades"])
        self.assertEqual(rows[1]["trade_count"], "0")
        self.assertGreater(counts["signage"], 0)

    def test_missing_column(self):
        with self.assertRaises(ValueError):
            tagger.tag_csv(csv.DictReader(io.StringIO("a,b\n1,2\n")), io.StringIO())

    def test_cli_on_sample(self):
        out = run_cli("permit_scope_tagger.py", SAMPLE_CSV)
        self.assertEqual(out.returncode, 0, out.stderr)
        rows = list(csv.DictReader(io.StringIO(out.stdout)))
        self.assertEqual(len(rows), 50)
        self.assertIn("likely_trades", rows[0])
        out = run_cli("permit_scope_tagger.py", "--text", "-", stdin="Install new rooftop HVAC unit")
        self.assertIn("hvac", json.loads(out.stdout)["trades"])


class SampleTests(unittest.TestCase):
    PUBLIC = {"city", "issue_date", "zip_code", "project_category", "valuation_usd", "sqft",
              "clean_summary", "matched_trades", "est_contract_range"}

    def test_csv_shape(self):
        with open(SAMPLE_CSV, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 50)
        self.assertEqual(set(rows[0].keys()), self.PUBLIC)
        self.assertEqual(len({r["city"] for r in rows}), 10)

    def test_json_matches_csv(self):
        with open(SAMPLE_JSON, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(data["record_count"], 50)
        self.assertEqual(set(data["records"][0]) - {"trade_estimates"}, self.PUBLIC)

    def test_no_contact_fields_or_patterns(self):
        import re
        with open(SAMPLE_JSON, encoding="utf-8") as fh:
            text = fh.read()
        self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.\w+", text), "email found")
        self.assertIsNone(re.search(r"\(?\b\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}\b", text), "phone found")
        self.assertNotIn("linkedin", text.lower())
        for key in ("address", "permit_number", "contractor", "owner", "phone", "email"):
            self.assertNotIn(f'"{key}', text)


if __name__ == "__main__":
    unittest.main()
