"""Run one r28 theta profile with three-way timing and independent rebuild."""
import json
import os
import subprocess
import sys
os.environ["PQF_PHOENIX_ROUND"]="r28"
from next_pair import H,PY,paths,reference,candidate,formal,run
from next_phoenix_verify import prepare,check
from next_review import review,closure

name=sys.argv[1]
_,_,lane=paths(name)
subprocess.run([PY,"-B",H/"next_setup_phoenix_theta.py",name],check=True)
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
if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
    candidate(name,parent=True)
    check(name,"parent",True)
    closure(name)
run(lane,"archive-workflow",[PY,"-B",H/"next_archive_trial.py",name])
print("THETA MEASURED",name,flush=True)
