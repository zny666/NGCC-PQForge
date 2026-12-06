"""Formal three-way timing, reconstructed checksums and independent rebuild."""
import sys
from next_pair import H, PY, paths, run, formal, candidate
from next_review import review, closure
from next_phoenix_verify import check
import json

name=sys.argv[1]
_,_,lane=paths(name)
formal(name)
review(name)
check(name)
check(name,"current")
run(lane,"current-provenance",[PY,"-B",H/"next_current_receipt.py",name])
run(lane,"reference-closure",[PY,"-B",H/"next_reference_closure.py",name])
if json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE":
    candidate(name,parent=True)
    check(name,"parent")
    closure(name)
run(lane,"archive-workflow",[PY,"-B",H/"next_archive_trial.py",name])
print("R26 MEASURED",name,flush=True)
