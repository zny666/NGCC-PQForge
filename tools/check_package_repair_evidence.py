#!/usr/bin/env python3
"""Check that packaging preserves repair evidence and rejects changed bytes."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from package_ngcc import repair_validations


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    with tempfile.TemporaryDirectory(prefix="pqforge-package-evidence-") as folder:
        root = Path(folder)
        trial = root / "trial"
        trial.mkdir()
        module = trial / "libFixture.so"
        module.write_bytes(b"public synthetic module")
        build = {"source_commit": "fixture-pin", "architecture": "arm64",
                 "candidates": [{"id": "fixture", "libraries": [str(module)]}]}
        (trial / "build.json").write_text(json.dumps(build))
        receipt = {
            "status": "PASS", "expected_parameters": 1,
            "module_evidence_verified": True,
            "mode_counts": dict.fromkeys(("native", "controls", "kat"), 1),
            "modules": [{"id": "fixture", "file": module.name,
                         "sha256": sha(module.read_bytes())}],
        }
        receipt_path = trial / "validation-complete.json"
        receipt_path.write_text(json.dumps(receipt))
        report = {**build, "repair_evidence": [{
            "trial": str(trial), "build_sha256": sha((trial / "build.json").read_bytes()),
            "receipt_sha256": sha(receipt_path.read_bytes()), "validation": receipt,
        }]}
        expected = repair_validations(report)
        assert expected[("fixture", module.name)]["module_sha256"] == sha(module.read_bytes())
        report_path = root / "overlay.json"
        report_path.write_text(json.dumps(report))
        inventory = root / "inventory.json"
        inventory.write_text(json.dumps({
            "harness_commit": "fixture-pin", "as_of": "fixture",
            "candidates": [{"id": "fixture", "included": True}],
        }))
        script = Path(__file__).with_name("package_ngcc.py")

        def package(output, *arguments):
            subprocess.run([sys.executable, str(script), "--build-reports",
                            str(report_path), "--inventory", str(inventory),
                            "--output", str(output), *arguments], check=True)
            return json.loads((output / "modules.json").read_text())

        first = root / "package"
        assert package(first)["modules"][0]["repair_validation"] == expected[("fixture", module.name)]
        # A subsequent ordinary replacement must remove the old repair claim.
        report_path.write_text(json.dumps(build))
        replaced = package(root / "replaced", "--base-package", str(first))
        assert "repair_validation" not in replaced["modules"][0]
        print("packaged repair evidence retained; replacement clears stale claim PASS")
        # Replacing one validated parameter must preserve its sibling's bytes.
        sibling = root / "libSibling.so"
        sibling.write_bytes(b"public sibling module")
        base_build = {**build, "candidates": [{"id": "fixture",
                       "libraries": [str(module), str(sibling)]}]}
        report_path.write_text(json.dumps(base_build))
        subset = root / "subset.json"
        subset.write_text(json.dumps(report))
        partial = package(root / "partial", "--parameter-reports", str(subset))
        indexed = {Path(row["path"]).name: row for row in partial["modules"]}
        assert len(indexed) == 2
        assert indexed[module.name]["repair_validation"] == expected[("fixture", module.name)]
        assert indexed[sibling.name]["sha256"] == sha(sibling.read_bytes())
        assert "repair_validation" not in indexed[sibling.name]
        print("validated parameter subset preserves untouched sibling PASS")

        def reject(changed, label):
            try:
                repair_validations(changed)
            except ValueError:
                print(label + " rejected PASS")
            else:
                raise AssertionError(label + " accepted")

        changed = copy.deepcopy(report)
        changed["repair_evidence"][0]["validation"]["mode_counts"]["kat"] = 0
        changed_receipt = json.dumps(changed["repair_evidence"][0]["validation"]).encode()
        receipt_path.write_bytes(changed_receipt)
        changed["repair_evidence"][0]["receipt_sha256"] = sha(changed_receipt)
        reject(changed, "incomplete mode coverage")
        receipt_path.write_text(json.dumps(receipt))
        changed = copy.deepcopy(report)
        changed["candidates"][0]["id"] = "other-fixture"
        changed["repair_evidence"][0]["validation"]["modules"][0]["id"] = "other-fixture"
        changed_receipt = json.dumps(changed["repair_evidence"][0]["validation"]).encode()
        receipt_path.write_bytes(changed_receipt)
        changed["repair_evidence"][0]["receipt_sha256"] = sha(changed_receipt)
        reject(changed, "receipt candidate differs from trial build")
        receipt_path.write_text(json.dumps(receipt))
        copied = root / module.name
        copied.write_bytes(module.read_bytes())
        changed = copy.deepcopy(report)
        changed["candidates"][0]["libraries"] = [str(copied)]
        reject(changed, "overlay module path differs from trial build")
        module.write_bytes(b"changed public bytes")
        reject(report, "changed module")
        module.write_bytes(b"public synthetic module")
        receipt_path.write_text("{}")
        reject(report, "changed receipt")
        receipt_path.write_text(json.dumps(receipt))
        (trial / "build.json").write_text("{}")
        reject(report, "changed trial build")


if __name__ == "__main__":
    main()
