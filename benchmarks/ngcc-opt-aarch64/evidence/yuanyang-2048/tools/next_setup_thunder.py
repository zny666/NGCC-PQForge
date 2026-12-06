"""Stage one XOF parameter from its actual X86 reference, preserving all else."""
import json
from pathlib import Path
import re
import shutil
import sys
from next_pair import R, paths, sha, save

name = sys.argv[1]
identity,parameter,lane = paths(name)
assert name.startswith("thunderxof")
repair = len(sys.argv)>2 and sys.argv[2]=="normalize"
if not repair:
    lane.mkdir()
for side in ("installed","candidate"):
    if repair: break
    root = lane / side / "project"
    root.mkdir(parents=True)
    for folder in ("tools","src","include","cmake","tests","metadata"):
        shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    shutil.copy2(R/"CMakeLists.txt",root/"CMakeLists.txt")
    (root/"vendor").mkdir()
    (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
    base = root/"vendor/ngcc-opt-aarch64"/identity
    base.parent.mkdir()
    shutil.copytree(R/"vendor/ngcc-opt-aarch64"/identity,base)
base = lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity
reference = R/"vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation"/parameter
text = (reference/"CryptHash_AlgorithmInstance.c").read_bytes()
rot = re.search(rb"pho_rotc\[25\]\s*=\s*\{(.*?)\};",text,re.S)[1]
rot = re.sub(rb"//[^\n]*",b"",rot)
assert list(map(int,re.findall(rb"\b\d+\b",rot)))==[45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43]
pattern = rb"void pho_step\(u64 state\[25\]\)\s*\{.*?\n\}"
text,count = re.subn(pattern,b"void pho_step(u64 state[25]);",text,flags=re.S)
assert count==1
dest = base/"glue"/parameter
dest.mkdir(exist_ok=repair)
# Mixed legacy comment encoding is normalized; C tokens remain ASCII unchanged.
(dest/"CryptHash_AlgorithmInstance.c").write_text(text.decode("latin1"))
shutil.copy2(reference/"CryptHash_AlgorithmInstance.h",dest/"CryptHash_AlgorithmInstance.h")
config = json.loads((base/"implementation.json").read_text())
if not repair:
    assert parameter not in config["parameters"]
    config["parameters"].append(parameter)
config["overrides"][parameter]={"replace":{"CryptHash_AlgorithmInstance.c":f"glue/{parameter}/CryptHash_AlgorithmInstance.c"}}
save(base/"implementation.json",config)
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"frozen-inputs.json",{"reference_receipt":sha(R/"vendor/ngcc/upstream.json"),
    "reference_root":str(R/"vendor/ngcc"),"sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate") for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    "note":"Only pho_step C definition replaced with declaration for accepted asm/pho.S; actual X86 XOF padding and squeeze code unchanged."})
print(json.dumps(dict(name=name,status="STAGED",lane=str(lane))))
