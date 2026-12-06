"""Fresh Scloud fused Keccak cohort against the actual submitted predecessor."""
import importlib.util
import json
import shutil
import statistics
import subprocess
import sys
from pathlib import Path
from next_pair import H,R,C,PY,budget,run,save,sha

L=C/"focus-scloud-fused-r127"
D=C.parent/"scloud-fused-release"
B=Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")
PARAMETERS=tuple(f"Scloudplus-{n}-{mode}-packed10" for n in (128,192,256,384,512) for mode in ("AES","SHAKE"))

def module(p,side):
    return (B if side=="reference" else L/side/p/"build/modules")/"kem-35/lib"/("lib"+p+".so")

def native(directory,tag,argv):
    argv=list(map(str,argv))
    save(directory/(tag+".command.json"),dict(argv=argv,cwd=str(directory),native_limit=4))
    with (directory/(tag+".log")).open("x") as log:
        result=budget.native_run(argv,cwd=directory,stdout=log,stderr=subprocess.STDOUT)
    save(directory/(tag+".exit.json"),dict(exit=result.returncode))
    assert result.returncode==0,str(directory/(tag+".log"))
    print("SCLOUD NATIVE PASS",tag,flush=True)

def setup():
    L.mkdir()
    for rel in ("hash_asm.c","asm/keccak.S","matrix_asm.c","implementation.json"):
        assert sha(R/"vendor/ngcc-opt-aarch64/kem-35"/rel)==sha(D/"original-overlay"/rel),rel
    for side in ("current","candidate"):
        root=L/side/"project";root.mkdir(parents=True)
        for name in ("tools","metadata"):
            shutil.copytree(R/name,root/name,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        shutil.copytree(R/"vendor/ngcc-opt-aarch64/kem-35",root/"vendor/ngcc-opt-aarch64/kem-35")
    for name,dest in (("hash_asm.c","hash_asm.c"),("keccak.S","asm/keccak.S")):
        shutil.copy2(D/"fused-draft"/name,L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35"/dest)
    primitive=L/"primitive";primitive.mkdir()
    for name in ("keccak.S","test_stream.py","test_permutation.py"):
        shutil.copy2(D/"fused-draft"/name,primitive/name)
    shutil.copy2(C/"feilian512-breadth-r23/timing-runner",L/"timing-runner")
    shutil.copy2(C/"feilian512-breadth-r23/runner-freeze.json",L/"runner-freeze.json")
    shutil.copy2(H.parent/"breadth-r03/parent_kem_api.py",L/"parent_kem_api.py")
    shutil.copy2(R/"benchmarks/ngcc-opt-aarch64/comparison.csv",L/"previous-comparison.csv")
    save(L/"freeze.json",dict(parameters=PARAMETERS,helper_sha256=sha(__file__),
         sources={str(f.relative_to(L)):sha(f) for side in ("current","candidate")
                  for f in (L/side/"project").rglob("*") if f.is_file() and not f.is_symlink()},
         verifier_sha256=sha(L/"parent_kem_api.py"),
         draft_sha256={name:sha(D/"fused-draft"/name) for name in ("keccak.S","hash_asm.c")}))
    print("SCLOUD FUSED COHORT FROZEN",flush=True)

def frozen():
    rec=json.loads((L/"freeze.json").read_text())
    assert sha(__file__)==rec["helper_sha256"]
    for rel,digest in rec["sources"].items():assert sha(L/rel)==digest,rel
    assert sha(L/"parent_kem_api.py")==rec["verifier_sha256"]
    assert sha(L/"timing-runner")==json.loads((L/"runner-freeze.json").read_text())["sha256"]

def build(p,side):
    root=L/side/"project"
    sys.path.insert(0,str(root/"tools"))
    spec=importlib.util.spec_from_file_location("scloud_focus_"+side,root/"tools/arm_optimization.py")
    arm=importlib.util.module_from_spec(spec);spec.loader.exec_module(arm)
    arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
    base=L/side/p
    arm.build("kem-35",[p],base/"work",base/"build",jobs=1)
    print("SCLOUD BUILD PASS",p,side,flush=True)

def verify(p):
    work=L/p;work.mkdir()
    for side in ("reference","current"):
        native(work,"full-api-"+side,[PY,"-B",L/"parent_kem_api.py",module(p,side),
               module(p,"candidate"),work/("full-api-"+side+".json")])
    # Run complete submitted KATs for all three libraries before sampling.
    sys.path.insert(0,str(R/"tools"))
    from benchmark_arm_optimization import kat_command
    kats=[]
    for side in ("reference","current","candidate"):
        out=work/("kat-"+side);out.mkdir()
        rec=kat_command(out/"recipe","kem-35",p,module(p,side),L/"ngcc_kat",out)
        assert rec["status"]=="pass",rec
        save(work/("kat-"+side+".json"),rec)
        kats.append(rec["generated_sha256"])
        print("SCLOUD FULL KAT PASS",p,side,flush=True)
    assert all(v==kats[0] for v in kats)
    arrays={clock:{s:[] for s in ("reference","current","candidate")} for clock in ("wall","cpu")}
    digests={};fingerprints=[]
    for batch,order in enumerate((("reference","current","candidate"),("candidate","reference","current"),("current","candidate","reference"))):
        for side in order:
            tag=f"formal-{side}-{batch}";path=work/(tag+".json")
            run(work,tag,[L/"timing-runner","speed-cpu",module(p,side),"30",path,"56","1"])
            raw=json.loads(path.read_text())
            assert raw["id"]=="kem-35" and raw["instance"]==p
            assert raw["validation"]=="pass" and raw["complete"]
            assert raw["samples"]==30 and raw["worker_threads"]==1 and raw["hash_repetitions"]==1
            assert raw["seed_schedule"]=="original-48-byte-sample-index-v1" and raw["unit"]=="ns"
            assert raw["actual_backend"]==("Reference_Implementation" if side=="reference" else "AArch64_Assembly")
            fingerprints.append(raw["public_case_fnv1a64"]);assert all(f==fingerprints[0] for f in fingerprints)
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(raw[key])==30
                for row in raw[key]:
                    assert set(row)=={"keygen","encaps","decaps"} and all(v>0 for v in row.values())
                    arrays[clock][side].append(sum(row.values()))
            digests[tag]=sha(path)
    accept=True;result={}
    for clock,sides in arrays.items():
        st={s:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for s,v in sides.items()}
        reductions={s:{m:100*(1-st["candidate"][m]/st[s][m]) for m in ("mean_ns","median_ns")} for s in ("reference","current")}
        accept &= all(v>=1 if clock=="wall" else v>0 for row in reductions.values() for v in row.values())
        result[clock]=dict(statistics=st,reductions_percent=reductions)
    save(work/"timing-review.json",dict(status="PASS",decision="PROMOTE" if accept else "HOLD",
         statistics=result,raw_sha256=digests,publication_pending=True))
    print("SCLOUD FOCUS TIMING",p,"PROMOTE" if accept else "HOLD",result["wall"]["reductions_percent"],flush=True)

def cohort():
    frozen()
    for name in ("test_stream.py","test_permutation.py"):
        native(L/"primitive",name,[PY,"-B",L/"primitive"/name])
    api=R/"vendor/ngcc/api"
    run(L,"compile-kat",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",L/"ngcc_kat"])
    for p in PARAMETERS:
        for side in ("current","candidate"):build(p,side)
        verify(p)
    frozen()
    save(L/"completed.json",dict(status="PASS",publication_pending=True,
         decisions={p:json.loads((L/p/"timing-review.json").read_text())["decision"] for p in PARAMETERS}))

if __name__=="__main__":{"setup":setup,"cohort":cohort}[sys.argv[1]]()
