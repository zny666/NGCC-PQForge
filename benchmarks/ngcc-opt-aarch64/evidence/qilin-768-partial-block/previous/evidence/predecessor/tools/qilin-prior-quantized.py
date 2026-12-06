"""Preserve and independently recompute prior hash raw evidence, read-only upstream."""
import json
import math
from pathlib import Path
import shutil
import statistics
import sys
from next_pair import R, C, budget, save, sha

EVIDENCE = R/"benchmarks/ngcc-opt-aarch64/evidence"
CACHE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization")


def collect(lane, identity, parameter, rows):
    old = next(row for row in rows if row["parameter"] == parameter and row["operation"] == "end_to_end")
    table_rows = [row for row in rows if row["parameter"] == parameter]
    assert len(table_rows) == 2
    artifacts, raw_records, provenance = {}, [], None
    # Current rows may already have replaced the original qualification data.
    # Select the publication whose native samples actually match these rows.
    for source in sorted(EVIDENCE.glob("*/publication.json")):
        publication = json.loads(source.read_text())
        if (publication.get("candidate_id"), publication.get("parameter")) != (identity, parameter):
            continue
        stat = publication["statistics"]["wall"]["candidate"]["end_to_end"]
        if not all(abs(float(old[key])-stat[key]) < 1.1e-6 for key in ("mean_us", "median_us")):
            continue
        manifest_path = source.parent/"manifest.json"
        manifest = json.loads(manifest_path.read_text())
        assert sha(source) == manifest["publication.json"]
        for relative in ("publication.json", "parent-review.json", "manifest.json"):
            path = source.parent/relative
            if relative != "manifest.json":
                assert sha(path) == manifest[relative]
            artifacts["prior-publication/"+relative] = path
        for relative, value in manifest.items():
            if not relative.startswith("raw/"):
                continue
            path = source.parent/relative
            assert sha(path) == value
            artifacts["prior-publication/"+relative] = path
            name = path.name
            side = ("baseline" if name.startswith("formal-installed-") else
                    "optimized" if name.startswith("formal-candidate-") else "current")
            raw_records.append((side, int(name.rsplit("-", 1)[1].split(".")[0]), path, value))
        for relative in manifest:
            if relative.startswith("candidate/source/") or relative in ("candidate/build.json", "candidate/build.log"):
                path = source.parent/relative
                assert sha(path) == manifest[relative]
                artifacts["prior-publication/"+relative] = path
        provenance = {"kind": "published", "path": str(source), "sha256": sha(source),
                      "cache_only_identities": publication["cache_only_identities"]}
        break
    if provenance is None:
        root = CACHE/"repo-compat/qualified-all"/identity
        result_path, plan_path = root/"results.json", root/"plan.json"
        data = json.loads(result_path.read_text())
        plan = json.loads(plan_path.read_text())
        assert data["status"] == "complete"
        record = next(r for r in data["results"] if r["parameter"] == parameter)
        profile = next(p for p in plan["profiles"] if p["parameter"] == parameter)
        assert len(record["records"]) == 6
        libraries = {}
        for side in ("baseline", "optimized"):
            path = Path(profile[side+"_path"])
            expected = profile["baseline_sha256"] if side == "baseline" else profile["sha256"]
            assert sha(path) == expected == record[side+"_sha256"]
            libraries[side] = {"path": str(path), "sha256": expected}
        artifacts.update({"qualification/results.json": result_path, "qualification/plan.json": plan_path})
        for number, item in enumerate(record["records"]):
            path = root/item["raw"]
            assert sha(path) == item["sha256"]
            raw_records.append((item["kind"], item["batch"], path, item["sha256"]))
            artifacts[f"qualification/raw/{number:02d}-"+path.name] = path
        provenance = {"kind": "qualified", "record": record, "libraries": libraries}
    arrays = {side: {clock: [] for clock in ("wall", "cpu")} for side in ("baseline", "optimized")}
    cases = {side: {} for side in arrays}
    for side, batch, path, value in raw_records:
        if side == "current":
            continue
        assert side in arrays and batch not in cases[side]
        raw = json.loads(path.read_text())
        assert raw["id"] == identity
        assert raw["instance"] == (parameter.replace("-", "_") if identity == "hash-19" else parameter)
        assert raw["actual_backend"] == ("Reference_Implementation" if side == "baseline" else "AArch64_Assembly")
        assert raw["validation"] == "pass" and raw["complete"] is True
        assert raw["samples"] == 30 and raw["worker_threads"] == 1 and raw["unit"] == "ns"
        assert raw["message_bytes"] == 56 and raw["seed_schedule"] == "original-48-byte-sample-index-v1"
        cases[side][batch] = raw["public_case_fnv1a64"]
        assert len(cases[side][batch]) == 30
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            assert len(raw[key]) == 30
            for sample in raw[key]:
                assert set(sample) == {"hash"} and math.isfinite(sample["hash"]) and (sample["hash"] > 0 if clock == "wall" else sample["hash"] >= 0)
            arrays[side][clock].extend(sample["hash"] for sample in raw[key])
    assert cases["baseline"] == cases["optimized"]
    assert set(cases["baseline"]) == {0, 1, 2}
    stats = {side: {clock: {"mean_us": statistics.mean(values)/1000,
                           "median_us": statistics.median(values)/1000}
                    for clock, values in clocks.items()} for side, clocks in arrays.items()}
    assert all(len(values) == 90 for clocks in arrays.values() for values in clocks.values())
    for row in table_rows:
        assert row["operation"] in ("hash", "end_to_end")
        for key in ("mean_us", "median_us"):
            assert abs(float(row[key])-stats["optimized"]["wall"][key]) < 1.1e-6
    destination = lane/parameter/"prior-preserved"
    destination.mkdir(parents=True)
    hashes = {}
    for relative, source in artifacts.items():
        target = destination/relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        assert sha(target) == sha(source)
        hashes[relative] = sha(target)
    save(destination/"prior-record.json", {
        "status": "PASS", "identity": identity, "parameter": parameter,
        "prior_table_rows": table_rows, "statistics": stats, "provenance": provenance,
        "raw_sha256": {str(path): value for _, _, path, value in raw_records},
        "samples_per_side": 90, "fingerprints": cases["baseline"],
        "copied_artifacts": hashes, "coordinator_sha256": sha(__file__),
        "source_table_rows_sha256": sha(lane/"previous-table-rows.json")})
    hashes["prior-record.json"] = sha(destination/"prior-record.json")
    save(destination/"manifest.json", hashes)
    print("HASH TAIL PRIOR PRESERVED PASS", parameter, len(raw_records), len(hashes), flush=True)


if __name__ == "__main__":
    kind = sys.argv[1]
    lane, identity = (C/"mofang-streaming-r78", "hash-19") if kind == "mofang" else (C/"llh-direct-tail-r79", "hash-16")
    assert kind in ("mofang", "llh")
    assert json.loads((lane/"cohort-completed.json").read_text())["status"] == "PASS"
    frozen = json.loads((lane/"frozen-inputs.json").read_text())
    parameters = tuple(frozen["baseline_libraries"])
    rows = json.loads((lane/"previous-table-rows.json").read_text())
    with budget.slot():
        for parameter in parameters:
            collect(lane, identity, parameter, rows)
