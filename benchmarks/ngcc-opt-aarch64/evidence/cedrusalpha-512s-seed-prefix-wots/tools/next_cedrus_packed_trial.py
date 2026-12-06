"""Measure and verify the next N20 word-packing change."""
import os
import json
import subprocess
os.environ["PQF_CEDRUS160_ROUND"]="r32"
from next_pair import H,PY,paths,reference,candidate
from next_cedrus_verify import prepare
from next_publish import publish

name="cedrus160f"
_,_,lane=paths(name)
subprocess.run([PY,"-B",H/"next_setup_cedrus_packed.py"],check=True)
reference(name)
candidate(name)
candidate(name,current=True)
prepare(name)
subprocess.run([PY,"-B",H/"next_cedrus_measure.py",name],check=True)
if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
    publish(name)
    subprocess.run([PY,"-B",H/"next_cedrus_main.py",name],check=True)
print("PACKED CEDRUS FINISHED",flush=True)
