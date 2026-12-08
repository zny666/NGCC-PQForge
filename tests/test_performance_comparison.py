import csv
import json
import math
from pathlib import Path
import statistics
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from generate_performance_comparison import generate, measured_target


class ComparisonTests(unittest.TestCase):
    def paths(self):
        root = Path(__file__).resolve().parents[1]
        return root / "benchmarks/data/aarch64/performance.json", root / "metadata/ngcc/candidates.json"

    def test_final_data_is_the_only_source_and_covers_all_candidates(self):
        data, inventory = self.paths()
        with tempfile.TemporaryDirectory() as output:
            result = generate(data, inventory, output)
            self.assertEqual((result["candidates"], result["profiles"], result["operation_rows"]), (119, 589, 1707))
            self.assertEqual(result["samples"], 15472)
            self.assertEqual(result["optimized"], {})
            baseline = Path(output) / "ngcc/aarch64"
            with (baseline / "comparison.csv").open() as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(len({r["candidate_id"] for r in rows}), 119)
            self.assertEqual(len({(r["candidate_id"], r["parameter"], r["backend"], r["api"]) for r in rows}), 589)
            self.assertEqual({r["backend"] for r in rows}, {"Reference_Implementation"})
            self.assertEqual({r["api"] for r in rows}, {"reference"})
            self.assertFalse((Path(output) / "ngcc-opt-aarch64/comparison.csv").exists())
            self.assertFalse((Path(output) / "ngcc-opt-aarch64").exists())
            self.assertFalse((Path(output) / "ngcc-opt-x86_64").exists())
            for old in ("COMPARISON.md", "comparison.csv", "optimized", "results"):
                self.assertFalse((Path(output) / old).exists())
            self.assertFalse({"source", "batch", "key", "api_parameter_label"} & set(rows[0]))
            self.assertNotIn("recheck", (baseline / "COMPARISON.md").read_text())
            chinese = (baseline / "COMPARISON.md").read_text()
            english = (baseline / "COMPARISON-en.md").read_text()
            self.assertIn("[English](COMPARISON-en.md)", chinese)
            self.assertIn("[中文](COMPARISON.md)", english)
            self.assertIn("../../../vendor/CANDIDATES-en.md", english)
            # Translation must retain every published measurement cell.
            chinese_rows = [line for line in chinese.splitlines() if line.startswith("| kem-")]
            english_rows = [line for line in english.splitlines() if line.startswith("| kem-")]
            self.assertEqual(chinese_rows, english_rows)
            self.assertNotIn("202612", (baseline / "comparison.csv").read_text())
            skipped = [r for r in rows if r["operation"] == "not_measured"]
            self.assertEqual(len(skipped), 9)
            self.assertTrue(all(r["mean_us"] == "" for r in skipped))
            document = json.loads(data.read_text())
            self.assertEqual(len(document["statuses"]), 589)
            self.assertEqual(len(document["records"]), 580)
            self.assertEqual(document["evidence"]["sample_count"], 15472)
            self.assertNotIn("evp", data.read_text().lower())
            self.assertNotIn("native", data.read_text().lower())
            record = next(r for r in document["records"] if r.get("module") == "kem-12/lib/libCTL-3329-2048.so")
            row = next(r for r in rows if r["candidate_id"] == "kem-12" and r["parameter"] == "CTL-3329-2048" and r["operation"] == "keygen")
            self.assertEqual(row["samples"], "90")
            self.assertTrue(math.isclose(float(row["mean_us"]),
                statistics.mean(s["keygen"] for s in record["data"]["measurements"]) / 1000))

    def test_reference_generation_preserves_existing_optimized_results(self):
        data, inventory = self.paths()
        with tempfile.TemporaryDirectory() as output:
            optimized = Path(output) / "ngcc-opt-aarch64"
            optimized.mkdir()
            csv_bytes = (
                b"candidate_id,parameter,backend,api,operation,samples,mean_us\r\n"
                b"kem-04,128,AArch64_Assembly,reference,encaps,30,12.5\r\n"
                b"sign-12,512,AArch64_Assembly,reference,sign,5,1500000\r\n"
            )
            readme_bytes = (
                b"# AArch64 optimized results\r\n\r\n"
                b"[Complete CSV](comparison.csv)\r\n"
            )
            (optimized / "comparison.csv").write_bytes(csv_bytes)
            (optimized / "README.md").write_bytes(readme_bytes)

            result = generate(data, inventory, output)

            self.assertEqual((result["candidates"], result["profiles"], result["operation_rows"]),
                             (119, 589, 1707))
            self.assertEqual(result["optimized"], {})
            baseline = Path(output) / "ngcc/aarch64"
            with (baseline / "comparison.csv").open() as file:
                self.assertEqual(len(list(csv.DictReader(file))), 1707)
            self.assertTrue((baseline / "COMPARISON.md").is_file())
            self.assertEqual((optimized / "comparison.csv").read_bytes(), csv_bytes)
            self.assertEqual((optimized / "README.md").read_bytes(), readme_bytes)
            self.assertEqual({p.name for p in optimized.iterdir()}, {"comparison.csv", "README.md"})

    def test_duplicates_cannot_generate_a_partial_comparison(self):
        data, inventory = self.paths()
        with tempfile.TemporaryDirectory() as directory:
            document = json.loads(data.read_text())
            document["statuses"][-1] = document["statuses"][0]
            path = Path(directory) / "data.json"
            path.write_text(json.dumps(document))
            with self.assertRaisesRegex(ValueError, "589 unique"):
                generate(path, inventory, Path(directory) / "output")
            self.assertFalse((Path(directory) / "output").exists())

    def test_integrated_profiles_cannot_reenter_published_data(self):
        data, inventory = self.paths()
        with tempfile.TemporaryDirectory() as directory:
            document = json.loads(data.read_text())
            document["statuses"].append({"key": "integrated-fixture", "kind": "integrated",
                                         "api": "evp", "status": "pass"})
            path = Path(directory) / "data.json"
            path.write_text(json.dumps(document))
            with self.assertRaisesRegex(ValueError, "reference profiles only"):
                generate(path, inventory, Path(directory) / "output")
            self.assertFalse((Path(directory) / "output").exists())

    def test_reference_label_cannot_hide_an_optimized_measurement(self):
        data, inventory = self.paths()
        with tempfile.TemporaryDirectory() as directory:
            document = json.loads(data.read_text())
            status = next(r for r in document["statuses"] if r["kind"] == "ngcc" and r["status"] == "pass")
            status["backend"] = "neon"
            path = Path(directory) / "data.json"
            path.write_text(json.dumps(document))
            with self.assertRaisesRegex(ValueError, "baseline must use"):
                generate(path, inventory, Path(directory) / "output")

    def test_target_aliases_and_rva23_profile_requirement(self):
        self.assertEqual(measured_target({"architecture": "arm64"}), "aarch64")
        self.assertEqual(measured_target({"architecture": "aarch64"}), "aarch64")
        with self.assertRaisesRegex(ValueError, "RVA23U64"):
            measured_target({"architecture": "riscv64"})
        self.assertEqual(measured_target({"architecture": "riscv64", "isa_profile": "RVA23U64"}), "rva23")
        subset = {"architecture": "riscv64", "isa_profile": "RVA23U64-subset",
                  "isa_actual": "rv64gcv_zvbb", "isa_deviations": ["Zacas", "Zabha"]}
        self.assertEqual(measured_target(subset), "rva23")
        with self.assertRaisesRegex(ValueError, "RVA23U64"):
            measured_target({"architecture": "riscv64", "isa_profile": "RVA23U64-subset"})


if __name__ == "__main__":
    unittest.main()
