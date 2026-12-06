"""Verify complete-KEM and exact-arithmetic evidence for PolarLAC pointwise."""
import csv
import gzip
import hashlib
import re
from pathlib import Path
from verify_scloud_fused_evidence import sha, load, summarize

WORKFLOW = "kem-polarlac-pointwise"
SIDES = ("reference", "current", "candidate")
OPS = ("keygen", "encaps", "decaps", "end_to_end")

def recompute(directory, identity, parameter):
    assert identity == "kem-30" and parameter in ("POLARLAC-512", "POLARLAC-512-Star")
    arrays = {clock: {s: {op: [] for op in OPS} for s in SIDES} for clock in ("wall", "cpu")}
    hashes, fp = {}, None
    for side in SIDES:
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            path = Path(directory) / (tag + ".json")
            raw = load(path)
            assert (raw["id"], raw["instance"]) == (identity, parameter)
            assert raw["complete"] is True and raw["validation"] == "pass"
            assert (raw["samples"], raw["worker_threads"], raw["message_bytes"], raw["unit"], raw["hash_repetitions"]) == (30, 1, 56, "ns", 1)
            assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
            assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
            if fp is None:
                fp = raw["public_case_fnv1a64"]
            assert len(fp) == 30 and fp == raw["public_case_fnv1a64"]
            for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
                assert len(raw[key]) == 30
                for row in raw[key]:
                    assert set(row) == set(OPS[:-1])
                    for op in OPS[:-1]:
                        arrays[clock][side][op].append(row[op])
                    arrays[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag] = sha(path)
    st = {clock: {s: {op: summarize(v) for op,v in rows.items()} for s,rows in values.items()}
          for clock,values in arrays.items()}
    passed = True
    for clock, values in st.items():
        for side in ("reference", "current"):
            for metric in ("mean_us", "median_us"):
                gain = 100 * (1-values["candidate"]["end_to_end"][metric]/values[side]["end_to_end"][metric])
                passed &= gain >= 1 if clock == "wall" else gain > 0
        values["installed"] = values["current"]
    return st, hashes, fp, "PROMOTE" if passed else "HOLD"

def validate(directory, workflow=WORKFLOW, previous_validator=None):
    d = Path(directory)
    manifest = load(d / "manifest.json")
    assert set(manifest) == {str(p.relative_to(d)) for p in d.rglob("*") if p.is_file() and p.name != "manifest.json"}
    for rel, value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(d / rel) == value
    pub, a = load(d / "publication.json"), load(d / "acceptance.json")
    assert (pub["workflow"], pub["state"], pub["decision"]) == (workflow, "RELEASED", "PROMOTE")
    st, hashes, fp, decision = recompute(d / "raw", pub["candidate_id"], pub["parameter"])
    assert decision == "PROMOTE" and pub["statistics"] == st
    assert a["status"] == "PASS" and a["actual_main_verified"]
    assert (a["statistics"], a["raw_sha256"], a["fingerprints"]) == (st, hashes, fp)
    initial, initial_hashes, initial_fp, initial_decision = recompute(d / "initial/raw", pub["candidate_id"], pub["parameter"])
    assert initial_decision == "PROMOTE" and initial_fp == fp
    assert load(d / "initial/review.json")["raw_sha256"] == initial_hashes
    assert load(d / "parent-review.json")["raw_sha256"] == hashes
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
        for name in ("api", "symmetric"):
            rec = load(d / side / (name + ".json"))
            assert rec["status"] == "PASS" and rec["library_sha256"] == a["modules"][side]
        api = load(d / side / "api.json")
        assert api["full_records"] == 30 and api["cross_decapsulations"] == 60
        assert api["exact_drng_state_bytes"] == 165 and api["post_failure_draw_bytes"] == 64
        pw = load(d / side / "pointwise.json")
        assert pw["status"] == "PASS" and pw["checks"] == 3584
        assert pw["module_sha256"] == a["modules"][side] and pw["abi"] and pw["partial_overlap"]
        assert load(d / side / "runner-abi.json")["fingerprints"] == fp
    model = load(d / "primitive/screen.json")
    assert model["status"] == "PASS" and model["model_cases"] == (12288 if workflow == "kem-polarlac-ntt" else 10240) and model["sanitizers"]
    assert model["source_sha256"] == sha(d / "candidate/source" / ("vendor/ngcc-opt-aarch64/kem-30/glue/" + pub["parameter"] + "/ntt.c"))
    for tag in ("native", "sanitized"):
        assert load(d / "primitive" / ("test-" + tag + ".exit.json"))["exit"] == 0
    for side in ("reference", "current", "candidate", "parent", "main"):
        assert load(d / "generated-kat" / side / "exit.json")["exit"] == 2
        for name, value in a["kat_sha256"].items():
            content = gzip.decompress((d / "generated-kat" / side / (name + ".gz")).read_bytes())
            assert hashlib.sha256(content).hexdigest() == value
            assert re.findall(rb"^Count = (\d+)$", content, re.M) == [str(i).encode() for i in range(100)]
    assert a["generated_kat_records"] == 100 and "inherited" in a["kat_limitation"]
    if previous_validator is not None:
        return previous_validator(d, pub)
    rows = load(d / "previous/table-rows.json")
    previous = list(csv.DictReader((d / "previous/comparison.csv").open()))
    assert rows == [r for r in previous if r["candidate_id"] == "kem-30" and r["parameter"] == pub["parameter"]]
    return dict(parameter=pub["parameter"], raw_records=9, prior_raw_records=9)

if __name__ == "__main__":
    import json, sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
