#!/usr/bin/env python3
"""Check that repair overlays reject incomplete or conflicting evidence."""
import copy
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

from collect_ngcc_repairs import collect


def main():
    with tempfile.TemporaryDirectory(prefix="pqforge-repair-overlay-") as directory:
        root = Path(directory)
        manifest = {
            "source_commit": "pinned-fixture", "architecture": "arm64",
            "cflags": "-O2", "cxxflags": "-O2",
            "candidates": [{"id": "fixture", "libraries": ["libfixture.so"],
                            "build_exit": 0}],
        }
        trial = root / "trial"
        trial.mkdir()
        build = copy.deepcopy(manifest)
        verified = {"status": "PASS", "expected_parameters": 1}

        def save():
            (trial / "build.json").write_text(json.dumps(build))
            (trial / "validation-complete.json").write_text(json.dumps(verified))

        def reject(trials, label):
            try:
                collect(manifest, trials, root / "runner")
            except (ValueError, RuntimeError):
                print(label + " rejected PASS")
            else:
                raise AssertionError(label + " accepted")

        save()
        with patch("collect_ngcc_repairs.verify_results", return_value=verified) as check:
            report = collect(manifest, [trial], root / "runner")
            assert report["candidates"] == build["candidates"]
            assert len(report["repair_evidence"]) == 1
            check.assert_called_once_with(trial, manifest["candidates"], root / "runner")
            print("complete trial delegates current evidence verification PASS")
            reject([], "empty collection")
            reject([trial, trial], "duplicate replacement")
            build["architecture"] = "x86_64"
            save()
            reject([trial], "architecture mismatch")
            build["architecture"] = "arm64"
            build["candidates"][0]["id"] = "unknown"
            save()
            reject([trial], "unknown candidate")
            build["candidates"][0]["id"] = "fixture"
            save()
            (trial / "validation-complete.json").write_text('{"status":"FAIL"}')
            reject([trial], "changed completion receipt")
            save()
        with patch("collect_ngcc_repairs.verify_results",
                   side_effect=RuntimeError("incomplete parameter evidence")):
            reject([trial], "incomplete parameter verification")


if __name__ == "__main__":
    main()
