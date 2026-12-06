"""Full KEM evaluation of independently checked eight-block pointwise code."""
import fcntl
import json
import shutil
import sys
from pathlib import Path
import next_focus_polarlac_f_trial as prior
import next_focus_polarlac_pointwise_screen as screen
from next_pair import H, R, C, save, sha
from next_small_hash_trial import HashTrial

T = HashTrial("kem-30", screen.PARAMETERS, C / "focus-polarlac-pointwise-kem-r164",
              prior.PRIOR.runner_lane, __file__)
prior.T = T

def setup():
    assert json.loads((screen.L / "completed.json").read_text())["status"] == "PASS"
    with (H.parent / "main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        T.lane.mkdir()
        for side in ("current", "candidate"):
            root = T.lane / side / "project"
            root.mkdir(parents=True)
            for name in ("tools", "metadata"):
                shutil.copytree(R / name, root / name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (root / "vendor").mkdir()
            (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
            shutil.copytree(R / "vendor/ngcc-opt-aarch64/kem-30", root / "vendor/ngcc-opt-aarch64/kem-30")
        overlay = T.lane / "candidate/project/vendor/ngcc-opt-aarch64/kem-30"
        config = json.loads((overlay / "implementation.json").read_text())
        for p in T.parameters:
            shutil.copy2(screen.L / p / "ntt.c", overlay / "glue" / p / "ntt.c")
            config["overrides"][p]["replace"]["ntt.c"] = f"glue/{p}/ntt.c"
        save(overlay / "implementation.json", config)
        for name in ("timing-runner", "runner-freeze.json", "kem_api_check.py",
                     "api-helper-adaptation.json", "test_sm3.py", "test_drng.py",
                     "test_native.c", "test_alloc.c"):
            shutil.copy2(prior.PRIOR.lane / name, T.lane / name)
        shutil.copy2(R / "benchmarks/ngcc-opt-aarch64/comparison.csv", T.lane / "previous-comparison.csv")
        helpers = [Path(__file__), Path(screen.__file__), Path(prior.__file__),
                   H / "next_pair.py", H / "next_small_hash_trial.py",
                   H / "next_polarlac_family_trial.py", H / "next_polarlac_large_trial.py",
                   H / "next_polarlac_whole_resume.py", H / "next_hash_trial_verify.py",
                   H / "next_guarded_region.py",
                   *[T.lane / n for n in ("kem_api_check.py", "test_sm3.py", "test_drng.py", "test_native.c", "test_alloc.c")]]
        save(T.lane / "frozen-inputs.json", dict(
            reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
            sources={str(f.relative_to(T.lane)): sha(f)
                     for side in ("current", "candidate")
                     for f in (T.lane / side / "project").rglob("*")
                     if f.is_file() and not f.is_symlink()},
            helpers={str(p): sha(p) for p in helpers},
            baseline_libraries={p: sha(T.module(p, "reference")) for p in T.parameters},
            publication_pending=True))

if __name__ == "__main__":
    {"setup": setup, "cohort": prior.cohort}[sys.argv[1]]()
