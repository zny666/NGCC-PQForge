"""Recompute folded-load QILIN samples, build inputs, KAT and decisions."""
from next_pair import H, R, budget, save, sha
from next_cuishen_tail_trial import TRIAL
from next_chash_report import recompute
import json
import math
from pathlib import Path
import shutil


def main():
    t = TRIAL
    frozen = t.frozen()
    cohort = json.loads((t.lane/"cohort-completed.json").read_text())
    assert cohort["status"] == "PASS"
    computed = {}
    for p in t.parameters:
        work = t.lane/p
        review = json.loads((work/"timing-review.json").read_text())
        api = json.loads((work/"api-candidate.json").read_text())
        stats, hashes, fp, decision = recompute(work, t.identity, p)
        assert hashes == review["raw_sha256"] and api["runner_fingerprints"] == fp
        assert decision == review["decision"] == cohort["decisions"][p]
        assert api["status"] == "PASS"
        count = len(api["integer_records"])
        assert count == 107
        assert len(api["integer_records"]) == count
        assert api["overlap_checks"] == count*15 and api["abi_checks"] == count*2
        for clock in ("wall", "cpu"):
            for side in ("reference", "current"):
                for metric in ("mean", "median"):
                    reduction = 100*(1-stats[clock]["candidate"]["end_to_end"][metric+"_us"]/
                                       stats[clock][side]["end_to_end"][metric+"_us"])
                    assert math.isclose(
                        reduction, review["statistics"][clock]["reductions_percent"][side][metric+"_ns"],
                        abs_tol=1e-10)
        for side in ("reference", "current", "candidate"):
            assert api["libraries"][side] == sha(t.module(p, side))
            for batch in range(3):
                tag = f"formal-{side}-{batch}"
                assert json.loads((work/(tag+".exit.json")).read_text())["exit"] == 0
                assert json.loads((work/(tag+".command.json")).read_text())["argv"] == list(map(str, [
                    t.lane/"timing-runner", "speed-cpu", t.module(p,side), "30",
                    work/(tag+".json"), "56", "256"]))
            assert {f.name:sha(f) for f in (work/("kat-"+side)).glob("KAT_*.txt")} == json.loads(
                (work/"kat-reference-hashes.json").read_text())
        for side in ("current", "candidate"):
            receipt = json.loads((t.lane/side/p/"build/hash-06.build.json").read_text())
            assert receipt["build_exit"] == 0
            assert receipt["modules"][0]["sha256"] == sha(t.module(p,side))
            for rel, value in receipt["inputs_sha256"].items():
                assert sha(Path(receipt["source_snapshot"])/rel) == value == sha(t.lane/side/"project"/rel)
        computed[p] = dict(decision=decision, statistics=stats, raw_sha256=hashes)
    shared = "PROMOTE" if all(v["decision"] == "PROMOTE" for v in computed.values()) else "HOLD"
    assert shared == cohort["shared_decision"]
    assert all(sha(R/rel) == sha(t.lane/"current/project"/rel) for rel in frozen["changed_sources"])
    save(t.lane/"independent-raw-audit.json", dict(status="PASS", shared_decision=shared,
        parameters=computed, raw_records=27, total_samples=810, helper_sha256=sha(__file__)))
    if shared == "HOLD":
        dest = R/"benchmarks/ngcc-opt-aarch64/evidence/cuishen-tail-api-attempt"
        dest.mkdir()
        for f in t.lane.rglob("*"):
            if not f.is_file() or f.is_symlink() or f.suffix not in (".json", ".log", ".txt", ".S", ".py", ".c"):
                continue
            if any(label in f.relative_to(t.lane).parts for label in ("project", "sources", "work")):
                continue
            target = dest/f.relative_to(t.lane)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target)
        shutil.copy2(__file__, dest/"next_cuishen_tail_audit_fixed.py")
        save(dest/"decision.json", dict(status="PASS", decision="HOLD",
            shared_parameters=t.parameters, source_unchanged=True))
        save(dest/"manifest.json", {str(f.relative_to(dest)):sha(f) for f in dest.rglob("*")
                                   if f.is_file() and f != dest/"manifest.json"})
    print("CUISHEN DIRECT TAIL WORDS INDEPENDENT AUDIT PASS", shared, flush=True)


if __name__ == "__main__":
    with budget.slot():
        main()
