"""One profile coordinator; all native children use the shared four-slot budget."""
import sys
from next_pair import H, PY, paths, run, reference, candidate
from next_phoenix_verify import prepare

name=sys.argv[1]
# Setup owns lane creation and runs without a native worker.
import subprocess
subprocess.run([PY,"-B",H/"next_setup_phoenix.py",name],check=True)
_,_,lane=paths(name)
reference(name)
candidate(name)
candidate(name,current=True)
prepare(name)
print("R26 READY",name,flush=True)
