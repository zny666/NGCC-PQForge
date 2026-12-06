"""Verify the integrated main build against the immutable accepted candidate."""
import json
from pathlib import Path
import next_focus_compass_gates as g
from next_pair import R,save,sha
import sys
sys.path.insert(0,str(R/"tools"))

def normalized(closure,root,snapshot):
    result={}
    for path,value in closure.items():
        path=Path(path)
        for base,label in ((R/"vendor/ngcc","REFERENCE"),(Path(snapshot),"SNAPSHOT"),(root,"PROJECT")):
            if path.is_relative_to(base):
                key=label+"/"+str(path.relative_to(base));break
        else:key=str(path)
        assert key not in result or result[key]==value
        result[key]=value
    return result

def main():
    assert json.loads((g.G/"completed.json").read_text())["status"]=="PASS"
    assert sha(R/"vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h")==sha(
        g.t.LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h")
    for p in g.t.PARAMETERS:
        g.build(R,p,"main");g.verify(p,"main")
        expected=json.loads((g.G/p/"gates.json").read_text())
        assert g.kat(p,"main")==expected["full_kat_sha256"]
        closure=g.closure(p,"main")
        a=json.loads((g.t.LANE/"candidate"/p/"build/kem-11.build.json").read_text())
        b=json.loads((g.G/"main"/p/"build/kem-11.build.json").read_text())
        differences={rel:dict(candidate=a["inputs_sha256"].get(rel),main=b["inputs_sha256"].get(rel))
            for rel in set(a["inputs_sha256"])|set(b["inputs_sha256"])
            if a["inputs_sha256"].get(rel)!=b["inputs_sha256"].get(rel)}
        allowed={"vendor/ngcc-opt-aarch64/kem-11/tests/verify.py",
                 "vendor/ngcc-opt-aarch64/kem-11/tests/stream_matrix4_check.c"}
        assert set(differences)<=allowed,differences
        assert normalized(expected["closures"]["candidate"],g.t.LANE/"candidate/project",a["source_snapshot"])==normalized(
            closure,R,b["source_snapshot"])
        for key in ("compile_flags","cxxflags","assembly_flags"):
            assert a[key].replace(str(g.t.LANE/"candidate/project"),"<PROJECT>")==b[key].replace(str(R),"<PROJECT>")
        expected["closures"]["main"]=closure
        expected["modules"]["main"]=sha(g.module(p,"main"))
        expected["actual_main_verified"]=True
        expected["uncompiled_source_differences"]=differences
        save(g.G/p/"main-gates.json",expected)
        print("COMPASS ACTUAL MAIN VERIFIED",p,flush=True)
    save(g.G/"main-completed.json",dict(status="PASS",parameters=g.t.PARAMETERS,publication_pending=True))

if __name__=="__main__":main()
