"""Verify selective rejection releases and the actual digest predecessor."""
import csv
from pathlib import Path
from verify_compass_matrix4_evidence import load, sha
import verify_compass_digest_evidence as prior
import verify_compass_sig_stream_evidence_release as sig

WORKFLOWS = {"sign-06": "signature-compass-rejection"}

def previous(directory, pub):
    d = Path(directory)
    assert pub["candidate_id"] == "sign-06" and pub["parameter"] == "COMPASS-SIG-384"
    old = d/"previous/release"
    a = load(d/"acceptance.json")
    assert sha(old/"manifest.json") == a["previous_manifest_sha256"]
    prior.validate(old)
    predecessor = load(old/"publication.json")
    assert (predecessor["candidate_id"], predecessor["parameter"]) == (pub["candidate_id"], pub["parameter"])
    prefix = "vendor/ngcc-opt-aarch64/sign-06/"
    sources = {k:v for k,v in load(old/"main/build.json")["inputs_sha256"].items()
               if k.startswith(prefix) and "/tests/" not in k}
    current = load(d/"current/build.json")["inputs_sha256"]
    assert sources and prefix+"poly_stream_asm.c" in sources
    assert all(current[k] == v for k,v in sources.items())
    candidate = load(d/"candidate/build.json")["inputs_sha256"]
    for q in (2081281, 8380417):
        primitive = d/"primitive"/str(q)
        screen = load(primitive/"screen.json")
        assert screen["status"] == "PASS" and screen["model_cases"] == 8192
        assert screen["sanitizers"] and screen["exact_page_bounds"] and screen["output_sentinels"] and screen["exact_count"]
        assert screen["source_sha256"] == candidate[prefix+"poly_rejection_asm.c"]
        for tag in ("native", "sanitized"):
            assert load(primitive/("test-"+tag+".exit.json"))["exit"] == 0
            command = load(primitive/("compile-"+tag+".command.json"))["argv"]
            assert "-UNDEBUG" in command
            if tag == "sanitized":
                assert "-fsanitize=address,undefined" in command
    for side in ("candidate", "parent", "main"):
        config = load(d/side/"source"/prefix/"implementation.json")
        assert config["default"]["replace"]["poly.c"] == "poly_stream_asm.c"
        assert set(config["overrides"]) == {"COMPASS-SIG-384"}
        assert config["overrides"]["COMPASS-SIG-384"]["replace"]["poly.c"] == "poly_rejection_asm.c"
        assert load(d/side/"build.json")["inputs_sha256"] == candidate
    rows = load(d/"previous/table-rows.json")
    snapshot = list(csv.DictReader((d/"previous/comparison.csv").open()))
    assert rows == [r for r in snapshot if r["candidate_id"] == pub["candidate_id"] and r["parameter"] == pub["parameter"]]
    assert len(rows) == 4
    for row in rows:
        stats = predecessor["statistics"]["wall"]["candidate"][row["operation"]]
        for key in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            assert abs(float(row[key])-stats[key]) < 1.1e-6
        assert int(row["samples"]) == stats["samples"]
    first, hashes, fp, decision = sig.recompute(d/"initial/raw", "sign-06", pub["parameter"])
    review = load(d/"initial/review.json")
    assert decision == "PROMOTE" and first == review["statistics"]
    assert hashes == review["raw_sha256"] and fp == review["fingerprints"]
    confirmation = load(d/"confirmation.json")
    final, final_hashes, final_fp, final_decision = sig.recompute(d/"raw", "sign-06", pub["parameter"])
    assert final_decision == confirmation["decision"] == "PROMOTE"
    assert final == confirmation["statistics"] == pub["statistics"]
    assert final_hashes == confirmation["raw_sha256"] and hashes != final_hashes
    assert final_fp == confirmation["fingerprints"] == fp
    assert confirmation["modules"] == {s:a["modules"]["parent" if s == "candidate" else s]
                                       for s in ("reference", "current", "candidate")}
    return dict(parameter=pub["parameter"], raw_records=9, initial_raw_records=9, prior_raw_records=9)

def validate(directory):
    return sig.validate(directory, workflow=WORKFLOWS["sign-06"], previous_validator=previous)

if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
