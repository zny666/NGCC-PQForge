"""Read-only verification of independently confirmed Scloud pair packing."""
import gzip
import hashlib
import json
from pathlib import Path
from verify_scloud_fused_evidence import sha, load, recompute

WORKFLOW = "kem-scloud-pair-transpose"

def validate(directory, workflow=WORKFLOW, model_validator=None):
    d = Path(directory)
    manifest = load(d / "manifest.json")
    assert set(manifest) == {
        str(p.relative_to(d)) for p in d.rglob("*")
        if p.is_file() and p.name != "manifest.json"}
    for rel, value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(d / rel) == value, rel
    pub, a = load(d / "publication.json"), load(d / "acceptance.json")
    assert (pub["workflow"], pub["state"], pub["decision"]) == (workflow, "RELEASED", "PROMOTE")
    st, hashes, fp, decision = recompute(d / "raw", pub["candidate_id"], pub["parameter"])
    assert decision == "PROMOTE" and pub["statistics"] == st
    assert a["status"] == "PASS" and a["actual_main_verified"]
    assert (a["statistics"], a["raw_sha256"], a["fingerprints"]) == (st, hashes, fp)
    first, first_hashes, first_fp, first_decision = recompute(
        d / "initial/raw", pub["candidate_id"], pub["parameter"])
    assert first_decision == "PROMOTE" and first_fp == fp
    assert load(d / "initial/review.json")["raw_sha256"] == first_hashes
    assert load(d / "parent-review.json")["raw_sha256"] == hashes
    for side in ("reference", "current"):
        api = load(d / "full-api" / (side + ".json"))
        assert api["status"] == "PASS" and api["paired_exact_checks"] == 90
        assert api["cross_decapsulations"] == 12 and api["guard_bytes_per_boundary"] == 32
        assert [lib["sha256"] for lib in api["libraries"]] == [a["modules"][side], a["modules"]["candidate"]]
        assert load(d / "full-api" / (side + ".exit.json"))["exit"] == 0
    assert set(a["closures"]) == {"reference", "current", "candidate", "parent", "main"}
    for side, closure in a["closures"].items():
        for path, value in closure.items():
            assert sha(d / "compiled-closure" / side / path.lstrip("/")) == value
    candidate = load(d / "candidate/build.json")
    for side in ("current", "candidate", "parent", "main"):
        build = load(d / side / "build.json")
        assert build["build_exit"] == 0 and build["modules"][0]["sha256"] == a["modules"][side]
        for rel, value in build["inputs_sha256"].items():
            assert sha(d / side / "source" / rel) == value
        if side in ("parent", "main"):
            assert build["inputs_sha256"] == candidate["inputs_sha256"]
        assert a["normalized_flags"][side] == a["normalized_flags"]["candidate"]
        replay = load(d / side / "replay.json")
        assert replay["status"] == "PASS" and replay["module_sha256"] == a["modules"][side]
        assert replay["reference_sha256"] == a["modules"]["reference"]
        assert replay["fingerprints"] == fp and replay["rng165"] and len(replay["records"]) == 30
        bridge = load(d / side / "hash-bridge.json")
        assert bridge["status"] == "PASS" and bridge["module_sha256"] == a["modules"][side]
        assert bridge["checks"] == 11267 and bridge["independent_hashlib"]
        assert bridge["exact_page_bounds"] and bridge["overlap_copy_order"] and bridge["abi"]
    if model_validator is None:
        model = load(d / "pair-model.json")
        assert model["status"] == "PASS" and model["cases"] == 2640 and model["sanitizers"]
        assert model["candidate_matrix_sha256"] == sha(d / "candidate/source/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c")
    else:
        model_validator(d)
    for side in ("reference", "current", "candidate", "parent", "main"):
        kat = load(d / "generated-kat" / side / "receipt.json")
        assert kat["status"] == "pass" and kat["exit_code"] == 0
        assert kat["module_sha256"] == a["modules"][side]
        assert kat["generated_sha256"] == a["full_kat_sha256"]
    for name, value in a["full_kat_sha256"].items():
        content = gzip.decompress((d / "generated-kat/shared" / (name + ".gz")).read_bytes())
        submitted = gzip.decompress((d / "submitted-kat" / (name + ".gz")).read_bytes())
        assert content == submitted and hashlib.sha256(content).hexdigest() == value
    # Final predecessor rows are bound to the actual submitted table snapshot.
    rows = load(d / "previous/table-rows.json")
    import csv
    original = list(csv.DictReader((d / "previous/comparison.csv").open()))
    assert rows == [r for r in original if r["candidate_id"] == pub["candidate_id"] and r["parameter"] == pub["parameter"]]
    assert len(rows) == 4
    return dict(parameter=pub["parameter"], raw_records=9, prior_raw_records=9)

if __name__ == "__main__":
    import sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
