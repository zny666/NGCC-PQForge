"""Verify exact NTT releases, independent cohorts and accepted pointwise parent."""
import csv
from pathlib import Path
import verify_polarlac_pointwise_evidence as pointwise
from verify_scloud_fused_evidence import load, sha

WORKFLOW = "kem-polarlac-ntt"
recompute = pointwise.recompute

def previous(directory, pub):
    d = Path(directory)
    old = d / "previous/release"
    a = load(d / "acceptance.json")
    assert sha(old / "manifest.json") == a["previous_manifest_sha256"]
    pointwise.validate(old)
    prior = load(old / "publication.json")
    assert (prior["candidate_id"], prior["parameter"]) == ("kem-30", pub["parameter"])
    prefix = "vendor/ngcc-opt-aarch64/kem-30/"
    sources = {k:v for k,v in load(old / "main/build.json")["inputs_sha256"].items()
               if k.startswith(prefix) and "/tests/" not in k}
    assert sources and prefix + "glue/" + pub["parameter"] + "/ntt.c" in sources
    current = load(d / "current/build.json")["inputs_sha256"]
    assert all(current[k] == v for k,v in sources.items())
    rows = load(d / "previous/table-rows.json")
    snapshot = list(csv.DictReader((d / "previous/comparison.csv").open()))
    assert rows == [r for r in snapshot if r["candidate_id"] == "kem-30" and r["parameter"] == pub["parameter"]]
    assert len(rows) == 4
    for row in rows:
        stats = prior["statistics"]["wall"]["candidate"][row["operation"]]
        for k in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            assert abs(float(row[k]) - stats[k]) < 1.1e-6
        assert int(row["samples"]) == stats["samples"]
    first, first_hashes, fp, decision = pointwise.recompute(d / "initial/raw", "kem-30", pub["parameter"])
    review = load(d / "initial/review.json")
    assert decision == "PROMOTE" and first == review["statistics"]
    assert first_hashes == review["raw_sha256"] and fp == review["fingerprints"]
    final, hashes, fingerprints, decision = pointwise.recompute(d / "raw", "kem-30", pub["parameter"])
    confirmation = load(d / "confirmation.json")
    assert decision == confirmation["decision"] == "PROMOTE" and confirmation["status"] == "PASS"
    assert final == confirmation["statistics"] == pub["statistics"]
    assert hashes == confirmation["raw_sha256"] and first_hashes != hashes
    assert fp == fingerprints == confirmation["fingerprints"]
    assert confirmation["modules"] == {s:a["modules"]["parent" if s == "candidate" else s]
                                       for s in ("reference", "current", "candidate")}
    for side in ("current", "candidate", "parent", "main"):
        model = load(d / side / "transform.json")
        assert model["status"] == "PASS" and model["checks"] == 2048
        assert model["full_int16"] and model["exact_page_bounds"] and model["abi"]
        assert model["module_sha256"] == a["modules"][side]
    return dict(parameter=pub["parameter"], raw_records=9, initial_raw_records=9, prior_raw_records=9)

def validate(directory):
    return pointwise.validate(directory, workflow=WORKFLOW, previous_validator=previous)

if __name__ == "__main__":
    import json, sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
