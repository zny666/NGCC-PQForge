"""Fresh matrix4 trial with the runner's one-call KEM sampling contract."""
import json
import sys
from pathlib import Path
import next_focus_compass_matrix4 as trial

trial.LANE = trial.C / "focus-compass-matrix4-kem-r125"
original_run = trial.run

def kem_run(lane, tag, argv, **kwargs):
    argv = list(argv)
    if tag.startswith("formal-"):
        assert argv[1] == "speed-cpu" and str(argv[-1]) == "256"
        argv[-1] = "1"
    result = original_run(lane, tag, argv, **kwargs)
    if tag.startswith("formal-"):
        raw = json.loads(Path(argv[4]).read_text())
        assert raw["hash_repetitions"] == 1
        assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
        assert raw["unit"] == "ns" and raw["message_bytes"] == 56
    return result

trial.run = kem_run
if __name__ == "__main__":
    if sys.argv[1] == "setup":
        trial.setup()
        trial.save(trial.LANE / "kem-coordinator-freeze.json", {
            "coordinator": str(Path(__file__)),
            "sha256": trial.sha(__file__),
            "parent_coordinator": str(Path(trial.__file__)),
            "parent_sha256": trial.sha(trial.__file__),
            "adaptation": "KEM uses one protocol execution per sample; hash repetitions are 1."
        })
    else:
        assert sys.argv[1] == "cohort"
        frozen = json.loads((trial.LANE / "kem-coordinator-freeze.json").read_text())
        assert trial.sha(__file__) == frozen["sha256"]
        assert trial.sha(trial.__file__) == frozen["parent_sha256"]
        trial.cohort()
