"""Clean second build, transform ABI/page checks and independent full cohort."""
import ctypes as CT
import json
import random
import next_focus_polarlac_ntt_trial as trial
from next_guarded_region import EndRegion
from next_pair import C, budget, run, save, sha

T = trial.T
L = C / "focus-polarlac-ntt-confirm-r178"

def transform(p, side):
    libs={s:CT.CDLL(str(T.module(p,s))) for s in ("reference",side)}
    abi=CT.CDLL(str(T.lane/"abi.dylib")).pqf_check_abi
    abi.argtypes=[CT.c_void_p]*9
    abi.restype=CT.c_int
    rng=random.Random(178)
    checks=0
    with budget.slot():
        for name in ("mq_poly_ntt","mq_poly_intt","con_poly_ntt","con_poly_intt"):
            funcs={s:getattr(lib,name) for s,lib in libs.items()}
            for fn in funcs.values():
                fn.argtypes=[CT.c_void_p];fn.restype=None
            for c in range(512):
                values=[-32768 if c==0 else 32767 if c==1 else rng.randrange(-32768,32768) for _ in range(1024)]
                original=bytes((CT.c_int16*1024)(*values))
                results=[]
                for fn in funcs.values():
                    out=EndRegion(original)
                    try:
                        fn(out.pointer)
                        results.append(out.bytes())
                    finally:out.close()
                assert results[0]==results[1],(p,side,name,c)
                checks+=1
            expected=(CT.c_int16*1024)(*range(1024))
            funcs["reference"](expected)
            actual=EndRegion(bytes((CT.c_int16*1024)(*range(1024))))
            try:
                assert abi(CT.cast(funcs[side],CT.c_void_p),actual.pointer,*([None]*7))==0
                assert actual.bytes()==bytes(expected)
            finally:actual.close()
    save(T.lane/p/("transform-"+side+".json"),dict(status="PASS",checks=checks,
         full_int16=True,exact_page_bounds=True,abi=True,module_sha256=sha(T.module(p,side))))
    print("POLAR NTT MODULE MODEL ABI PASS",p,side,checks,flush=True)

def main():
    rec=json.loads((T.lane/"completed.json").read_text())
    assert rec["status"]=="PASS" and set(rec["decisions"].values())=={"PROMOTE"}
    T.frozen()
    L.mkdir()
    decisions={}
    for p in T.parameters:
        T.build(p,"parent")
        fp=trial.base.prior.verify(T,p,"parent")
        trial.base.prior.kat(T,p,"parent")
        for side in ("current","candidate","parent"):transform(p,side)
        d=L/p
        d.mkdir()
        modules={s:T.module(p,"parent" if s=="candidate" else s) for s in ("reference","current","candidate")}
        for batch,order in enumerate((("candidate","current","reference"),
                                      ("current","reference","candidate"),
                                      ("reference","candidate","current"))):
            for side in order:
                tag=f"formal-{side}-{batch}"
                run(d,tag,[T.lane/"timing-runner","speed-cpu",modules[side],"30",d/(tag+".json"),"56","1"])
        st,hashes,fp2,decision=trial.recompute(d,"kem-30",p)
        assert fp==fp2
        save(d/"confirmation.json",dict(status="PASS",decision=decision,statistics=st,
             raw_sha256=hashes,fingerprints=fp,modules={s:sha(m) for s,m in modules.items()}))
        decisions[p]=decision
        print("POLAR NTT CLEAN CONFIRMATION",p,decision,
              {m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/st["wall"]["current"]["end_to_end"][m])
               for m in ("mean_us","median_us")},flush=True)
    T.frozen()
    save(L/"completed.json",dict(status="PASS",decisions=decisions))

if __name__ == "__main__":
    main()
