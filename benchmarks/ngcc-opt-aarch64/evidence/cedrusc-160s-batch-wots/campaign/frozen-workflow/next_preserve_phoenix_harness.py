"""Preserve a failed fixed-length signature assumption before harness repair."""
import shutil
import sys
from next_pair import H, paths, save, sha
_, _, lane = paths(sys.argv[1])
dest = lane/"api-harness-initial"
dest.mkdir()
shutil.copy2(H/"next_phoenix_verify.py", dest/"next_phoenix_verify.py")
for suffix in (".log",".command.json",".exit.json"):
    p = lane/("api-candidate"+suffix)
    shutil.move(str(p),str(dest/p.name))
save(dest/"manifest.json",{p.name:sha(p) for p in dest.iterdir() if p.is_file()})
print("PRESERVED",sys.argv[1],flush=True)
