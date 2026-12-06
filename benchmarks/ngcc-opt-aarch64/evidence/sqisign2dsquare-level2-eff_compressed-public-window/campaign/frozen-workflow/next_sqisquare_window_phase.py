"""Build, validate, and release SQISquare windows through explicit family gates."""
import importlib
import json
from pathlib import Path
import subprocess
import sys
from next_sqisquare_build_support import (
    PARAMETERS, existing, frozen, install_route, paths, raw_paths, target)
from next_pair import H, R, C, PY, run, save, sha


def check(parameter, side="candidate", bound=False):
    lane = frozen(parameter)
    output = lane / ("api-" + side + ("-bound" if bound else "") + ".json")
    # The full verifier includes both integer-field and four ABI entry checks.
    # Its own compute slot is acquired internally: no outer computing wrapper.
    tag = "abi-" + side if not (lane / ("abi-" + side + ".exit.json")).exists() else (
        "api-" + side + ("-bound" if bound else ""))
    reference = lane / "installed/prefix/lib/pqforge/modules/sign-25/lib" / (
        "lib" + parameter + ".so")
    run(lane, tag, [PY, "-B", H / "next_sqisquare_full_verify.py", parameter,
                   reference, target(parameter, side), lane / "abi.dylib", output,
                   *(raw_paths(lane) if bound else [])])
    proof = json.loads(output.read_text())
    assert proof["status"] == "PASS" and proof["parameter"] == parameter
    assert proof["integer_checks"] == 192 and proof["altered_message_rejections"] == 30
    assert proof["coordinator_sha256"] == sha(H / "next_sqisquare_full_verify.py")
    assert proof["abi_library_sha256"] == sha(lane / "abi.dylib")
    assert proof["guarded_allocator_sha256"] == sha(H / "next_guarded_region.py")
    assert proof["api_wrapper_sha256"] == sha(H.parent / "breadth-r06/parent_signature_api.py")
    assert proof["libraries"] == [
        dict(path=str(path), sha256=sha(path)) for path in (reference, target(parameter, side))]
    assert len(proof["raw_sha256"]) == (9 if bound else 0)
    if bound:
        assert proof["raw_sha256"] == {str(path): sha(path) for path in raw_paths(lane)}


def prepare(parameter):
    lane = frozen(parameter)
    run(lane, "abi-compile", ["clang", "-O2", "-dynamiclib", "-Wl,-undefined,error",
                             C / "abi8.S", "-o", lane / "abi.dylib"])
    api = R / "vendor/ngcc/api"
    run(lane, "kat-compile", ["clang", "-O2", "-std=gnu11", "-I" + str(api),
        api / "ngcc_kat.c", api / "drng.c", "-o", lane / "ngcc_kat"])
    reference = lane / "installed/prefix/lib/pqforge/modules/sign-25/lib" / (
        "lib" + parameter + ".so")
    files = []
    for side, library in (("installed", reference), ("candidate", target(parameter, "candidate"))):
        folder = lane / ("kat-" + side)
        folder.mkdir()
        run(lane, "kat-" + side, [lane / "ngcc_kat", "--out-dir", folder,
                                "--count", "100", "--timeout", "0", library], allowed=(0, 2))
        matches = list(folder.glob("KAT_*.txt"))
        assert len(matches) == 1
        files.append(matches[0])
    assert files[0].name == files[1].name and files[0].read_bytes() == files[1].read_bytes()
    assert files[0].read_text().count("Count = ") == 100
    save(lane / "kat-parity.json", dict(status="PASS", records_per_side=100,
         full_file_equal=True, sha256=sha(files[0]), official_vectors_checked=False))
    check(parameter)


def formal(parameter):
    lane = frozen(parameter)
    freeze = json.loads((lane / "runner-freeze.json").read_text())
    assert sha(lane / "timing-runner") == freeze["sha256"]
    assert sha(freeze["core"]) == freeze["core_sha256"]
    assert sha(lane / "installed/project/tools/ngcc_runner.c") == freeze["source_sha256"]
    libraries = {
        "installed": lane / "installed/prefix/lib/pqforge/modules/sign-25/lib" / (
            "lib" + parameter + ".so"),
        **{side: target(parameter, side) for side in ("candidate", "current")}}
    orders = (("installed", "current", "candidate"), ("candidate", "installed", "current"),
              ("current", "candidate", "installed"))
    for batch, order in enumerate(orders):
        fingerprints = []
        for side in order:
            tag = f"incremental-current-{batch}" if side == "current" else f"formal-{side}-{batch}"
            run(lane, tag, [lane / "timing-runner", "speed-cpu", libraries[side],
                           "30", lane / (tag + ".json"), "56"])
            fingerprints.append(json.loads((lane / (tag + ".json")).read_text())[
                "public_case_fnv1a64"])
        assert all(value == fingerprints[0] for value in fingerprints)


def phase(action, parameter):
    assert action in ("build", "validate", "publish") and parameter in PARAMETERS
    install_route()
    import next_pair as common
    if action == "build":
        subprocess.run([PY, "-B", H / "next_setup_sqisquare_window.py", parameter], check=True)
        frozen(parameter)
        common.reference(parameter)
        common.candidate(parameter)
        common.candidate(parameter, current=True)
    elif action == "validate":
        lane = frozen(parameter)
        for side in ("candidate", "current"):
            receipt = json.loads((lane / side / "build/sign-25.build.json").read_text())
            assert receipt["build_exit"] == 0
            assert receipt["modules"][0]["sha256"] == sha(target(parameter, side))
        prepare(parameter)
        formal(parameter)
        from next_sqisquare_timing_review import review
        result = review(parameter)
        check(parameter, bound=True)
        check(parameter, "current", True)
        existing("next_current_receipt.py", parameter)
        existing("next_reference_closure.py", parameter)
        if result["decision"] == "PROMOTE":
            common.candidate(parameter, parent=True)
            check(parameter, "parent", True)
            # Import only after installing process-local explicit routing.
            closure_module = importlib.import_module("next_review")
            closure_module.paths = paths
            closure_module.libraries = common.libraries
            closure_module.closure(parameter)
        existing("next_archive_trial.py", parameter)
    else:
        lane = frozen(parameter)
        assert (lane / "workflow-sha256.json").exists()
        if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
            from next_sqisquare_release import stage, main, release
            stage(parameter)
            main(parameter)
            release(parameter)
            run(lane, "report-refresh", [PY, "-B", H / "next_progress_refresh.py"])
    print("SQISQUARE WINDOW PHASE FINISHED", action, parameter, flush=True)


if __name__ == "__main__":
    assert len(sys.argv) == 3
    phase(*sys.argv[1:])
