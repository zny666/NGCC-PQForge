"""Reject incomplete or stale final evidence and allow only declared guards."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_ngcc_completion import check, sha
from complete_ngcc_stage4 import wait_for_receipt


class CompletionTest(unittest.TestCase):
    @unittest.skipUnless(hasattr(__import__("select"), "kqueue"), "requires macOS kqueue")
    def test_completion_file_event(self):
        with tempfile.TemporaryDirectory() as folder:
            trial = Path(folder)
            timer = threading.Timer(
                0.1, lambda: (trial / "validation-complete.json").write_text('{"status":"PASS"}'))
            timer.start()
            try:
                wait_for_receipt(trial)
                self.assertEqual(json.loads((trial / "validation-complete.json").read_text())["status"],
                                 "PASS")
            finally:
                timer.join()

    def test_supported_coverage_and_original_guards(self):
        with tempfile.TemporaryDirectory() as folder:
            package = Path(folder)
            identities = ["sign-19", *[f"fixture-{i}" for i in range(118)]]
            modules = []
            for i in range(585):
                identity = identities[i % len(identities)]
                modules.append({"id": identity, "path": f"{identity}/lib/libFixture{i}.so"})
            for level in ("384f", "384s", "512f", "512s"):
                modules.append({"id": "sign-19", "path": f"sign-19/lib/libPhoenix-SM3-{level}.so",
                                "status": "unsupported", "api_guard_status": "PASS"})
            digest = hashlib.sha256(b"public fixture").hexdigest()
            candidates = {identity: {"id": identity, "native_parameter_results": [],
                                     "control_parameter_results": [],
                                     "current_kat_parameter_results": []}
                          for identity in identities}
            for module in modules:
                path = package / module["path"]
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"public fixture")
                module["sha256"] = digest
                for field in ("native_parameter_results", "control_parameter_results",
                              "current_kat_parameter_results"):
                    status = "PASS"
                    if module.get("status") == "unsupported":
                        status = "CRYPTOFAIL" if field == "current_kat_parameter_results" else "FAIL"
                    candidates[module["id"]][field].append({
                        "instance": path.stem, "architecture": "arm64", "status": status,
                        "module_sha256": digest, "module_hash_verified": True})
            (package / "modules.json").write_text(json.dumps({
                "architecture": "arm64", "official_module_count": 585,
                "experimental_module_count": 4, "modules": modules}))
            integration = {"manifest_sha256": sha(package / "modules.json"),
                           "hash_checks": 589, "framework_load_checks": 589,
                           "complete_three_mode_repair_count": 123}
            verification = {"candidates": list(candidates.values())}
            self.assertEqual(check(package, verification, integration)["supported_modules"], 585)
            changed = copy.deepcopy(verification)
            changed["candidates"][0]["current_kat_parameter_results"][0]["status"] = "UNTESTED"
            with self.assertRaisesRegex(ValueError, "has not passed"):
                check(package, changed, integration)
            changed = copy.deepcopy(verification)
            changed["candidates"][0]["native_parameter_results"][0]["module_sha256"] = "old"
            with self.assertRaisesRegex(ValueError, "stale"):
                check(package, changed, integration)
            changed = copy.deepcopy(verification)
            changed["candidates"][0]["control_parameter_results"].pop()
            with self.assertRaisesRegex(ValueError, "incomplete"):
                check(package, changed, integration)
            changed = copy.deepcopy(verification)
            changed["candidates"][0]["current_kat_parameter_results"][-1]["status"] = "PASS"
            with self.assertRaisesRegex(ValueError, "unexpected test status"):
                check(package, changed, integration)


if __name__ == "__main__":
    unittest.main()
