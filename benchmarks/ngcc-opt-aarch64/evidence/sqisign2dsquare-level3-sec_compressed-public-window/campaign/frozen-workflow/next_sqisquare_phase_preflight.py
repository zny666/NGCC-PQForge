"""Static routes and synthetic timing rejection checks, never performance evidence."""
import ast
import contextlib
import io
import json
from pathlib import Path
import tempfile
from next_pair import H, C, save, sha
from next_sqisquare_build_support import PARAMETERS, paths
import next_sqisquare_timing_review as timing


scripts = ("next_sqisquare_build_support.py", "next_sqisquare_timing_review.py",
           "next_sqisquare_window_phase.py", "next_setup_sqisquare_window.py",
           "next_sqisquare_phase_preflight.py")
for script in scripts:
    ast.parse((H / script).read_text(), filename=script)
for parameter in PARAMETERS:
    assert paths(parameter) == ("sign-25", parameter, C / (parameter.lower() + "-window"))
assert paths("pike2") == ("kem-31", "NGCC-2", C / "pike2-breadth-r74")
parameter = PARAMETERS[0]
original_paths = timing.paths
results = []
try:
    with tempfile.TemporaryDirectory(prefix="sqisquare-timing-contract-") as folder:
        lane = Path(folder)
        timing.paths = lambda value: ("sign-25", value, lane)

        def samples(wall, cpu):
            for side in ("installed", "candidate", "current"):
                for batch in range(3):
                    name = (f"incremental-current-{batch}" if side == "current"
                            else f"formal-{side}-{batch}")
                    save(lane / (name + ".json"), dict(
                        id="sign-25", instance=parameter,
                        actual_backend=("Reference_Implementation" if side == "installed"
                                        else "AArch64_Assembly"),
                        complete=True, validation="pass", samples=30, worker_threads=1,
                        unit="ns", message_bytes=56,
                        seed_schedule="original-48-byte-sample-index-v1",
                        public_case_fnv1a64=list(range(30)),
                        measurements=[dict(keygen=v, sign=v, verify=v) for v in wall[side]],
                        cpu_measurements=[dict(keygen=v, sign=v, verify=v) for v in cpu[side]]))

        def observed(label, candidate_wall, candidate_cpu, expected):
            base = dict(installed=[1000] * 30, current=[800] * 30)
            samples(dict(base, candidate=candidate_wall), dict(base, candidate=candidate_cpu))
            with contextlib.redirect_stdout(io.StringIO()):
                result = timing.review(parameter)
            assert result["decision"] == expected, label
            assert len(result["raw_sha256"]) == 9
            assert all(summary["candidate"]["end_to_end"]["samples"] == 90
                       for summary in result["statistics"].values())
            results.append(dict(case=label, expected=expected, observed=result["decision"]))

        observed("both baselines and both clocks improve", [780] * 30, [780] * 30, "PROMOTE")
        observed("reference gain but current wall below one percent", [795] * 30,
                 [780] * 30, "HOLD")
        observed("mean improves but median does not", [800] * 16 + [700] * 14,
                 [780] * 30, "HOLD")
        observed("cpu equal to frozen current", [780] * 30, [800] * 30, "HOLD")
        observed("cpu median regresses despite better mean", [780] * 30,
                 [810] * 16 + [700] * 14, "HOLD")
        # Corrupted parity must fail before any acceptance claim.
        samples({side: [700 if side == "candidate" else 1000] * 30
                 for side in ("installed", "candidate", "current")},
                {side: [700 if side == "candidate" else 1000] * 30
                 for side in ("installed", "candidate", "current")})
        path = lane / "incremental-current-1.json"
        corrupt = json.loads(path.read_text())
        corrupt["public_case_fnv1a64"][7] += 1
        save(path, corrupt)
        try:
            timing.review(parameter)
        except AssertionError:
            results.append(dict(case="mismatched fingerprint", observed="REJECT"))
        else:
            raise AssertionError("mismatched fingerprint was accepted")
        # Negative and nonfinite elapsed values cannot enter statistics.
        for value in (-1, float("nan")):
            corrupt["public_case_fnv1a64"] = list(range(30))
            corrupt["cpu_measurements"][0]["verify"] = value
            save(path, corrupt)
            try:
                timing.review(parameter)
            except AssertionError:
                results.append(dict(case="invalid elapsed value", observed="REJECT"))
            else:
                raise AssertionError("invalid timing sample was accepted")
finally:
    timing.paths = original_paths
save(H / "sqisquare-phase-static-preflight.json", dict(
    status="PASS", routes=16, synthetic_contract_checks=results,
    helper_sha256={str(H / script): sha(H / script) for script in scripts},
    native_build_pending=True, native_full_harness_pending=True,
    actual_performance_pending=True, publication_integration_pending=True,
    scope="Syntax, explicit process-local routes, and synthetic acceptance/rejection only."))
print("SQISQUARE PHASE STATIC PREFLIGHT PASS", 16, len(results), flush=True)
