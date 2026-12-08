"""Prevent partial collections and changed samples from becoming public evidence."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from benchmark_all import sha, write
from publish_benchmark_results import publish


class PublicationTests(unittest.TestCase):
    def fixture(self, folder):
        source = Path(folder) / "run"
        source.mkdir()
        raw = source / "samples.json"
        write(raw, {"schema": 1, "validation": "pass", "unit": "ns", "samples": 3,
                    "id": "fixture", "instance": "fixture", "measurements": [{"derive_a": 0}] * 3})
        row = {"key": "fixture", "id": "fixture", "instance": "fixture", "kind": "ngcc",
               "backend": "reference", "api": "reference", "profile_origin": "fixture",
               "status": "pass", "samples": 3, "raw_path": "samples.json", "raw_sha256": sha(raw)}
        batch = {"status": "complete", "expected_profiles": 1, "expected_measured_profiles": 1,
                 "records": [row], "process_recovery": {"restored_at": "fixture"}, "tool_sha256": "fixture"}
        write(source / "baseline.json", batch)
        return source, batch

    def test_rejects_unfinished_or_duplicate_profiles(self):
        with tempfile.TemporaryDirectory() as folder:
            source, batch = self.fixture(folder)
            batch["status"] = "running"
            write(source / "baseline.json", batch)
            with self.assertRaisesRegex(ValueError, "completed"):
                publish(source, Path(folder) / "published")
            batch.update(status="complete", expected_profiles=2, expected_measured_profiles=2)
            batch["records"].append(batch["records"][0])
            write(source / "baseline.json", batch)
            with self.assertRaisesRegex(ValueError, "duplicate"):
                publish(source, Path(folder) / "published")

    def test_changed_sample_is_rejected_before_writing(self):
        with tempfile.TemporaryDirectory() as folder:
            source, _ = self.fixture(folder)
            (source / "samples.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "sample bytes"):
                publish(source, Path(folder) / "published")
            self.assertFalse((Path(folder) / "published").exists())

    def test_export_retains_clock_limited_samples_and_omits_process_details(self):
        with tempfile.TemporaryDirectory() as folder:
            source, _ = self.fixture(folder)
            output = Path(folder) / "published"
            write(source / "sleep-audit-fixture.json", {
                "status": "fixture", "archived_partial": "/private/cache/file.json"})
            result = publish(source, output)
            self.assertEqual(result["status_counts"], {"pass": 1})
            data = json.loads((output / "performance.json").read_text())
            self.assertEqual(data["summary"][0]["timing_status"], "below_clock_resolution")
            self.assertNotIn("process_recovery", data["evidence"])
            self.assertEqual(data["evidence"]["sleep_audits"], [{"status": "fixture"}])
            self.assertNotIn("result_file_mtime_utc", data["statuses"][0])
            self.assertIn("data_sha256", data["records"][0])
            self.assertEqual(data["records"][0]["data"]["measurements"][0]["derive_a"], 0)
            chinese = (output / "README.md").read_text()
            english = (output / "README-en.md").read_text()
            self.assertIn("[English](README-en.md)", chinese)
            self.assertIn("[中文](README.md)", english)
            self.assertIn("performance.json", english)

    def test_integrated_api_records_are_not_published(self):
        with tempfile.TemporaryDirectory() as folder:
            source, batch = self.fixture(folder)
            for api in ("native", "evp"):
                batch["records"].append({"key": api, "id": api, "kind": "integrated",
                                         "api": api, "status": "pass", "samples": 30})
            batch.update(expected_profiles=3, expected_measured_profiles=3)
            write(source / "baseline.json", batch)
            output = Path(folder) / "published"
            publish(source, output)
            data = json.loads((output / "performance.json").read_text())
            self.assertEqual(len(data["statuses"]), 1)
            self.assertEqual(len(data["records"]), 1)
            self.assertEqual(data["evidence"]["expected_profiles"], 1)
            self.assertEqual(data["evidence"]["sample_count"], 3)

    def test_reference_label_cannot_hide_other_api_samples(self):
        with tempfile.TemporaryDirectory() as folder:
            source, batch = self.fixture(folder)
            raw = source / "samples.json"
            data = json.loads(raw.read_text())
            data["scope"] = "evp-api"
            write(raw, data)
            batch["records"][0]["raw_sha256"] = sha(raw)
            write(source / "baseline.json", batch)
            output = Path(folder) / "published"
            with self.assertRaisesRegex(ValueError, "reference implementation and API"):
                publish(source, output)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
