"""Validate sealed 1536 release including the actual fixed-round basis receipts."""
import json
from pathlib import Path
import hashlib
from next_coverage_report import validate as base_validate


def validate(dest):
    dest = Path(dest)
    result = base_validate(dest)
    pub = json.loads((dest/"publication.json").read_text())
    if "-1536-" in pub["parameter"]:
        for side in ("candidate", "parent", "main"):
            basis = json.loads((dest/side/"fixed-basis.json").read_text())
            receipt = json.loads((dest/side/"build.json").read_text())
            assert basis["status"] == "PASS" and basis["checks"] == 3076 and basis["basis_bits"] == 1536
            assert basis["library_sha256"] == receipt["modules"][0]["sha256"]
            assert basis["helper_sha256"] == hashlib.sha256((dest/"tools/next_zc1536_fixed_basis.py").read_bytes()).hexdigest()
        result["fixed_basis_checks"] = 9228
    return result
