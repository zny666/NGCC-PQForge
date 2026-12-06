"""Accept N64 caching only after exact original main and raw provenance."""
import json
import os
import subprocess
import sys

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish") and name in ("cedrus512f", "cedrus512s")
os.environ["PQF_CEDRUS512_ROUND"] = "r72" if name == "cedrus512f" else "r73"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

identity, _, lane = paths(name)
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_cedrus_n64_cached_words.py", name], check=True)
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
print("CEDRUS N64 CACHED WORDS PHASE FINISHED", phase, name, flush=True)
