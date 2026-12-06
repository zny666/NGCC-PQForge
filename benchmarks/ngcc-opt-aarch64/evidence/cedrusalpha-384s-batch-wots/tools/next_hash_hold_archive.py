"""Preserve completed HOLD trials and prove selected workspace rows stayed intact."""
import csv
import fcntl
import importlib
import json
import math
from pathlib import Path
import shutil
import statistics
import sys
from next_pair import H, R, budget, save, sha
from next_hash_direct_acceptance_resume import kat_records

KINDS = {"feilian": "next_feilian1024_short_trial",
         "llhshort": "next_llh_direct_tail_trial",
         "eijen": "next_eijen_direct_trial",
         "mofang": "next_mofang_release_adapter"}


def audit(kind, parameter):
    mod = importlib.import_module(KINDS[kind])
    trial = mod.TRIAL
    assert parameter in trial.parameters
    complete = json.loads((trial.lane/"cohort-completed.json").read_text())
    assert complete["status"] == "PASS"
    frozen = trial.frozen()
    work = trial.lane/parameter
    review = json.loads((work/"timing-review.json").read_text())
    assert review["status"] == "PASS" and review["decision"] == "HOLD"
    api = json.loads((work/"api-candidate.json").read_text())
    assert api["status"] == "PASS"
    if kind == "mofang":
        independent = json.loads((work/"independent-acceptance/acceptance.json").read_text())
        assert independent["status"] == "PASS" and independent["decision"] == "HOLD"
        fingerprints = independent["runner_replay"][0]["fingerprints"]
        kat_root = work/"independent-acceptance"
        kat_hashes = independent["generated_kat_hashes"]
    else:
        fingerprints = api["runner_fingerprints"]
        kat_root = work
        kat_hashes = json.loads((work/"kat-reference-hashes.json").read_text())
    arrays = {c: {s: [] for s in ("reference", "current", "candidate")} for c in ("wall", "cpu")}
    artifacts = {}
    for side in ("reference", "current", "candidate"):
        assert api["libraries"][side] == sha(trial.module(parameter, side))
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            raw_path = work/(tag+".json")
            assert sha(raw_path) == review["raw_sha256"][tag]
            raw = json.loads(raw_path.read_text())
            instance = parameter.replace("-", "_") if kind == "mofang" else parameter
            assert (raw["id"], raw["instance"]) == (trial.identity, instance)
            assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
            assert raw["complete"] and raw["validation"] == "pass"
            assert raw["samples"] == 30 and raw["worker_threads"] == 1 and raw["unit"] == "ns"
            assert raw["hash_repetitions"] == 256 and raw["message_bytes"] == 56
            assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert raw["public_case_fnv1a64"] == fingerprints
            assert json.loads((work/(tag+".exit.json")).read_text())["exit"] == 0
            assert json.loads((work/(tag+".command.json")).read_text())["argv"] == list(map(str, [
                trial.lane/"timing-runner", "speed-cpu", trial.module(parameter, side),
                "30", raw_path, "56", "256"]))
            for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                        ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                assert len(raw[key]) == len(raw[elapsed]) == 30
                for row, total in zip(raw[key], raw[elapsed]):
                    assert set(row) == {"hash"} and math.isfinite(total) and total > 0
                    assert row["hash"] == total/256
                    arrays[clock][side].append(row["hash"])
            artifacts["raw/"+raw_path.name] = raw_path
            for suffix in (".command.json", ".exit.json", ".log"):
                artifacts["runner-replay/"+tag+suffix] = work/(tag+suffix)
        kat_files = sorted((kat_root/("kat-"+side)).glob("KAT_*.txt"))
        assert len(kat_files) == 2 and kat_records(kat_files) == 4100
        assert {p.name: sha(p) for p in kat_files} == kat_hashes
        for path in kat_files:
            artifacts["generated-kat/"+side+"/"+path.name] = path
    computed, promote = {}, True
    for clock, sides in arrays.items():
        stats = {side: dict(mean_ns=statistics.mean(values), median_ns=statistics.median(values))
                 for side, values in sides.items()}
        assert all(len(values) == 90 for values in sides.values())
        reductions = {side: {metric: 100*(1-stats["candidate"][metric]/stats[side][metric])
                            for metric in ("mean_ns", "median_ns")} for side in ("reference", "current")}
        for side in reductions:
            for metric, value in reductions[side].items():
                assert math.isclose(value, review["statistics"][clock]["reductions_percent"][side][metric],
                                    abs_tol=1e-10)
                promote &= value >= 1 if clock == "wall" else value > 0
        computed[clock] = dict(statistics=stats, reductions_percent=reductions)
    assert not promote
    for side in ("current", "candidate"):
        receipt_path = trial.lane/side/parameter/"build"/(trial.identity+".build.json")
        receipt = json.loads(receipt_path.read_text())
        assert receipt["build_exit"] == 0 and len(receipt["modules"]) == 1
        assert receipt["modules"][0]["sha256"] == sha(trial.module(parameter, side))
        artifacts[side+"/build.json"] = receipt_path
        artifacts[side+"/build.log"] = receipt_path.with_suffix(".log")
        root = trial.lane/side/"project"
        for rel, value in receipt["inputs_sha256"].items():
            source = Path(receipt["source_snapshot"])/rel
            assert sha(root/rel) == sha(source) == value
            artifacts[side+"/source/"+rel] = source
    for name in ("api-candidate.json", "timing-review.json"):
        artifacts["campaign/"+name] = work/name
    for name in ("cohort-completed.json", "frozen-inputs.json", "runner-freeze.json", "previous-table-rows.json"):
        artifacts["campaign/"+name] = trial.lane/name
    for source in trial.lane.glob("next_*.py"):
        artifacts["tools/"+source.name] = source
    artifacts["tools/"+Path(__file__).name] = Path(__file__)
    artifacts["tools/next_hash_direct_acceptance_resume.py"] = H/"next_hash_direct_acceptance_resume.py"
    if kind == "mofang":
        for name in ("next_mofang_release_adapter.py","next_mofang_model.py","next_mofang_streaming_audit.py"):
            artifacts["tools/"+name] = H/name
        artifacts["campaign/independent-acceptance.json"] = kat_root/"acceptance.json"
    if kind == "eijen":
        artifacts["tools/next_eijen_direct_resume.py"] = H/"next_eijen_direct_resume.py"
        artifacts["campaign/streaming-candidate.json"] = work/"streaming-candidate.json"
    dest = work/"held-archive"
    assert not dest.exists()
    previous = [r for r in json.loads((trial.lane/"previous-table-rows.json").read_text())
                if r["parameter"] == parameter]
    changes = [rel for rel in frozen["changed_sources"]
               if "/"+parameter+"/" in rel or rel.endswith("/"+parameter+".c")]
    assert len(changes) == 1
    with (H.parent/"main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        with (R/"benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
            rows = [r for r in csv.DictReader(stream)
                    if (r["candidate_id"], r["parameter"]) == (trial.identity, parameter)]
        assert rows == previous and len(rows) == 2
        source_hashes = {rel: sha(R/rel) for rel in changes}
        assert all(value == sha(trial.lane/"current/project"/rel) for rel, value in source_hashes.items())
        dest.mkdir()
        for rel, source in artifacts.items():
            assert source.suffix not in (".so", ".dylib", ".o", ".a", ".pyc")
            target = dest/rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            assert sha(target) == sha(source)
        save(dest/"archive.json", dict(status="PASS", decision="HOLD", parameter=parameter,
            identity=trial.identity, statistics=computed, selected_table_rows=rows,
            selected_source_sha256=source_hashes, source_unchanged=True, table_unchanged=True,
            raw_records=9, generated_kat_records_per_side=4100, helper_sha256=sha(__file__)))
        save(dest/"manifest.json", {str(p.relative_to(dest)): sha(p) for p in dest.rglob("*")
                                    if p.is_file() and p != dest/"manifest.json"})
    print("HASH HOLD ARCHIVE PASS", parameter, "SOURCE/TABLE UNCHANGED", flush=True)


if __name__ == "__main__":
    with budget.slot():
        audit(*sys.argv[1:])
