"""Verify confirmed digest releases and their actual accepted predecessor."""
import csv
from pathlib import Path
from verify_compass_matrix4_evidence import load, sha
import verify_compass_matrix4_evidence as kem
import verify_compass_sig_stream_evidence_release as sig

WORKFLOWS = {"kem-11": "kem-compass-digest", "sign-06": "signature-compass-digest"}

def previous(directory, pub):
    d = Path(directory)
    validator = kem if pub["candidate_id"] == "kem-11" else sig
    old = d / "previous/release"
    assert sha(old / "manifest.json") == load(d / "acceptance.json")["previous_manifest_sha256"]
    validator.validate(old)
    predecessor = load(old / "publication.json")
    assert (predecessor["candidate_id"], predecessor["parameter"]) == (pub["candidate_id"], pub["parameter"])
    # Bind the newly measured current implementation to the accepted main source.
    prior_build = load(old / "main/build.json")
    current_build = load(d / "current/build.json")
    prefix = "vendor/ngcc-opt-aarch64/" + pub["candidate_id"] + "/"
    compiled_sources = {rel: value for rel, value in prior_build["inputs_sha256"].items()
                        if rel.startswith(prefix) and "/tests/" not in rel}
    assert compiled_sources and prefix + "matrix_stream.h" in compiled_sources
    for rel, value in compiled_sources.items():
        assert current_build["inputs_sha256"][rel] == value
    rows = load(d / "previous/table-rows.json")
    snapshot = list(csv.DictReader((d / "previous/comparison.csv").open()))
    assert rows == [r for r in snapshot if r["candidate_id"] == pub["candidate_id"] and r["parameter"] == pub["parameter"]]
    assert len(rows) == 4
    for row in rows:
        stats = predecessor["statistics"]["wall"]["candidate"][row["operation"]]
        for key in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            assert abs(float(row[key]) - stats[key]) < 1.1e-6
        assert int(row["samples"]) == stats["samples"]
    recompute = validator.recompute
    st, hashes, fp, decision = recompute(d / "initial/raw", pub["candidate_id"], pub["parameter"])
    review = load(d / "initial/review.json")
    assert decision == "PROMOTE" and hashes == review["raw_sha256"]
    assert st == review["statistics"] and fp == review["fingerprints"]
    confirmation = load(d / "confirmation.json")
    assert confirmation["status"] == "PASS" and confirmation["decision"] == "PROMOTE"
    current, raw_hashes, fingerprints, final_decision = recompute(d / "raw", pub["candidate_id"], pub["parameter"])
    assert final_decision == "PROMOTE" and current == confirmation["statistics"] == pub["statistics"]
    assert hashes != raw_hashes and fingerprints == fp == confirmation["fingerprints"]
    assert raw_hashes == confirmation["raw_sha256"]
    a = load(d / "acceptance.json")
    assert confirmation["modules"] == {
        side: a["modules"]["parent" if side == "candidate" else side]
        for side in ("reference", "current", "candidate")}
    return dict(parameter=pub["parameter"], raw_records=9, initial_raw_records=9, prior_raw_records=9)

def validate(directory):
    d = Path(directory)
    pub = load(d / "publication.json")
    workflow = WORKFLOWS[pub["candidate_id"]]
    validator = kem if pub["candidate_id"] == "kem-11" else sig
    return validator.validate(d, workflow=workflow, previous_validator=previous)

if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
