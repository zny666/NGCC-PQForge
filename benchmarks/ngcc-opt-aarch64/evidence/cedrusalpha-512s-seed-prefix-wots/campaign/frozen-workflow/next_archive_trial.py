"""Freeze trial workflow after a rejected or HOLD campaign."""
import shutil
import sys
from next_pair import H,paths,sha,save
name=sys.argv[1]
_,_,lane=paths(name)
dest=lane/"workflow"
dest.mkdir()
for p in H.glob("next_*.py"): shutil.copy2(p,dest/p.name)
save(lane/"workflow-sha256.json",{p.name:sha(p) for p in dest.iterdir() if p.is_file()})
print("ARCHIVED",name,str(lane),flush=True)
