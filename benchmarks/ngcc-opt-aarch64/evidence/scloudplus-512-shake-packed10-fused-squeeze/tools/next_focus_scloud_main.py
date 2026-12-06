"""Install eight gated Scloud profiles and verify their actual main builds."""
import fcntl
import json
import shutil
import sys
from pathlib import Path
import next_focus_scloud_gates as g
from next_pair import H,R,save,sha
sys.path.insert(0,str(R/"tools"))
from verify_scloud_fused_evidence import recompute

def normalized(closure,root,snapshot):
    work=Path(snapshot).parents[2]/"work"
    result={}
    for path,value in closure.items():
        p=Path(path)
        for base,label in ((work,"WORK"),(R/"vendor/ngcc","REFERENCE"),(root,"PROJECT"),(Path(snapshot),"SNAPSHOT")):
            if p.is_relative_to(base):key=label+"/"+str(p.relative_to(base));break
        else:key=str(p)
        assert key not in result or result[key]==value
        result[key]=value
    return result

def main():
    assert json.loads((g.G/"completed.json").read_text())["status"]=="PASS"
    source=g.final.L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35"
    control=g.final.L/"current/project/vendor/ngcc-opt-aarch64/kem-35"
    dest=R/"vendor/ngcc-opt-aarch64/kem-35"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        for p in g.final.PARAMETERS:
            st,hashes,fp,decision=recompute(g.final.L/p,"kem-35",p)
            assert decision=="PROMOTE"
        # Existing predecessor remains immutable outside the selective config.
        for file in control.rglob("*"):
            if file.is_file():assert sha(dest/file.relative_to(control))==sha(file),str(file)
        for rel in ("hash_fused.c","asm/keccak_fused.S","implementation.json"):
            shutil.copy2(source/rel,dest/rel)
        try:
            for p in g.final.PARAMETERS:
                g.build(p,"main",R)
                replay=g.replay(p,"main");g.bridge(p,"main")
                values=[g.kat(p,s)["generated_sha256"] for s in ("reference","current","candidate","parent","main")]
                assert all(v==values[0] for v in values)
                main_closure=g.closure(p,"main")
                a=json.loads((g.final.L/"candidate"/p/"build/kem-35.build.json").read_text())
                b=json.loads((g.G/"main"/p/"build/kem-35.build.json").read_text())
                assert a["inputs_sha256"]==b["inputs_sha256"]
                ca=json.loads((g.G/p/"dependencies-candidate.json").read_text())
                assert normalized(ca,g.final.L/"candidate/project",a["source_snapshot"])==normalized(main_closure,R,b["source_snapshot"])
                for key in ("compile_flags","cxxflags","assembly_flags"):
                    assert a[key].replace(str(g.final.L/"candidate/project"),"<PROJECT>")==b[key].replace(str(R),"<PROJECT>")
                st,hashes,fp,decision=recompute(g.final.L/p,"kem-35",p)
                assert replay["fingerprints"]==fp
                acc=json.loads((g.G/p/"private-acceptance.json").read_text())
                acc.update(actual_main_verified=True,statistics=st,raw_sha256=hashes,fingerprints=fp,
                    modules={s:sha(g.module(p,s)) for s in ("reference","current","candidate","parent","main")},
                    closures={s:json.loads((g.G/p/("dependencies-"+s+".json")).read_text()) for s in ("reference","current","candidate","parent","main")},
                    full_kat_sha256=values[0])
                save(g.G/p/"main-acceptance.json",acc)
                print("SCLOUD ACTUAL MAIN VERIFIED",p,flush=True)
        except Exception:
            shutil.copy2(control/"implementation.json",dest/"implementation.json")
            save(g.G/"main-rollback.json",dict(status="RESTORED_PREDECESSOR_CONFIG",source_sha256=sha(dest/"implementation.json")))
            raise
        save(g.G/"main-completed.json",dict(status="PASS",parameters=g.final.PARAMETERS))
if __name__=="__main__":main()
