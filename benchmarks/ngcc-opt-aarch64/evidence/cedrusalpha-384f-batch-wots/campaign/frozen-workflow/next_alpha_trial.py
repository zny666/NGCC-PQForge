"""Measure one Alpha profile and publish only complete verified gains."""
import json
import subprocess
import sys
from next_pair import H,PY,paths,reference,candidate,formal,run
from next_cedrus_verify import prepare,check
from next_review import review,closure
from next_publish import publish

name=sys.argv[1]
assert name in ("alpha160f","alpha160s","alpha256s","alpha256f","alpha384f","alpha384s","alpha512f","alpha512s")
_,_,lane=paths(name)
subprocess.run([PY,"-B",H/"next_setup_alpha.py",name],check=True)
reference(name)
candidate(name)
candidate(name,current=True)
prepare(name)
formal(name)
review(name)
check(name,bound=True)
check(name,"current",True)
run(lane,"current-provenance",[PY,"-B",H/"next_current_receipt.py",name])
run(lane,"reference-closure",[PY,"-B",H/"next_reference_closure.py",name])
promote=json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE"
if promote:
    candidate(name,parent=True)
    check(name,"parent",True)
    closure(name)
run(lane,"archive-workflow",[PY,"-B",H/"next_archive_trial.py",name])
if promote:
    publish(name)
    subprocess.run([PY,"-B",H/"next_cedrus_main.py",name],check=True)
print("ALPHA TRIAL FINISHED",name,flush=True)
