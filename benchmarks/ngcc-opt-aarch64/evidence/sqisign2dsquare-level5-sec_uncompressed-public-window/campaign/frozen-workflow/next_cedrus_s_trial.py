"""Run each s profile through measurement, publication and workspace verification."""
import json
import subprocess
import sys
from next_pair import H,PY,paths

for name in sys.argv[1:]:
    assert name in ("cedrus160s","cedrus256s","cedrus384f","cedrus384s")
    for script,args in (
        ("next_cedrus_stage.py",[name]),
        ("next_cedrus_verify.py",["prepare",name]),
        ("next_cedrus_measure.py",[name])):
        subprocess.run([PY,"-B",H/script,*args],check=True)
    _,_,lane=paths(name)
    if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
        subprocess.run([PY,"-B",H/"next_publish.py",name],check=True)
        subprocess.run([PY,"-B",H/"next_cedrus_main.py",name],check=True)
    print("S PROFILE FINISHED",name,flush=True)
