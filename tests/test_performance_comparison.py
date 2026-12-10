import csv
import json
import math
from pathlib import Path
import statistics
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from generate_performance_comparison import generate, measured_target, optimized_tables


class ComparisonTests(unittest.TestCase):
    def test_reference_regeneration_retains_memory_navigation(self):
        data, inventory = self.paths()
        with tempfile.TemporaryDirectory() as output:
            memory = Path(output) / "ngcc/memory/aarch64"
            memory.mkdir(parents=True)
            (memory / "samples.json").write_text("{}")
            generate(data, inventory, output)
            baseline = Path(output) / "ngcc/aarch64"
            chinese = (baseline / "README.md").read_text()
            english = (baseline / "README-en.md").read_text()
            self.assertIn("../memory/aarch64/README.md", chinese)
            self.assertIn("../memory/aarch64/README-en.md", english)
            for text in (chinese, english):
                self.assertIn("../../ngcc-opt-aarch64/memory/comparison.csv", text)
                self.assertFalse(any(line.startswith("|") for line in text.splitlines()))
                self.assertLess(len(text.splitlines()), 30)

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
            chinese = (baseline / "README.md").read_text()
            english = (baseline / "README-en.md").read_text()
            self.assertNotIn("recheck", chinese)
            self.assertIn("[English](README-en.md)", chinese)
            self.assertIn("[中文](README.md)", english)
            self.assertIn("../../../vendor/CANDIDATES-en.md", english)
            self.assertEqual({p.name for p in baseline.iterdir()},
                             {"comparison.csv", "README.md", "README-en.md"})
            for document_text in (chinese, english):
                self.assertFalse(any(line.startswith("|") for line in document_text.splitlines()))
                self.assertLess(len(document_text.splitlines()), 30)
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
            self.assertTrue((baseline / "README.md").is_file())
            self.assertEqual((optimized / "comparison.csv").read_bytes(), csv_bytes)
            self.assertEqual((optimized / "README.md").read_bytes(), readme_bytes)
            self.assertEqual({p.name for p in optimized.iterdir()}, {"comparison.csv", "README.md"})

    def test_both_reference_targets_remove_stale_tables_and_keep_complete_csv(self):
        root = Path(__file__).resolve().parents[1]
        _, inventory = self.paths()
        for target, samples in (("aarch64", 15472), ("rva23", 13549)):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as output:
                baseline = Path(output) / "ngcc" / target
                baseline.mkdir(parents=True)
                original = (root / "benchmarks/ngcc" / target / "comparison.csv").read_bytes()
                (baseline / "comparison.csv").write_bytes(original)
                for _ in range(2):
                    for name in ("COMPARISON.md", "COMPARISON-en.md"):
                        (baseline / name).write_text("# stale table\n| candidate | timing |\n")
                    result = generate(root / "benchmarks/data" / target / "performance.json",
                                      inventory, output)
                    self.assertEqual(result["samples"], samples)
                    self.assertEqual((baseline / "comparison.csv").read_bytes(), original)
                    self.assertEqual({p.name for p in baseline.iterdir()},
                                     {"comparison.csv", "README.md", "README-en.md"})
                    for name in ("README.md", "README-en.md"):
                        notes = (baseline / name).read_text()
                        self.assertIn("(comparison.csv)", notes)
                        self.assertNotIn("COMPARISON", notes)
                        self.assertFalse(any(line.startswith("|") for line in notes.splitlines()))
                        self.assertLess(len(notes.splitlines()), 30)

    def test_legacy_simd_export_removes_tables_and_preserves_platform_notes(self):
        for target, backend, environment in (
                ("aarch64", "neon", {"architecture": "arm64"}),
                ("rva23", "rvv", {"architecture": "riscv64", "isa_profile": "RVA23U64"})):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as output:
                directory = Path(output) / ("ngcc-opt-" + target)
                directory.mkdir()
                notes = b"# Platform notes\n\nMeasured validation scope.\n"
                (directory / "README.md").write_bytes(notes)
                for name in ("COMPARISON.md", "COMPARISON-en.md"):
                    (directory / name).write_text("# stale table")
                base = {"candidate_id": "kem-01", "parameter": "test", "api": "native",
                        "status": "pass", "category": "kem", "algorithm": "test"}
                profiles = [dict(base, backend=value) for value in ("scalar", backend)]
                rows = [dict(profile, operation=operation, samples=3, mean_us=1)
                        for profile in profiles for operation in ("keygen", "encaps", "decaps")]
                result = optimized_tables(profiles, rows, environment, Path(output))
                self.assertEqual(result[target], {"profiles": 2, "operation_rows": 6})
                self.assertEqual((directory / "README.md").read_bytes(), notes)
                self.assertEqual({p.name for p in directory.iterdir()},
                                 {"comparison.csv", "README.md"})
                with (directory / "comparison.csv").open() as file:
                    exported = list(csv.DictReader(file))
                self.assertEqual(len(exported), 6)
                self.assertEqual({row["backend"] for row in exported}, {"scalar", backend})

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
