"""Continue observed-complete jobs through gated phases, with four coordinators."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import threading
import time
from next_pair import H, PY, run, save, sha

WAVE = H/"continuous-supervision-wave-01"
JOBS = []


def command(script, *args):
    path = H/script
    assert path.is_file()
    return [PY, "-B", str(path), *args]


def phases(label, script, name, start="validate", suffix=()):
    ordered = ("build", "validate", "publish")
    JOBS.append((label, [command(script, phase, name, *suffix)
                        for phase in ordered[ordered.index(start):]]))


def plan():
    # Validation completion was explicitly notified for all three.
    phases("phoenix256s-release", "next_phoenix_extension_phase.py", "phoenix256s", "publish")
    phases("alpha384f-release", "next_alpha_phase.py", "alpha384f", "publish", ("batch",))
    phases("alpha512s-release", "next_alpha_phase.py", "alpha512s", "publish", ("batch",))
    for name in ("alpha512f", "alpha384s"):
        phases(name+"-acceptance", "next_alpha_phase.py", name, suffix=("batch",))
    phases("cedrus384s-acceptance", "next_cedrus_n48_phase.py", "cedrus384s")
    for name in ("alpha160f", "alpha160s", "alpha256f", "alpha256s"):
        phases(name+"-cached-acceptance", "next_alpha_cached_words_phase.py", name)
    for name in ("cedrus256f", "cedrus256s"):
        phases(name+"-cached-acceptance", "next_cedrus_n32_cached_words_phase.py", name)
    phases("cedrus512f-cached-acceptance", "next_cedrus_n64_cached_words_phase.py", "cedrus512f")
    JOBS.append(("cedrus160s-cached-acceptance", [
        command("next_cedrus_s_cached_words_phase.py", phase) for phase in ("validate", "publish")]))
    phases("pike2-acceptance", "next_pike_field_phase.py", "pike2")
    phases("pike3-acceptance", "next_pike_field_phase.py", "pike3", "build")
    # The new model is audited in this same chain before any 160s staging.
    JOBS.append(("resolved160s-acceptance", [
        command("next_resolved_s_completed_audit.py", "160"),
        *[command("next_resolved_s_phase.py", phase, "resolved160s")
          for phase in ("build", "validate", "publish")]]))
    phases("resolved256s-acceptance", "next_resolved_s_phase.py", "resolved256s", "build")
    parameter = "SQISign2Dsquare-Level1-eff_compressed"
    phases("sqisquare1-eff-compressed", "next_sqisquare_window_phase.py", parameter, "build")
    parameter = "SQISign2Dsquare-Level1-eff_uncompressed"
    JOBS.append(("sqisquare1-eff-uncompressed", [
        command("next_sqisquare_harness_preflight.py", parameter),
        *[command("next_sqisquare_window_phase.py", phase, parameter)
          for phase in ("build", "validate", "publish")]]))
    # The independent 1-eff audit has now completed, admitting the other seven.
    for profile in ("1-sec", "2-eff", "2-sec", "3-eff", "3-sec", "5-eff", "5-sec"):
        steps = [command("next_sqisquare_window_model.py", profile),
                 command("next_sqisquare_window_audit.py", profile)]
        for encoding in ("uncompressed", "compressed"):
            parameter = "SQISign2Dsquare-Level"+profile+"_"+encoding
            steps.extend([command("next_sqisquare_interface_preflight.py", parameter),
                          command("next_sqisquare_harness_preflight.py", parameter)])
            steps.extend(command("next_sqisquare_window_phase.py", phase, parameter)
                         for phase in ("build", "validate", "publish"))
        JOBS.append(("sqisquare-"+profile, steps))
    # These original cohorts have completed; audit all six before releasing any.
    parameters = ("MoFang-256", "MoFang-512", "MoFang-768", "MoFang-1024",
                  "MoFang-256-XOF", "MoFang-768-XOF")
    JOBS.append(("mofang-independent-acceptance", [
        command("next_hash_tail_prior_archive.py", "mofang"),
        *[command("next_mofang_streaming_audit.py", parameter) for parameter in parameters]]))
    JOBS.append(("llh-prior-preservation", [command("next_hash_tail_prior_archive.py", "llh")]))
    # The completed r44 prefix publication admits this independently proved cache.
    phases("cedrus384f-cached-acceptance", "next_cedrus_n48_cached_words_phase.py",
           "cedrus384f", "build")


def execute(label, commands):
    lane = WAVE/label
    lane.mkdir()
    progress = {"job": label, "status": "RUNNING", "completed_steps": [],
                "started": time.time(), "commands": commands}
    save(lane/"status.json", progress)
    print("SUPERVISOR START", label, flush=True)
    try:
        for number, argv in enumerate(commands):
            progress["active_command"] = argv
            save(lane/"status.json", progress)
            # Python children own their native admission. Never reserve an outer
            # worker around a coordinator that acquires its own native leases.
            run(lane, f"step-{number:02d}", argv)
            progress["completed_steps"].append(number)
            save(lane/"status.json", progress)
        progress["status"] = "PASS"
    except Exception as error:
        progress["status"] = "FAIL"
        progress["error"] = repr(error)
        # Preserve full logs, and put the first traceback beside the job state.
        log = lane/f"step-{len(progress['completed_steps']):02d}.log"
        if log.exists():
            lines = log.read_text(errors="replace").splitlines()
            first = next((i for i, line in enumerate(lines)
                          if "Traceback" in line or "error:" in line.lower()), 0)
            progress["first_error_context"] = lines[max(0, first-2):first+24]
            progress["full_log"] = str(log)
    progress.pop("active_command", None)
    progress["finished"] = time.time()
    save(lane/"status.json", progress)
    print("SUPERVISOR FINISHED", label, progress["status"], flush=True)
    return progress


if __name__ == "__main__":
    plan()
    WAVE.mkdir()
    save(WAVE/"plan.json", {
        "jobs": [{"label": label, "commands": commands} for label, commands in JOBS],
        "coordinators": 4, "native_worker_limit": 4, "jobs_per_build": 1,
        "source_sha256": sha(__file__), "no_live_command_polling": True,
        "held": {"cedrus512s-r57": "HOLD; never publish or admit dependent r73 cache",
                 "LLH-256-r79": "HOLD; leave installed source and rows unchanged"},
        "hash_release_pending": "Complete independent acceptance, compiler closure and actual-main gates before table writeback."})
    results = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(execute, label, commands) for label, commands in JOBS]
        for future in as_completed(futures):
            results.append(future.result())
            save(WAVE/"completed-jobs.json", results)
    save(WAVE/"summary.json", {"status": "PASS" if all(r["status"] == "PASS" for r in results) else "PARTIAL",
        "jobs": results, "failures": [r["job"] for r in results if r["status"] != "PASS"],
        "hash_source_release_pending": True})
    print("CONTINUOUS SUPERVISION WAVE FINISHED", len(results),
          "FAILURES", sum(r["status"] != "PASS" for r in results), flush=True)
