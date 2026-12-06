"""Independent r85 release audit using corrected generated-workspace closure normalization."""
import csv
import fcntl
import io
import json
from pathlib import Path
import shutil
import sys
from next_pair import H, R, PY, budget, save, sha
import next_coverage_release as old
import next_coverage_resume as corrected
from next_zc1536_validate import validate
from next_zc1536 import verify, SUITE
from next_zc1536_scalar import Trial, selected


class MainTrial(Trial):
    def module(self, p, side):
        if side == "main":
            return self.lane/"main"/p/"build/modules"/self.identity/"lib"/("lib"+p+".so")
        return super().module(p, side)


def release(group):
    frozen = selected(group)
    trial = MainTrial(frozen.identity, frozen.parameters, frozen.lane, frozen.runner_lane, __file__)
    cohort = json.loads((trial.lane/"cohort-completed.json").read_text())
    assert cohort["status"] == "PASS"
    assert all(v == "PROMOTE" for v in cohort["decisions"].values()), cohort
    for p in trial.parameters:
        old.audit(trial, p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        overlay = R/"vendor/ngcc-opt-aarch64"/trial.identity
        prior = trial.lane/"prior-overlay"
        assert {str(p.relative_to(overlay)): sha(p) for p in overlay.rglob("*") if p.is_file()} == {
            str(p.relative_to(prior)): sha(p) for p in prior.rglob("*") if p.is_file()}
        staged = trial.lane/"candidate/project/vendor/ngcc-opt-aarch64"/trial.identity
        # Every previously published source is retained byte for byte.
        for p in prior.rglob("*"):
            if p.is_file() and p.name != "implementation.json":
                assert sha(staged/p.relative_to(prior)) == sha(p)
        shutil.copytree(staged, overlay, dirs_exist_ok=True)
        save(trial.lane/"source-staged.json", dict(status="PASS", parameters=trial.parameters))
    corrected.verify = verify
    for p in trial.parameters:
        corrected.gate(trial, p)
        for side in ("candidate", "parent", "main"):
            work = trial.lane/p
            tag = "fixed-basis-"+side
            with (work/(tag+".log")).open("x") as log:
                result = budget.native_run([PY, "-B", H/"next_zc1536_fixed_basis.py",
                    trial.module(p, side), work/(tag+".json")], stdout=log,
                    stderr=__import__("subprocess").STDOUT)
            save(work/(tag+".exit.json"), dict(exit=result.returncode))
            assert result.returncode == 0
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        previous = table.read_bytes()
        rows = list(csv.DictReader(io.StringIO(previous.decode())))
        assert not any(r["candidate_id"] == trial.identity and r["parameter"] in trial.parameters for r in rows)
        candidates = json.loads((R/"metadata/ngcc/candidates.json").read_text())["candidates"]
        name = next(m["name"] for m in candidates if m["id"] == trial.identity)
        additions = []
        for p in trial.parameters:
            dest, accepted = old.package(trial, p)
            for helper in (Path(__file__), H/"next_zc1536.py", H/"next_zc1536_model.py",
                           H/"next_coverage_resume.py", H/"next_zc1536_sha3.py",
                           H/"next_zc1536_sha3_run.py", H/"next_zc1536_banked.py",
                           H/"next_zc1536_banked_asm.py", H/"next_zc1536_scalar.py",
                           H/"next_zc1536_scalar_asm.py", H/"next_zc1536_fixed_basis.py",
                           H/"next_zc1536_validate.py"):
                old.text_copy(helper, dest/"tools"/helper.name)
            for helper in SUITE.iterdir():
                if helper.is_file():
                    old.text_copy(helper, dest/"tools/1536-suite"/helper.name)
            for tag in ("api-reference", "oracle-reference", "runner-abi-reference"):
                old.text_copy(trial.lane/p/(tag+".json"), dest/"reference-calibration"/(tag+".json"))
            for side in ("candidate", "parent", "main"):
                oracle = json.loads((dest/side/"oracle.json").read_text())
                assert oracle["permutation_basis_bits"] == 1536 and oracle["fixed_round_checks"] == 64
                old.text_copy(trial.lane/p/("fixed-basis-"+side+".json"), dest/side/"fixed-basis.json")
                assert json.loads((dest/side/"fixed-basis.json").read_text())["checks"] == 3076
            save(dest/"manifest.json", {str(f.relative_to(dest)): sha(f) for f in dest.rglob("*")
                                       if f.is_file() and f.name != "manifest.json"})
            validate(dest)
            for op in ("hash", "end_to_end"):
                stats = accepted["statistics"]["wall"]["candidate"][op]
                additions.append(dict(category="hash", candidate_id=trial.identity, algorithm=name,
                    parameter=p, backend="AArch64_Assembly", api="reference", operation=op,
                    **{k: str(v) if k == "samples" else f"{v:.6f}" for k, v in stats.items()}))
        stream = io.StringIO()
        csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n").writerows(additions)
        assert previous.endswith(b"\n")
        table.write_bytes(previous+stream.getvalue().encode())
        save(trial.lane/"released.json", dict(status="PASS", parameters=trial.parameters,
             previous_table_sha256=__import__("hashlib").sha256(previous).hexdigest(),
             table_sha256=sha(table), added_rows=len(additions), preserved_previous_sources=True))
    print("1536 RELEASED", group, trial.parameters, flush=True)


if __name__ == "__main__":
    release(sys.argv[1])
