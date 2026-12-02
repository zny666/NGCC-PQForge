"""Check that evidence preserves both architectures and failed processes."""
import json
import hashlib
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
            native_dirs = []
            for arch in ("arm64", "x86_64"):
                module = root / arch / "libexample.so"
                module.parent.mkdir()
                module.write_bytes(arch.encode())
                report = {"source_commit": "pin", "architecture": arch, "candidates": [
                    {"id": "kem-01", "libraries": [str(module)], "build_exit": 0}]}
                (root / f"{arch}.json").write_text(json.dumps(report))
                native = root / f"native-{arch}"
                native.mkdir()
                native_dirs.append(str(native))
                (native / "native.json").write_text(json.dumps({
                    "source_commit": "pin", "architecture": arch, "mode": "native", "results": [{
                        "id": "kem-01", "module": str(module),
                        "module_sha256": hashlib.sha256(module.read_bytes()).hexdigest(),
                        "exit": 0 if arch == "arm64" else -11,
                        "results": ["RESULT kem-01 example PASS"] if arch == "arm64" else [],
                        "log": "/example.log"}]}))
            script = Path(__file__).resolve().parents[1] / "tools/report_ngcc.py"
            subprocess.run([sys.executable, str(script), "--inventory", str(root / "inventory.json"),
                            "--build-reports", str(root / "arm64.json"), str(root / "x86_64.json"),
                            "--native-dirs", *native_dirs, "--output", str(root / "verification")],
                           check=True, capture_output=True)
            document = json.loads((root / "verification.json").read_text())
            self.assertEqual(document["summary"]["native_parameter_statuses"], {"PROCESSFAIL": 1, "PASS": 1})
            candidate = document["candidates"][0]
            self.assertEqual(candidate["compiled_modules"], 2)
            self.assertEqual(set(candidate["builds_by_architecture"]), {"arm64", "x86_64"})
            self.assertTrue(candidate["native_candidate_pass"])
            self.assertFalse(candidate["native_all_parameters_pass"])

            # Replacing the binary invalidates its earlier successful result.
            (root / "arm64/libexample.so").write_bytes(b"replacement")
            subprocess.run([sys.executable, str(script), "--inventory", str(root / "inventory.json"),
                            "--build-reports", str(root / "arm64.json"), str(root / "x86_64.json"),
                            "--native-dirs", *native_dirs, "--output", str(root / "verification")],
                           check=True, capture_output=True)
            document = json.loads((root / "verification.json").read_text())
            self.assertEqual(document["summary"]["native_parameter_statuses"],
                             {"STALE": 1, "PROCESSFAIL": 1})
            self.assertFalse(document["candidates"][0]["native_candidate_pass"])

    def test_unfinished_batch_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "inventory.json").write_text(json.dumps({
                "harness_commit": "pin", "as_of": "2026-12-02", "candidates": []}))
            (root / "build.json").write_text(json.dumps({
                "source_commit": "pin", "architecture": "arm64", "candidates": []}))
            native = root / "native"
            native.mkdir()
            (native / "partial.log").write_text("RESULT kem-01 example PASS\n")
            script = Path(__file__).resolve().parents[1] / "tools/report_ngcc.py"
            result = subprocess.run([sys.executable, str(script), "--inventory", str(root / "inventory.json"),
                                     "--build-reports", str(root / "build.json"), "--native-dirs", str(native),
                                     "--output", str(root / "verification")], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("completed native summary required", result.stderr)


if __name__ == "__main__":
    unittest.main()
