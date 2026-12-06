"""Full signature trial of the independently screened digest transpose."""
import fcntl
import json
import shutil
import sys
from pathlib import Path
import next_focus_compass_stream_trial as stream
import next_focus_compass_digest_screen as screen
from next_pair import H, R, C, save, sha
from next_small_hash_trial import HashTrial

T = HashTrial("sign-06", tuple(f"COMPASS-SIG-{n}" for n in (128,256,384,512)),
              C / "focus-compass-digest-kem-r170", stream.T.runner_lane, __file__)
stream.T = stream.original.T = T

def setup():
    assert json.loads((screen.L / "screen.json").read_text())["status"] == "PASS"
    T.lane.mkdir()
    with (H.parent / "main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for side in ("current", "candidate"):
            root = T.lane / side / "project"
            root.mkdir(parents=True)
            for folder in ("tools", "metadata"):
                shutil.copytree(R / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (root / "vendor").mkdir()
            (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
            shutil.copytree(R / "vendor/ngcc-opt-aarch64/sign-06", root / "vendor/ngcc-opt-aarch64/sign-06")
        source = screen.L / "inputs/compass_sig_matrix_stream.h"
        assert sha(source) == json.loads((screen.L / "screen.json").read_text())["source_sha256"]
        shutil.copy2(source, T.lane / "candidate/project/vendor/ngcc-opt-aarch64/sign-06/matrix_stream.h")
        for name in ("timing-runner", "runner-freeze.json"):
            shutil.copy2(T.runner_lane / name, T.lane / name)
        shutil.copy2(R / "benchmarks/ngcc-opt-aarch64/comparison.csv", T.lane / "previous-comparison.csv")
        helpers = [Path(__file__), Path(screen.__file__), Path(stream.__file__),
                   H / "next_focus_compass_sig_trial.py", H / "next_focus_compass_stream_screen.py",
                   H / "next_pair.py", H / "next_small_hash_trial.py", H / "next_guarded_region.py",
                   H.parent / "breadth-r06/parent_signature_api.py", H.parent / "breadth-r03/parent_kem_api.py"]
        save(T.lane / "frozen-inputs.json", dict(
             reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
             sources={str(f.relative_to(T.lane)):sha(f)
                      for side in ("current", "candidate")
                      for f in (T.lane / side / "project").rglob("*")
                      if f.is_file() and not f.is_symlink()},
             helpers={str(p):sha(p) for p in helpers},
             baseline_libraries={p:sha(T.module(p, "reference")) for p in T.parameters}))

if __name__ == "__main__":
    {"setup": setup, "cohort": stream.original.cohort}[sys.argv[1]]()
