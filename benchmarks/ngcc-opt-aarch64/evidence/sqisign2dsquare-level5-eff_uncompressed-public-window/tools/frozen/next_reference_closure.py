"""Freeze ordinary reference compiler dependencies and verify flag parity."""
import json
from pathlib import Path
import re
import shlex
import sys
from next_pair import paths, run, sha, save

name = sys.argv[1]
identity, parameter, lane = paths(name)
root = lane / "installed/project"
receipt = json.loads((lane / "installed/cmake/ngcc-reports/build.json").read_text())
accepted = json.loads((lane / "candidate/build" / f"{identity}.build.json").read_text())
normal = {}
for old,new in (("cflags","compile_flags"),("cxxflags","cxxflags")):
    a = shlex.split(receipt[old].replace(str(root),"<PROJECT>"))
    b = shlex.split(accepted[new].replace(str(lane / "candidate/project"),"<PROJECT>"))
    if old=="cflags":
        assert b.count("-march=armv8.4-a+crypto+sha3")==1
        b.remove("-march=armv8.4-a+crypto+sha3")
    assert sorted(a)==sorted(b)
    normal[new]=a
cwd = lane / "installed/cmake/ngcc-work" / identity
run(lane,"reference-dry",["make","-n","-B","-j1",f"lib/lib{parameter}.so",
    "CC=clang","CXX=clang++","NGCC_CFLAGS="+receipt["cflags"],"NGCC_CXXFLAGS="+receipt["cxxflags"],
    "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
    "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"],cwd)
dependencies = {}
index = 0
for line in (lane / "reference-dry.log").read_text().splitlines():
    if not line.startswith("clang ") or " -c " not in line: continue
    args = shlex.split(line)
    args.remove("-c")
    i = args.index("-o")
    del args[i:i+2]
    tag = f"dependency-reference-{index}"
    run(lane,tag,[*args,"-M","-MT","proof"],cwd)
    text = (lane / (tag+".log")).read_text().replace("\\\n","")
    for rule in re.split(r"(?:^|\n)[^\n:]+:\s*",text)[1:]:
        for item in shlex.split(rule):
            p = Path(item)
            p = (p if p.is_absolute() else cwd / p).resolve()
            if p.is_file(): dependencies[str(p)]=sha(p)
    index+=1
assert index>0 and dependencies
save(lane / "reference-dependency-closure.json", dependencies)
save(lane / "reference-flags-parity.json",dict(status="PASS",normalized_flags=normal,
    removed_candidate_target_flag="-march=armv8.4-a+crypto+sha3",
    description="Ordinary O2 reference and assembly C flags equal after target flag/path normalization."))
print(json.dumps(dict(name=name,status="PASS",reference_files=len(dependencies))))
