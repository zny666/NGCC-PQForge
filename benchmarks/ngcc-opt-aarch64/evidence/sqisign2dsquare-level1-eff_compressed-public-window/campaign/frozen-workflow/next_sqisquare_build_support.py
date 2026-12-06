"""Process-local routing for SQISquare; shared live coordinators stay intact."""
import json
from pathlib import Path
import runpy
import sys
import next_pair as common


PROFILES = ("1-eff", "1-sec", "2-eff", "2-sec",
            "3-eff", "3-sec", "5-eff", "5-sec")
PARAMETERS = tuple("SQISign2Dsquare-Level" + profile + "_" + encoding
                   for profile in PROFILES
                   for encoding in ("uncompressed", "compressed"))
original_paths = common.paths


def paths(parameter):
    if parameter in PARAMETERS:
        return "sign-25", parameter, common.C / (parameter.lower() + "-window")
    return original_paths(parameter)


def install_route():
    common.paths = paths


def existing(script, parameter):
    """Run unchanged provenance helpers in this process with explicit routing."""
    assert parameter in PARAMETERS
    install_route()
    previous = sys.argv
    try:
        sys.argv = [str(common.H / script), parameter]
        runpy.run_path(str(common.H / script), run_name="__main__")
    finally:
        sys.argv = previous


def frozen(parameter):
    _, _, lane = paths(parameter)
    inputs = json.loads((lane / "frozen-inputs.json").read_text())
    assert common.sha(common.R / "vendor/ngcc/upstream.json") == inputs["reference_receipt"]
    for relative, digest in inputs["sources"].items():
        assert common.sha(lane / relative) == digest, relative
    preservation = json.loads((lane / "source-preservation.json").read_text())
    assert preservation["status"] == "PASS"
    assert preservation["selected_parameter"] == parameter
    for path, digest in preservation["helper_sha256"].items():
        assert common.sha(path) == digest, path
    candidate = lane / "candidate/project/vendor/ngcc-opt-aarch64/sign-25/glue" / parameter / "fp.c"
    assert common.sha(candidate) == preservation["candidate_sha256"]
    return lane


def raw_paths(lane):
    return [lane / (f"incremental-current-{batch}.json" if side == "current"
                    else f"formal-{side}-{batch}.json")
            for side in ("installed", "candidate", "current") for batch in range(3)]


def target(parameter, side):
    _, _, lane = paths(parameter)
    assert side in ("candidate", "current", "parent")
    return lane / side / "build/modules/sign-25/lib" / ("lib" + parameter + ".so")


if __name__ == "__main__":
    parameter = sys.argv[1]
    assert parameter in PARAMETERS
    print(json.dumps(dict(parameter=parameter, paths=list(map(str, paths(parameter))))), flush=True)
