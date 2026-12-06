"""Explicit, frozen hash-trial utilities with shared native worker admission."""
import csv
import fcntl
import importlib.util
import json
import math
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
from next_pair import H, R, C, budget, run, save, sha

BASELINE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")


class HashTrial:
    def __init__(self, identity, parameters, lane, runner_lane, coordinator):
        self.identity, self.parameters = identity, tuple(parameters)
        self.lane, self.runner_lane = Path(lane), Path(runner_lane)
        self.coordinator = Path(coordinator)

    def stage(self, changes):
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.lane.mkdir()
            for side in ("current", "candidate"):
                root = self.lane/side/"project"
                root.mkdir(parents=True)
                for folder in ("tools", "metadata"):
                    shutil.copytree(R/folder, root/folder,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
                (root/"benchmarks/data/aarch64").mkdir(parents=True)
                shutil.copy2(R/"benchmarks/data/aarch64/performance.json",
                             root/"benchmarks/data/aarch64/performance.json")
                (root/"vendor").mkdir()
                (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc", target_is_directory=True)
                base = root/"vendor/ngcc-opt-aarch64"/self.identity
                base.parent.mkdir()
                shutil.copytree(R/"vendor/ngcc-opt-aarch64"/self.identity, base)
            for relative, (old, new) in changes.items():
                assert relative.startswith("vendor/ngcc-opt-aarch64/"+self.identity+"/")
                current = self.lane/"current/project"/relative
                assert current.read_text() == old
                (self.lane/"candidate/project"/relative).write_text(new)
            with (R/"benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
                rows = [r for r in csv.DictReader(stream)
                        if r["candidate_id"] == self.identity and r["parameter"] in self.parameters]
            assert len(rows) == 2*len(self.parameters)
            save(self.lane/"previous-table-rows.json", rows)
            runner = json.loads((self.runner_lane/"runner-freeze.json").read_text())
            assert sha(self.runner_lane/"timing-runner") == runner["sha256"]
            assert sha(runner["core"]) == runner["core_sha256"]
            shutil.copy2(self.runner_lane/"timing-runner", self.lane/"timing-runner")
            save(self.lane/"runner-freeze.json", runner)
            save(self.lane/"frozen-inputs.json", {
                "identity": self.identity, "parameters": self.parameters,
                "reference_receipt": sha(R/"vendor/ngcc/upstream.json"),
                "sources": {str(p.relative_to(self.lane)): sha(p)
                    for side in ("current", "candidate")
                    for p in (self.lane/side/"project").rglob("*")
                    if p.is_file() and not p.is_symlink()},
                "baseline_libraries": {p: sha(self.module(p, "reference")) for p in self.parameters},
                "helpers": {str(p): sha(p) for p in
                    (Path(__file__), self.coordinator, H/"next_llh_model.py", H/"next_guarded_region.py")},
                "changed_sources": list(changes), "publication_pending": True})
            for p in (Path(__file__), self.coordinator, H/"next_llh_model.py", H/"next_guarded_region.py"):
                shutil.copy2(p, self.lane/p.name)
        print("SMALL HASH STAGED", self.identity, self.parameters, flush=True)

    def frozen(self):
        record = json.loads((self.lane/"frozen-inputs.json").read_text())
        assert sha(R/"vendor/ngcc/upstream.json") == record["reference_receipt"]
        for path, value in record["sources"].items():
            assert sha(self.lane/path) == value
        for path, value in record["helpers"].items():
            assert sha(path) == value
        for parameter, value in record["baseline_libraries"].items():
            assert sha(self.module(parameter, "reference")) == value
        return record

    def module(self, parameter, side):
        assert parameter in self.parameters
        if side == "reference":
            return BASELINE/self.identity/"lib"/("lib"+parameter+".so")
        assert side in ("current", "candidate", "parent")
        return self.lane/side/parameter/"build/modules"/self.identity/"lib"/("lib"+parameter+".so")

    def build(self, parameter, side):
        root = self.lane/("candidate" if side == "parent" else side)/"project"
        sys.path.insert(0, str(root/"tools"))
        spec = importlib.util.spec_from_file_location("small_hash_arm", root/"tools/arm_optimization.py")
        arm = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(arm)
        arm.subprocess.check_output = lambda argv, **kw: budget.run(
            argv, check=True, stdout=subprocess.PIPE, **kw).stdout
        work = self.lane/side/parameter
        arm.build(self.identity, [parameter], work/"work", work/"build", jobs=1)
        print("SMALL HASH BUILD PASS", parameter, side, flush=True)

    def timing(self, parameter, fingerprints):
        work = self.lane/parameter
        assert sha(self.lane/"timing-runner") == json.loads(
            (self.lane/"runner-freeze.json").read_text())["sha256"]
        arrays = {clock: {side: [] for side in ("reference", "current", "candidate")}
                  for clock in ("wall", "cpu")}
        hashes = {}
        for batch, order in enumerate((("reference", "current", "candidate"),
                                      ("candidate", "reference", "current"),
                                      ("current", "candidate", "reference"))):
            for side in order:
                tag = f"formal-{side}-{batch}"
                path = work/(tag+".json")
                run(work, tag, [self.lane/"timing-runner", "speed-cpu", self.module(parameter, side),
                                "30", path, "56", "256"])
                raw = json.loads(path.read_text())
                assert raw["id"] == self.identity and raw["instance"] == parameter
                assert raw["validation"] == "pass" and raw["complete"] is True
                assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
                assert raw["unit"] == "ns" and raw["worker_threads"] == 1
                assert raw["samples"] == 30 and raw["message_bytes"] == 56
                assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
                assert raw["hash_repetitions"] == 256 and raw["public_case_fnv1a64"] == fingerprints
                for clock, key, elapsed in (("wall", "measurements", "hash_batch_elapsed_ns"),
                                            ("cpu", "cpu_measurements", "hash_batch_cpu_elapsed_ns")):
                    assert len(raw[key]) == len(raw[elapsed]) == 30
                    for row, total in zip(raw[key], raw[elapsed]):
                        assert set(row) == {"hash"} and row["hash"] == total/256
                        assert math.isfinite(total) and total > 0
                    arrays[clock][side].extend(row["hash"] for row in raw[key])
                hashes[tag] = sha(path)
        result, accept = {}, True
        for clock, sides in arrays.items():
            stats = {side: {"mean_ns": statistics.mean(values), "median_ns": statistics.median(values)}
                     for side, values in sides.items()}
            reductions = {side: {metric: 100*(1-stats["candidate"][metric]/stats[side][metric])
                                for metric in ("mean_ns", "median_ns")}
                          for side in ("reference", "current")}
            accept &= all(v >= 1 if clock == "wall" else v > 0 for row in reductions.values() for v in row.values())
            result[clock] = {"statistics": stats, "reductions_percent": reductions}
        save(work/"timing-review.json", {
            "status": "PASS", "decision": "PROMOTE" if accept else "HOLD",
            "statistics": result, "raw_sha256": hashes, "samples_per_side": 90,
            "fingerprints": fingerprints, "publication_pending": True,
            "remaining_release_gates": "Independent raw audit, compiler dependency closure, prior raw preservation and actual-main verification."})
        print("SMALL HASH TIMING", parameter, "PROMOTE" if accept else "HOLD", flush=True)
        return accept
