"""Accept Cedrus N48 suffix caching after exact prefix main provenance."""
import json
import os
import subprocess
import sys

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish") and name in ("cedrus384f", "cedrus384s")
os.environ["PQF_CEDRUS384_ROUND" if name == "cedrus384f" else "PQF_N48_S_ROUND"] = "r70" if name == "cedrus384f" else "r71"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

identity, _, lane = paths(name)
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_cedrus_n48_cached_words.py", name], check=True)
    reference(name)
    candidate(name)
    candidate(name, current=True)
elif phase == "validate":
    assert (lane / "current/build" / (identity + ".build.json")).exists()
    prepare(name)
    subprocess.run([PY, "-B", H / "next_cedrus_measure.py", name], check=True)
else:
    assert (lane / "workflow-sha256.json").exists()
    if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
        publish(name)
        subprocess.run([PY, "-B", H / "next_cedrus_main.py", name], check=True)
print("CEDRUS N48 CACHED WORDS PHASE FINISHED", phase, name, flush=True)
