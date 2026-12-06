"""Prepare and build the next isolated CEDRUS profile under the shared budget."""
import subprocess
import sys
from next_pair import H, PY, paths, reference, candidate

name=sys.argv[1]
subprocess.run([PY,"-B",H/"next_setup_cedrus.py",name],check=True)
reference(name)
candidate(name)
candidate(name,current=True)
print("CEDRUS BUILT",name,flush=True)
