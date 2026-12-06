"""Fully validate and time a single-profile fused SHAKE extension."""
import json
import subprocess
import sys
from next_pair import H,PY,paths,reference,candidate,formal,run
from next_phoenix_verify import prepare,check
from next_review import review,closure
from next_publish import publish

name=sys.argv[1]
_,_,lane=paths(name)
assert lane.name.endswith("r43")
subprocess.run([PY,"-B",H/"next_setup_phoenix_extension.py",name],check=True)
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
    subprocess.run([PY,"-B",H/"next_phoenix_main.py",name],check=True)
print("PHOENIX EXTENSION FINISHED",name,flush=True)
