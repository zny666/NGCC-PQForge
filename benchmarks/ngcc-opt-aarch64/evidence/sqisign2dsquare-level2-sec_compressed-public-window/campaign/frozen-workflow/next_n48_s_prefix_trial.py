"""Fully gate and measure a previously accepted 384s leaf-prefix change."""
import json
import fcntl
import os
import subprocess
import sys

name = sys.argv[1]
assert name in ("cedrus384s", "alpha384s")
os.environ["PQF_N48_S_ROUND"] = "r49" if name.startswith("alpha") else "r48"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

with (H.parent / "main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    subprocess.run([PY, "-B", H / "next_setup_n48_s_prefix.py", name], check=True)
reference(name)
candidate(name)
candidate(name, current=True)
prepare(name)
subprocess.run([PY, "-B", H / "next_cedrus_measure.py", name], check=True)
_, _, lane = paths(name)
if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
    publish(name)
    subprocess.run([PY, "-B", H / "next_cedrus_main.py", name], check=True)
print("N48 S PREFIX FINISHED", name, flush=True)
