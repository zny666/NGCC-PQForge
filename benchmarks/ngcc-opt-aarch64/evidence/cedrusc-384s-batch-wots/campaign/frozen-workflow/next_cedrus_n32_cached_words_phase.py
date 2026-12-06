"""Gate N32 Cedrus cached-word preparation, acceptance and publication."""
import json
import os
import subprocess
import sys

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish") and name in ("cedrus256f", "cedrus256s")
os.environ["PQF_CEDRUS256_ROUND" if name=="cedrus256f" else "PQF_CEDRUS_S_ROUND"] = "r66" if name=="cedrus256f" else "r67"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

identity, _, lane = paths(name)
if phase=="build":
    subprocess.run([PY, "-B", H/"next_setup_cedrus_s_cached_words.py", name], check=True)
    reference(name)
    candidate(name)
    candidate(name, current=True)
elif phase=="validate":
    assert (lane/"current/build"/(identity+".build.json")).exists()
    prepare(name)
    subprocess.run([PY, "-B", H/"next_cedrus_measure.py", name], check=True)
else:
    assert (lane/"workflow-sha256.json").exists()
    if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
        publish(name)
        subprocess.run([PY, "-B", H/"next_cedrus_main.py", name], check=True)
print("CEDRUS N32 CACHED WORDS PHASE FINISHED", phase, name, flush=True)
