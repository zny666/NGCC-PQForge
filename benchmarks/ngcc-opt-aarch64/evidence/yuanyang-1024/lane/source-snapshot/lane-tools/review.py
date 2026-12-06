import json
import math
from driver import L, lib, save, sha, HEAD
import sys
sys.path.insert(0, str(L/"parent-tools"))
from review_samples import stats, OPS

def main():
    samples, raw = {}, {}
    checksums = None
    for side in ("installed", "candidate"):
        samples[side] = {"wall": [], "cpu": []}
        for batch in range(3):
            path = L/f"formal-{side}-{batch}.json"
            data = json.loads(path.read_text())
            assert data["id"] == "kem-40" and data["instance"] == "YuanYang-KEM"
            assert data["validation"] == "pass" and data["complete"] is True
            assert data["samples"] == 30 and data["unit"] == "ns"
            assert data["worker_threads"] == 1 and data["message_bytes"] == 56
            assert data["actual_backend"] == ("Reference_Implementation" if side == "installed" else "AArch64_Assembly")
            assert data["scope"] == "pqforge-reference-api"
            assert data["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert len(data["public_case_fnv1a64"]) == 30
            if checksums is None: checksums = data["public_case_fnv1a64"]
            assert checksums == data["public_case_fnv1a64"]
            for key, clock in (("measurements", "wall"), ("cpu_measurements", "cpu")):
                assert len(data[key]) == 30
                for value in data[key]:
                    assert set(value) == set(OPS)
                    assert all(type(v) in (int,float) and math.isfinite(v) and v > 0 for v in value.values())
                samples[side][clock].extend(data[key])
            raw[path.name] = sha(path)
    summary = {}
    for clock in ("wall", "cpu"):
        summary[clock] = {}
        for side in samples:
            summary[clock][side] = {
                op: stats([sum(value.values()) if op == "end_to_end" else value[op]
                           for value in samples[side][clock]]) for op in (*OPS, "end_to_end")}
        summary[clock]["e2e_reduction_percent"] = {
            name: 100*(1-summary[clock]["candidate"]["end_to_end"][name+"_us"] /
                       summary[clock]["installed"]["end_to_end"][name+"_us"]) for name in ("mean", "median")}
    gate = all(v >= 1 for v in summary["wall"]["e2e_reduction_percent"].values())
    gate &= all(v > 0 for v in summary["cpu"]["e2e_reduction_percent"].values())
    result = {"head": HEAD, "candidate_id": "kem-40", "parameter": "yuanyang-1024",
              "metadata_alias": "YuanYang-KEM", "timing_gate": "PASS" if gate else "HOLD",
              "approaches": 1, "formal_campaigns": 1, "samples_per_side": 90,
              "all_public_checksums_equal": True, "raw_sha256": raw, "statistics": summary,
              "e2e_definition": "sum of actual complete keygen + encaps + decaps wall/CPU ns per sample",
              "libraries": {s: {"path": str(lib(s)), "sha256": sha(lib(s))} for s in samples},
              "p95_method": "linear interpolation at .95*(n-1), sample stdev"}
    save(L/"timing-review.json", result)
    save(L/"checkpoint.json", {"phase": "formal-complete", "head": HEAD,
         "parameter": "yuanyang-1024", "approaches": 1, "formal_campaigns_completed": 1,
         "timing_gate": result["timing_gate"], "repository_modified": False})
    print(json.dumps({clock: summary[clock]["e2e_reduction_percent"] for clock in summary}))

if __name__ == "__main__":
    main()
