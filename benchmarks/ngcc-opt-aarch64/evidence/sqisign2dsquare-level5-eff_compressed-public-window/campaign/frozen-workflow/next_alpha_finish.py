"""Resume a built Alpha trial after preserving a harness-only interruption."""
import json
import subprocess
import sys
from next_pair import H,PY,paths,candidate,formal,run,sha,save
from next_cedrus_verify import check
from next_review import review,closure
from next_publish import publish

name=sys.argv[1]
assert name=="alpha160f"
_,_,lane=paths(name)
assert json.loads((lane/"kat-parity.json").read_text())["status"]=="PASS"
save(lane/"harness-correction.json",dict(status="CORRECTED",
    error="TypeError: incompatible types, LP_c_ubyte instance instead of c_void_p instance",
    correction="Cast Buffer pointers to c_void_p fields in LeafInfo; no algorithm source change.",
    preserved_initial_harness="api-harness-initial/next_alpha_components.py",
    initial_sha256=sha(lane/"api-harness-initial/next_alpha_components.py"),
    corrected_sha256=sha(H/"next_alpha_components.py")))
check(name,bound=False)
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
print("ALPHA RESUMED TRIAL FINISHED",name,flush=True)
