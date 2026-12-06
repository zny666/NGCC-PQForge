"""Verify selective KEM rejection releases, raw cohorts and digest predecessor."""
from pathlib import Path
from verify_compass_matrix4_evidence import load, sha
import verify_compass_matrix4_evidence as kem
import verify_compass_digest_evidence as digest

WORKFLOWS = {"kem-11": "kem-compass-rejection"}

def previous(directory, pub):
    d = Path(directory)
    assert pub["candidate_id"] == "kem-11"
    assert pub["parameter"] == "COMPASS-KEM-512"
    old = d/"previous/release"
    a = load(d/"acceptance.json")
    assert sha(old/"manifest.json") == a["previous_manifest_sha256"]
    digest.validate(old)
    predecessor = load(old/"publication.json")
    assert (predecessor["candidate_id"], predecessor["parameter"]) == (pub["candidate_id"], pub["parameter"])
    prefix = "vendor/ngcc-opt-aarch64/kem-11/"
    sources = {k:v for k,v in load(old/"main/build.json")["inputs_sha256"].items()
               if k.startswith(prefix) and "/tests/" not in k}
    current = load(d/"current/build.json")["inputs_sha256"]
    assert sources and prefix+"matrix_stream.h" in sources
    assert all(current[k] == v for k,v in sources.items())
    import csv
    rows = load(d/"previous/table-rows.json")
    snapshot = list(csv.DictReader((d/"previous/comparison.csv").open()))
    assert rows == [r for r in snapshot if r["candidate_id"] == pub["candidate_id"] and r["parameter"] == pub["parameter"]]
    assert len(rows) == 4
    for row in rows:
        stats = predecessor["statistics"]["wall"]["candidate"][row["operation"]]
        for key in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
            assert abs(float(row[key])-stats[key]) < 1.1e-6
        assert int(row["samples"]) == stats["samples"]
    first, hashes, fp, decision = kem.recompute(d/"initial/raw", "kem-11", pub["parameter"])
    review = load(d/"initial/review.json")
    assert decision == "PROMOTE" and first == review["statistics"]
    assert hashes == review["raw_sha256"] and fp == review["fingerprints"]
    confirmation = load(d/"confirmation.json")
    final, final_hashes, final_fp, final_decision = kem.recompute(d/"raw", "kem-11", pub["parameter"])
    assert final_decision == confirmation["decision"] == "PROMOTE"
    assert confirmation["status"] == "PASS"
    assert final == confirmation["statistics"] == pub["statistics"]
    assert final_hashes == confirmation["raw_sha256"] and hashes != final_hashes
    assert final_fp == confirmation["fingerprints"] == fp
    assert confirmation["modules"] == {s:a["modules"]["parent" if s == "candidate" else s]
                                       for s in ("reference", "current", "candidate")}
    candidate = load(d/"candidate/build.json")["inputs_sha256"]
    source = (d/"candidate/source"/prefix/"indcpa_rejection_reference.inc").read_bytes()
    aliases = b"#define gen_a(A,B) gen_matrix(A,B,0)\n#define gen_at(A,B) gen_matrix(A,B,1)\n"
    assert source.startswith(aliases)
    import hashlib
    for q in ("3329", "7681"):
        primitive = d/"primitive"/q
        screen = load(primitive/"screen.json")
        assert screen["status"] == "PASS" and screen["model_cases"] == 8192
        assert screen["sanitizers"] and screen["exact_page_bounds"]
        assert screen["output_sentinels"] and screen["exact_count"]
        assert hashlib.sha256(source[len(aliases):]).hexdigest() == screen["source_sha256"]
        for tag in ("native", "sanitized"):
            assert load(primitive/("test-"+tag+".exit.json"))["exit"] == 0
            command = load(primitive/("compile-"+tag+".command.json"))["argv"]
            assert "-UNDEBUG" in command
            if tag == "sanitized":
                assert "-fsanitize=address,undefined" in command
    baseline = load(d/"current/source"/prefix/"implementation.json")
    for side in ("candidate", "parent", "main"):
        config = load(d/side/"source"/prefix/"implementation.json")
        assert config["default"] == baseline["default"]
        assert config["default"]["replace"]["indcpa.c"] == "indcpa_asm.c"
        assert set(config["overrides"]) == {"COMPASS-KEM-512"}
        for parameter in config["overrides"]:
            expected = dict(baseline["default"])
            expected["replace"] = dict(expected["replace"], **{"indcpa.c": "indcpa_rejection_asm.c"})
            assert config["overrides"][parameter] == expected
        assert load(d/side/"build.json")["inputs_sha256"] == candidate
    return dict(parameter=pub["parameter"], raw_records=9, initial_raw_records=9, prior_raw_records=9)

def validate(directory):
    return kem.validate(directory, workflow=WORKFLOWS["kem-11"], previous_validator=previous)

if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
