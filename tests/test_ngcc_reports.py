"""Check that evidence preserves both architectures and failed processes."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class EvidenceTest(unittest.TestCase):
    def test_platforms_and_process_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            inventory = {"harness_commit": "pin", "as_of": "2026-12-02",
                         "candidates": [{"id": "kem-01", "name": "example", "type": "kem", "included": True}]}
            (root / "inventory.json").write_text(json.dumps(inventory))
            for arch in ("arm64", "x86_64"):
                report = {"source_commit": "pin", "architecture": arch, "candidates": [
                    {"id": "kem-01", "libraries": [f"/{arch}/libexample.so"], "build_exit": 0}]}
                (root / f"{arch}.json").write_text(json.dumps(report))
            native = root / "native"
            native.mkdir()
            (native / "pass.log").write_text("RESULT kem-01 example PASS\n")
            (native / "crash.native.json").write_text(json.dumps({
                "id": "kem-01", "module": "/libcrashed.so", "exit": -11,
                "results": [], "log": "/crash.log"}))
            script = Path(__file__).resolve().parents[1] / "tools/report_ngcc.py"
            subprocess.run([sys.executable, str(script), "--inventory", str(root / "inventory.json"),
                            "--build-reports", str(root / "arm64.json"), str(root / "x86_64.json"),
                            "--native-dirs", str(native), "--output", str(root / "verification")],
                           check=True, capture_output=True)
            document = json.loads((root / "verification.json").read_text())
            self.assertEqual(document["summary"]["native_parameter_statuses"], {"PROCESSFAIL": 1, "PASS": 1})
            candidate = document["candidates"][0]
            self.assertEqual(candidate["compiled_modules"], 2)
            self.assertEqual(set(candidate["builds_by_architecture"]), {"arm64", "x86_64"})
            self.assertTrue(candidate["native_candidate_pass"])


if __name__ == "__main__":
    unittest.main()
