"""Actually rebuild one published profile and attach full API proof."""
import sys
from next_pair import H,PY,paths,candidate,run
from next_phoenix_verify import check

name=sys.argv[1]
_,_,lane=paths(name)
candidate(name,main=True)
check(name,"main")
run(lane,"main-receipt",[PY,"-B",H/"next_main_receipt.py",name])
run(lane,"prior-raw-preservation",[PY,"-B",H/"next_previous_evidence.py",name])
print("PHOENIX WORKSPACE VERIFIED",name,flush=True)
