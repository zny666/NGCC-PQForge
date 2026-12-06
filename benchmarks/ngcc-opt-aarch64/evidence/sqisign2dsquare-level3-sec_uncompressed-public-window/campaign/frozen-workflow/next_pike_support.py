"""Freeze and check PIKE replay helpers before full candidate acceptance."""
import json
from pathlib import Path
import shutil
from next_pair import H, C, save, sha


def sources():
    return [
        H / "next_pike_support.py",
        H / "next_pike_verify.py",
        H / "next_pike_components.py",
        H / "next_guarded_region.py",
        H.parent / "breadth-r03/parent_kem_api.py",
        H.parent / "breadth-r06/parent_signature_api.py",
        C / "abi8.S",
    ]


def freeze(lane):
    hashes = {}
    for path in sources():
        preserved = lane / ("verification-support-" + path.name)
        assert not preserved.exists()
        shutil.copy2(path, preserved)
        hashes[str(path)] = sha(path)
        assert sha(preserved) == hashes[str(path)]
    save(lane / "verification-support.json", dict(status="PASS", sha256=hashes))


def check(lane):
    record = json.loads((lane / "verification-support.json").read_text())
    assert record["status"] == "PASS"
    assert set(record["sha256"]) == {str(path) for path in sources()}
    for path, digest in record["sha256"].items():
        assert sha(path) == sha(lane / ("verification-support-" + Path(path).name)) == digest
