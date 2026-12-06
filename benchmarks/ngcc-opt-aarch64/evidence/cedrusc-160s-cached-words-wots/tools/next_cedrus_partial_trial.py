"""Verify and measure private partial-batch kernels after original acceptance."""
import os
import sys
import json
import subprocess

name=sys.argv[1]
assert name in ("cedrus160s","cedrus256s")
os.environ["PQF_CEDRUS_S_ROUND"]="r38" if name=="cedrus160s" else "r39"
from next_pair import H,PY,paths,reference,candidate
from next_cedrus_verify import prepare
from next_publish import publish

subprocess.run([PY,"-B",H/"next_setup_cedrus_partial.py",name],check=True)
reference(name)
candidate(name)
candidate(name,current=True)
prepare(name)
subprocess.run([PY,"-B",H/"next_cedrus_measure.py",name],check=True)
_,_,lane=paths(name)
if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
    publish(name)
    subprocess.run([PY,"-B",H/"next_cedrus_main.py",name],check=True)
print("PARTIAL CEDRUS FINISHED",name,flush=True)
