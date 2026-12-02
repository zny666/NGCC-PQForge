import sys
from pathlib import Path
import unittest
import json
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from benchmark_recheck import describe, validate, publish, CASES
from benchmark_all import sha, write


class RecheckTests(unittest.TestCase):
    def data(self):
        return {"schema": 1, "validation": "pass", "unit": "ns", "samples": 3,
                "cpu_timer": "CLOCK_PROCESS_CPUTIME_ID", "id": "fixture",
                "scope": "pqforge-reference-api", "public_case_fnv1a64": ["a", "b", "c"],
                "measurements": [{"sign": x} for x in (1000000, 2000000, 10000000)],
                "cpu_measurements": [{"sign": x} for x in (1000000, 2000000, 3000000)]}

    def test_clocks_remain_paired_at_wall_outlier(self):
        data = self.data()
        validate(data, {"id": "fixture", "module": "fixture.so", "operation": "sign"}, 3)
        stats = describe(data, "sign")
        self.assertEqual(stats["median_wall_ms"], 2)
        self.assertEqual(stats["max_wall_ms"], 10)
        self.assertEqual(stats["cpu_at_max_wall_ms"], 3)
        self.assertEqual(stats["max_wall_minus_cpu_ms"], 7)

    def test_partial_or_unpaired_samples_are_rejected(self):
        for mutation in ("partial", "missing_cpu", "negative"):
            data = self.data()
            if mutation == "partial": data["validation"] = "partial"
            if mutation == "missing_cpu": data["cpu_measurements"].pop()
            if mutation == "negative": data["cpu_measurements"][0]["sign"] = -1
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                validate(data, {"id": "fixture", "module": "fixture.so", "operation": "sign"}, 3)

    def test_publication_checks_completion_samples_and_statistics(self):
        with tempfile.TemporaryDirectory() as directory:
            source, output = Path(directory) / "run", Path(directory) / "published"
            (source / "raw").mkdir(parents=True)
            records, summaries, statuses = [], [], []
            for index, case in enumerate([*CASES, CASES[-1]]):
                fixed = index == len(CASES)
                data = self.data()
                operation = case["operation"]
                data.update(id=case["id"], algorithm=case["id"], actual_backend="scalar")
                data["measurements"] = [{operation: 1000000}] * 3
                data["cpu_measurements"] = [{operation: 990000}] * 3
                data["scope"] = "pqforge-reference-api" if "module" in case else (
                    "evp-fixed-input-decaps" if fixed else "evp-api")
                key = str(index)
                write(source / "raw" / (key + ".json"), data)
                records.append({"id": case["id"], "key": key, "fixed_input": fixed, "data": data,
                                "raw_sha256": sha(source / "raw" / (key + ".json"))})
                summaries.append({"key": key, **describe(data, operation)})
                statuses.append({"key": key, "status": "pass"})
            document = {"status": "running", "process_recovery": {"restored_at": "fixture"},
                        "protocol": {"batches": 1, "samples_per_batch": 3,
                                     "fixed_decapsulation_control_samples": 3},
                        "records": records, "summary": summaries, "statuses": statuses,
                        "deterministic_case_checksums": {}}
            write(source / "performance.json", document)
            with self.assertRaisesRegex(ValueError, "must complete"):
                publish(source, output)
            document["status"] = "complete"
            document["summary"][0]["mean_wall_ms"] = 10
            write(source / "performance.json", document)
            with self.assertRaisesRegex(ValueError, "statistics differ"):
                publish(source, output)
            document["summary"][0]["mean_wall_ms"] = 1
            write(source / "performance.json", document)
            self.assertEqual(publish(source, output)["samples"], 15)
            published = json.loads((output / "performance.json").read_text())
            self.assertNotIn("process_recovery", published)


if __name__ == "__main__":
    unittest.main()
