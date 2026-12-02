#!/usr/bin/env python3
"""Check result provenance against a complete synthetic three-mode trial."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile

from validate_repair_trial import verify_results


def main():
    with tempfile.TemporaryDirectory(prefix="pqforge-trial-provenance-") as folder:
        trial = Path(folder)
        module = trial / "source/fixture/lib/libFixture.so"
        module.parent.mkdir(parents=True)
        module.write_bytes(b"public fixture bytes")
        requested = [{"id": "fixture", "libraries": [str(module)], "build_exit": 0}]
        provenance = {"source_commit": "fixture-pin", "architecture": "arm64"}
        (trial / "build.json").write_text(json.dumps({
            **provenance, "candidates": requested,
        }))
        documents = {}
        for mode in ("native", "controls", "kat"):
            directory = trial / f"validated-{mode}"
            directory.mkdir()
            documents[mode] = {
                **provenance, "mode": mode,
                "results": [{
                    "id": "fixture", "module": str(module), "exit": 0,
                    "module_sha256": hashlib.sha256(module.read_bytes()).hexdigest(),
                    "evidence_intact": True,
                    "results": ["RESULT fixture Fixture PASS"],
                }],
            }

        def save(mode, document):
            (trial / f"validated-{mode}/{mode}.json").write_text(json.dumps(document))

        for mode, document in documents.items():
            save(mode, document)
        assert verify_results(trial, requested)["expected_parameters"] == 1
        print("complete fixture provenance PASS")
        for mode, document in documents.items():
            for field, value in (("mode", "wrong"), ("source_commit", "other-pin"),
                                 ("architecture", "x86_64")):
                changed = copy.deepcopy(document)
                changed[field] = value
                save(mode, changed)
                try:
                    verify_results(trial, requested)
                except RuntimeError as error:
                    assert "provenance" in str(error)
                else:
                    raise AssertionError(f"{mode} accepted changed {field}")
                save(mode, document)
            print(f"{mode} rejects wrong mode, source pin and architecture PASS")


if __name__ == "__main__":
    main()
