"""Independently recompute strict three-way SQISquare timing from nine raws."""
import json
import math
from next_pair import sha, save
from next_review import stats
from next_sqisquare_build_support import paths


def review(parameter):
    identity, _, lane = paths(parameter)
    operations = ("keygen", "sign", "verify")
    arrays, hashes, fingerprints = {}, {}, {}
    for side in ("installed", "candidate", "current"):
        arrays[side] = {"wall": [], "cpu": []}
        for batch in range(3):
            path = lane / (f"incremental-current-{batch}.json" if side == "current"
                           else f"formal-{side}-{batch}.json")
            data = json.loads(path.read_text())
            assert data["id"] == identity and data["instance"] == parameter
            assert data["actual_backend"] == (
                "Reference_Implementation" if side == "installed" else "AArch64_Assembly")
            assert data["complete"] is True and data["validation"] == "pass"
            assert data["samples"] == 30 and data["worker_threads"] == 1
            assert data["unit"] == "ns" and data["message_bytes"] == 56
            assert data["seed_schedule"] == "original-48-byte-sample-index-v1"
            fingerprints[side, batch] = data["public_case_fnv1a64"]
            assert len(fingerprints[side, batch]) == 30
            for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
                assert len(data[key]) == 30
                for sample in data[key]:
                    assert set(sample) == set(operations)
                    assert all(math.isfinite(v) and v > 0 for v in sample.values())
                arrays[side][clock].extend(data[key])
            hashes[str(path)] = sha(path)
    for batch in range(3):
        assert all(fingerprints[side, batch] == fingerprints["installed", batch]
                   for side in arrays)
    summary = {}
    for clock in ("wall", "cpu"):
        summary[clock] = {
            side: {op: stats([sum(sample.values()) if op == "end_to_end" else sample[op]
                              for sample in arrays[side][clock]])
                   for op in (*operations, "end_to_end")}
            for side in arrays}
        for baseline, field in (("installed", "e2e_reduction_percent"),
                                ("current", "incremental_reduction_percent")):
            summary[clock][field] = {
                measure: 100 * (1 - summary[clock]["candidate"]["end_to_end"][measure + "_us"] /
                                summary[clock][baseline]["end_to_end"][measure + "_us"])
                for measure in ("mean", "median")}
    promote = all(
        min(summary[clock][field].values()) >= 1 if clock == "wall"
        else min(summary[clock][field].values()) > 0
        for clock in ("wall", "cpu")
        for field in ("e2e_reduction_percent", "incremental_reduction_percent"))
    save(lane / "statistics.json", summary)
    result = dict(candidate_id=identity, parameter=parameter,
                  decision="PROMOTE" if promote else "HOLD",
                  statistics=summary, raw_sha256=hashes, all_public_checksums_equal=True)
    save(lane / "timing-review.json", result)
    print(json.dumps(dict(parameter=parameter, decision=result["decision"],
        wall=summary["wall"]["e2e_reduction_percent"],
        incremental=summary["wall"]["incremental_reduction_percent"])), flush=True)
    return result
