"""Measure one accepted N48 leaf-prefix refinement with full acceptance gates."""
import json
import fcntl
import os
import subprocess
os.environ["PQF_CEDRUS384_ROUND"]="r44"
from next_pair import H,PY,paths,reference,candidate
from next_cedrus_verify import prepare
from next_publish import publish

name="cedrus384f"
with (H.parent / "main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    subprocess.run([PY,"-B",H/"next_setup_cedrus384_prefix.py"],check=True)
reference(name)
candidate(name)
candidate(name,current=True)
prepare(name)
subprocess.run([PY,"-B",H/"next_cedrus_measure.py",name],check=True)
_,_,lane=paths(name)
if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
    publish(name)
    subprocess.run([PY,"-B",H/"next_cedrus_main.py",name],check=True)
print("CEDRUS384F PREFIX FINISHED",flush=True)
