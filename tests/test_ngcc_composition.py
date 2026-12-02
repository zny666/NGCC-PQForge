"""Check that final reports select packaged bytes and shared author labels."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CompositionTest(unittest.TestCase):
    def test_exact_origins_and_shared_label(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            package = root / "public package"
            modules, libraries = [], []
            for level in (128, 256, 512):
                relative = f"kem-40/lib/libYuanYang-{level}.so"
                source = root / "source" / relative
                source.parent.mkdir(parents=True, exist_ok=True)
                source.write_bytes(str(level).encode())
                target = package / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
                libraries.append(str(source))
                modules.append({"id": "kem-40", "path": relative, "sha256": sha(source)})
            manifest = package / "modules.json"
            manifest.write_text(json.dumps({
                "source_commit": "pin", "architecture": "arm64", "modules": modules}))
            log = root / "list.log"
            log.write_text("\n".join(
                f"INFO kem-40 YuanYang-KEM type=1 module={package / row['path']}"
                for row in modules) + "\n")
            receipt = root / "receipt.json"
            receipt.write_text(json.dumps({
                "package": str(package), "manifest_sha256": sha(manifest),
                "framework_list_log_sha256": sha(log)}))
            build = root / "build.json"
            build.write_text(json.dumps({
                "source_commit": "pin", "architecture": "arm64",
                "cflags": "-O2", "cxxflags": "-O2", "candidates": [
                    {"id": "kem-40", "build_exit": 0, "libraries": libraries}]}))
            output = root / "composed.json"
            tool = Path(__file__).resolve().parents[1] / "tools/compose_ngcc_verification_build.py"
            command = [sys.executable, str(tool), "--build-reports", str(build),
                       "--package", str(package), "--integration-receipt", str(receipt),
                       "--info-log", str(log), "--output", str(output)]
            subprocess.run(command, check=True, capture_output=True)
            result = json.loads(output.read_text())["candidates"][0]
            self.assertEqual(result["libraries"], [str(Path(path).resolve()) for path in libraries])
            self.assertEqual(set(result["api_instances"].values()), {"YuanYang-KEM"})

            # A source with stale bytes cannot inherit the package validation.
            Path(libraries[0]).write_bytes(b"changed")
            failed = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("mismatched exact module origin", failed.stderr)

    def test_composed_label_attribution(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            module = root / "libYuanYang-128.so"
            module.write_bytes(b"public")
            (root / "inventory.json").write_text(json.dumps({
                "harness_commit": "pin", "as_of": "2026-12-02", "candidates": [
                    {"id": "kem-40", "name": "example", "type": "kem", "included": True}]}))
            (root / "build.json").write_text(json.dumps({
                "source_commit": "pin", "architecture": "arm64",
                "api_identity_evidence": {"framework_list_log_sha256": "bound-by-composer"},
                "candidates": [{"id": "kem-40", "build_exit": 0, "libraries": [str(module)],
                                "api_instances": {module.name: "YuanYang-KEM"}}]}))
            native = root / "native"
            native.mkdir()
            (native / "native.json").write_text(json.dumps({
                "source_commit": "pin", "architecture": "arm64", "mode": "native",
                "results": [{"id": "kem-40", "module": str(module), "module_sha256": sha(module),
                             "exit": 0, "results": ["RESULT kem-40 YuanYang-KEM PASS"],
                             "log": "/public.log"}]}))
            script = Path(__file__).resolve().parents[1] / "tools/report_ngcc.py"
            subprocess.run([sys.executable, str(script), "--inventory", str(root / "inventory.json"),
                            "--build-reports", str(root / "build.json"), "--native-dirs", str(native),
                            "--output", str(root / "verification")], check=True, capture_output=True)
            report = json.loads((root / "verification.json").read_text())
            self.assertEqual(report["summary"]["native_parameter_statuses"], {"PASS": 1})


if __name__ == "__main__":
    unittest.main()
