"""Check recovery ownership, valid timing summaries and checkpoint atomicity."""
import json
import copy
from pathlib import Path
import signal
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import benchmark_all as batch


class BatchTests(unittest.TestCase):
    def test_sleep_gap_excludes_clock_jitter_and_detects_suspend(self):
        self.assertEqual(batch.detected_sleep_seconds(None, None), 0)
        self.assertEqual(batch.detected_sleep_seconds(1000, 1500), 0)
        self.assertEqual(batch.detected_sleep_seconds(1000, 89_000_001_000), 89)

    def test_trine_exclusion_is_parameter_specific(self):
        queue = json.loads((Path(__file__).resolve().parents[1] /
                            "metadata/ngcc/performance-policy.json").read_text())
        candidates, modules = batch.performance_exclusions(queue), batch.module_performance_exclusions(queue)
        self.assertEqual(set(modules), {"sign-30/lib/libTRINE-512-Balanced.so",
                                       "sign-30/lib/libTRINE-512-ShortSig.so"})
        for name in ("TRINE-128-Balanced", "TRINE-256-ShortSig"):
            self.assertIsNone(batch.exclusion_reason(
                {"kind": "ngcc", "id": "sign-30", "path": f"sign-30/lib/lib{name}.so"}, candidates, modules))

    def test_zero_duration_is_clock_limited_and_negative_duration_is_rejected(self):
        row = batch.summarize({"measurements": [{"derive_a": 0}] * 3,
                               "samples": 3, "timer_resolution_ns": 42}, {})[0]
        self.assertEqual(row["zero_duration_samples"], 3)
        self.assertEqual(row["timing_status"], "below_clock_resolution")
        self.assertEqual(row["median_us"], 0)

    def test_uvw_source_candidate_is_excluded_from_performance(self):
        queue = json.loads((Path(__file__).resolve().parents[1] /
                            "metadata/ngcc/performance-policy.json").read_text())
        self.assertEqual(set(batch.performance_exclusions(queue)), {"sign-32"})
        row = next(r for r in queue["candidates"] if r["id"] == "sign-32")
        self.assertFalse(row["performance_collection"])
        inventory = json.loads((Path(__file__).resolve().parents[1] /
                                "metadata/ngcc/candidates.json").read_text())
        self.assertTrue(next(r for r in inventory["candidates"] if r["id"] == "sign-32")["included"])

    def test_resume_policy_update_retains_samples_and_rejects_changed_binary(self):
        prior = {key: "unchanged" for key in (
            "runner_sha256", "binary_sha256", "package_manifest_sha256", "build_report_sha256",
            "source_receipt_sha256", "compile_flags", "source_commit")}
        prior.update(tool_sha256="old", status="interrupted",
                     records=[{"key": "previous", "status": "pass"}], summary=[{"median_us": 1}])
        current = {**prior, "tool_sha256": "new"}
        with self.assertRaisesRegex(ValueError, "collector-update-reason"):
            batch.resume_document(copy.deepcopy(prior), current, None)
        result = batch.resume_document(copy.deepcopy(prior), current, "exclude UVW")
        self.assertEqual(result["records"][0]["collector_sha256"], "old")
        self.assertEqual(result["summary"], prior["summary"])
        self.assertEqual(result["collector_updates"][0]["existing_records"], 1)
        with self.assertRaisesRegex(ValueError, "changed measured inputs"):
            batch.resume_document(copy.deepcopy(prior), {**current, "runner_sha256": "different"}, "exclude UVW")
        scoped = {**prior, "collection_scope": {"profiles": ["scalar"]},
                  "runtime_libraries_sha256": {"provider": "hash"}}
        for key, value in (("collection_scope", {"profiles": ["neon"]}),
                           ("runtime_libraries_sha256", {})):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "changed measured inputs"):
                batch.resume_document(copy.deepcopy(scoped), {**scoped, key: value}, None)

    def test_darwin_thread_header_is_not_a_thread(self):
        text = "USER PID TT %CPU STAT PRI STIME UTIME COMMAND\nbytedance 123 ?? 0 S 31T 0 0 /bin/sleep 123\n"
        self.assertEqual(batch.count_thread_rows(text, 123), 1)
        self.assertEqual(batch.count_thread_rows(text + "bytedance 123 ?? 0 R 31T 0 0 /bin/sleep 123\n", 123), 2)
        self.assertEqual(batch.count_thread_rows("USER PID TT\n", 123), 0)
        self.assertEqual(batch.count_thread_rows("123\n123\n", 123), 2)

    def test_pause_records_recovery_before_signalling_and_stops_scheduler_first(self):
        with tempfile.TemporaryDirectory() as directory:
            receipt = Path(directory) / "receipt.json"
            parent = batch.os.getpid()
            rows = {
                parent: {"pid": parent, "ppid": 0, "stat": "R", "started": "self", "args": "python benchmark_all.py"},
                10: {"pid": 10, "ppid": 0, "stat": "S", "started": "one",
                     "args": "python tools/quiet_command.py --cache pqforge"},
                11: {"pid": 11, "ppid": 10, "stat": "T", "started": "two",
                     "args": "python tools/test_ngcc.py --cache pqforge"},
                12: {"pid": 12, "ppid": 11, "stat": "R", "started": "three", "args": "/cache/pqforge/worker"},
            }
            calls = []
            def killed(pid, sig):
                recorded = json.loads(receipt.read_text())["paused"]
                self.assertIn(pid, [r["pid"] for r in recorded])
                calls.append(pid)
            with patch.object(batch, "processes", return_value=rows), patch.object(
                    batch.subprocess, "Popen"), patch.object(batch.os, "kill", side_effect=killed):
                batch.pause_repairs(receipt)
            self.assertEqual(calls, [10, 11, 12])
            data = json.loads(receipt.read_text())
            self.assertTrue(data["paused"][1]["was_stopped"])
            self.assertFalse(any("args" in r for r in data["paused"]))

    def test_recovery_preserves_preexisting_stops_and_checks_pid_identity(self):
        with tempfile.TemporaryDirectory() as directory:
            receipt = Path(directory) / "receipt.json"
            rows = [{"pid": 10, "started": "old", "was_stopped": False},
                    {"pid": 11, "started": "same", "was_stopped": True},
                    {"pid": 12, "started": "same", "was_stopped": False}]
            batch.write(receipt, {"paused": rows})
            current = {10: {"started": "reused"}, 11: {"started": "same"}, 12: {"started": "same"}}
            with patch.object(batch, "processes", return_value=current), patch.object(batch.os, "kill") as kill:
                batch.resume(receipt)
                batch.resume(receipt)
            kill.assert_called_once_with(12, signal.SIGCONT)
            self.assertEqual(json.loads(receipt.read_text())["resumed_pids"], [12])

    def test_rejects_partial_or_inconsistent_operation_samples(self):
        for measurements in ([], [{"keygen": 1}, {"sign": 2}], [{"keygen": -1}]):
            with self.subTest(measurements=measurements):
                with self.assertRaises(ValueError):
                    batch.summarize({"measurements": measurements, "samples": len(measurements)}, {})

    def test_small_sample_statistics_and_hash_throughput(self):
        result = batch.summarize({"measurements": [{"hash": 1000}, {"hash": 3000}, {"hash": 2000}],
                                  "samples": 3, "type": 4, "message_bytes": 56}, {"id": "hash-test"})[0]
        self.assertEqual(result["median_us"], 2)
        self.assertEqual(result["p95_us"], 3)
        self.assertEqual(result["samples"], 3)
        self.assertEqual(result["throughput_bytes_per_second"], 28000000)


if __name__ == "__main__":
    unittest.main()
