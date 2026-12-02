import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from performance import baseline_jobs, optimized_jobs, validate_samples
from benchmark_all import sha


class PerformanceEntryTests(unittest.TestCase):
    def test_simd_pairs_are_host_specific_and_scalar_only_algorithms_are_omitted(self):
        listing = ("scloudplus-ngcc2026-128-aes backend=scalar available=yes\n"
                   "scloudplus-ngcc2026-128-aes backend=neon available=yes\n"
                   "scloudplus-ngcc2026-128-aes backend=avx2 available=no\n"
                   "mamba-frost-ngcc2026-128-aes-apipkc backend=scalar available=yes\n")
        jobs = optimized_jobs(listing, "arm64", "kem-35", "128-aes", "evp")
        self.assertEqual([r["backend"] for r in jobs], ["scalar", "neon"])
        self.assertEqual({r["api"] for r in jobs}, {"evp"})
        with self.assertRaisesRegex(ValueError, "host architecture"):
            optimized_jobs(listing, "x86_64")
        with self.assertRaisesRegex(ValueError, "no matching SIMD"):
            optimized_jobs(listing, "arm64", "kem-20")
        with self.assertRaisesRegex(ValueError, "scalar control"):
            optimized_jobs("scloudplus-ngcc2026-128-aes backend=neon available=yes", "arm64")

    def test_package_hashes_and_collection_policy_are_checked_before_execution(self):
        inventory = {"harness_commit": "pin", "candidates": [{"id": "kem-01", "included": True}]}
        queue = {"candidates": [{"id": "kem-01", "performance_excluded_modules":
                                 [{"path": "kem-01/lib/libA.so", "reason": "excluded parameter"}]}]}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            module = root / "kem-01/lib/libA.so"
            module.parent.mkdir(parents=True)
            module.write_bytes(b"module")
            manifest = {"source_commit": "pin", "architecture": "arm64",
                        "modules": [{"id": "kem-01", "path": "kem-01/lib/libA.so", "sha256": sha(module)}]}
            (root / "modules.json").write_text(json.dumps(manifest))
            with patch("performance.platform.machine", return_value="arm64"):
                jobs, _ = baseline_jobs(root, inventory, queue, "kem-01", "A")
                self.assertEqual(jobs[0]["excluded_reason"], "excluded parameter")
                self.assertEqual(jobs[0]["api"], "reference")
                module.write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "module hash"):
                    baseline_jobs(root, inventory, queue)
            with patch("performance.platform.machine", return_value="x86_64"):
                with self.assertRaisesRegex(ValueError, "architecture"):
                    baseline_jobs(root, inventory, queue)

    def test_missing_candidates_cannot_silently_produce_a_full_baseline(self):
        inventory = {"candidates": [{"id": "kem-01", "included": True}]}
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "missing candidates"):
                baseline_jobs(Path(directory), inventory, {"candidates": []})

    def test_sample_identity_prevents_optimized_results_from_becoming_reference(self):
        job = {"kind": "ngcc", "id": "kem-01", "backend": "Reference_Implementation"}
        data = {"schema": 1, "unit": "ns", "validation": "pass", "id": "kem-01",
                "scope": "pqforge-reference-api", "actual_backend": "neon", "samples": 1,
                "measurements": [{"keygen": 100}], "message_bytes": 56}
        with self.assertRaisesRegex(ValueError, "actual backend"):
            validate_samples(data, job, "1", 56)


if __name__ == "__main__":
    unittest.main()
