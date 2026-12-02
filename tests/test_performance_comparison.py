import csv
import json
import math
from pathlib import Path
import statistics
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from generate_performance_comparison import generate


class ComparisonTests(unittest.TestCase):
    def paths(self):
        root = Path(__file__).resolve().parents[1]
        return (root / "benchmarks/results/20261202-macos-reference/performance.json",
                root / "benchmarks/results/20261203-macos-recheck/performance.json",
                root / "metadata/ngcc/candidates.json")

    def test_all_candidates_statuses_and_repeat_means_are_in_the_comparison(self):
        baseline, recheck, inventory = self.paths()
        with tempfile.TemporaryDirectory() as output:
            result = generate(baseline, recheck, inventory, output)
            self.assertEqual((result["candidates"], result["profiles"], result["operation_rows"]), (119, 619, 1797))
            self.assertEqual(result["updated_profiles"], 4)
            with (Path(output) / "comparison.csv").open() as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(len({row["candidate_id"] for row in rows}), 119)
            self.assertEqual(len({row["key"] for row in rows}), 619)
            skipped = [row for row in rows if row["operation"] == "not_measured"]
            self.assertEqual(len(skipped), 9)
            self.assertTrue(all(row["mean_us"] == "" and row["median_us"] == "" for row in skipped))
            repeated = json.loads(recheck.read_text())
            values = [sample["keygen"] for record in repeated["records"] if record["id"] == "kem-12"
                      for sample in record["data"]["measurements"]]
            row = next(r for r in rows if r["key"] == "kem-12__lib__libCTL-3329-2048.so" and r["operation"] == "keygen")
            self.assertEqual(row["samples"], "90")
            self.assertTrue(math.isclose(float(row["mean_us"]), statistics.mean(values) / 1000))
            self.assertTrue(any(r["candidate_id"] == "kem-35" and r["api"] == "native" for r in rows))
            self.assertTrue(any(r["candidate_id"] == "kem-20" and r["api"] == "evp" for r in rows))

    def test_duplicate_profiles_cannot_generate_a_partial_comparison(self):
        baseline, recheck, inventory = self.paths()
        with tempfile.TemporaryDirectory() as folder:
            data = json.loads(baseline.read_text())
            data["statuses"][-1] = data["statuses"][0]
            changed = Path(folder) / "baseline.json"
            changed.write_text(json.dumps(data))
            repeat_data = json.loads(recheck.read_text())
            from benchmark_all import sha
            repeat_data["baseline_sha256"] = sha(changed)
            repeat = Path(folder) / "recheck.json"
            repeat.write_text(json.dumps(repeat_data))
            with self.assertRaisesRegex(ValueError, "619 unique"):
                generate(changed, repeat, inventory, Path(folder) / "output")
            self.assertFalse((Path(folder) / "output").exists())


if __name__ == "__main__":
    unittest.main()
