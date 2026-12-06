"""CEDRUS bounded component model, guarded ABI, KAT and full API replay."""
import json
import sys
from next_pair import H, R, PY, paths, libraries, run, save, sha

def check(name,side="candidate",bound=False):
    _,_,lane=paths(name)
    if not (lane/("abi-"+side+".exit.json")).exists():
        run(lane,"abi-"+side,[PY,"-B",H.parent/"run_four_native.py",PY,"-B",
            H/("next_alpha_components.py" if name.startswith("alpha") else "next_cedrus_components.py"),name,side])
    run(lane,"api-"+side+("-bound" if bound else ""),
        [PY,"-B",H.parent/"run_four_native.py",PY,"-B",
         H/"next_phoenix_verify.py","verify",name,side,str(int(bound))])

def prepare(name):
    _,_,lane=paths(name)
    run(lane,"abi-compile",["clang","-O2","-dynamiclib",
        "/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/abi8.S",
        "-o",lane/"abi.dylib"])
    api=R/"vendor/ngcc/api"
    run(lane,"kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),
        api/"ngcc_kat.c",api/"drng.c","-o",lane/"ngcc_kat"])
    for side,lib in zip(("installed","candidate"),libraries(name)):
        folder=lane/("kat-"+side)
        folder.mkdir()
        run(lane,"kat-"+side,[lane/"ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib],allowed=(0,2))
    a,b=[list((lane/("kat-"+side)).glob("KAT_*.txt")) for side in ("installed","candidate")]
    assert len(a)==len(b)==1 and a[0].name==b[0].name and a[0].read_bytes()==b[0].read_bytes()
    assert a[0].read_text().count("Count = ")==100
    save(lane/"kat-parity.json",dict(status="PASS",records_per_side=100,full_file_equal=True,
        sha256=sha(a[0]),official_vectors_checked=False))
    check(name)
    print("CEDRUS READY",name,flush=True)

if __name__=="__main__":
    action,name,*rest=sys.argv[1:]
    if action=="prepare": prepare(name)
    elif action=="bound": check(name,rest[0] if rest else "candidate",True)
