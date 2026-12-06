"""Independent clean build, actual norm ABI/page checks and confirmation."""
import ctypes as CT
import inspect
import json
import random
import sys
import next_focus_compass_stream_gates as gate
import next_focus_compass_norm_select_trial as selected
from next_pair import C,budget,run,save,sha
from next_guarded_region import EndRegion

# Legacy imports bind shared helpers; set the entire graph last.
gate.T=selected.T
gate.L=selected.L
gate.G=C/"focus-compass-norm-gates-r212"
gate.stream.T=gate.stream.original.T=selected.T
CONFIRM=C/"focus-compass-norm-confirm-r213"
original_verify=gate.verify

def norm_api(p,side):
    path=gate.G/("checks-"+side)/p/"norm-api.json"
    if path.exists():
        assert json.loads(path.read_text())["module_sha256"]==sha(gate.module(p,side))
        return
    names={s:getattr(CT.CDLL(str(gate.module(p,s))),"pqcrystals_COMPASS_SIG128_ref_poly_chknorm") for s in ("reference",side)}
    for fn in names.values():
        fn.argtypes=[CT.c_void_p,CT.c_int32];fn.restype=CT.c_int
    abi=CT.CDLL(str(gate.G/"abi.dylib")).pqf_check_abi
    abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
    rng=random.Random(212)
    checks=0
    with budget.slot():
        for case in range(1024):
            values=([0]*256 if case==0 else
                    [(-2147483648,2147483647,-1,0,1)[case%5]]*256 if case<10 else
                    [rng.randrange(-2147483648,2147483648) for _ in range(256)])
            data=bytes((CT.c_int32*256)(*values))
            src=EndRegion(data)
            try:
                for bound in (-2147483648,-1,0,1,32768,65536,2147483647):
                    result=[fn(src.pointer,bound) for fn in names.values()]
                    assert len(set(result))==1 and src.bytes()==data
                    checks+=1
                assert abi(CT.cast(names[side],CT.c_void_p),src.pointer,CT.c_void_p(65536),*([None]*6))==0
                assert src.bytes()==data
            finally:
                src.close()
    save(path,dict(status="PASS",checks=checks,native_abi=True,exact_page_bounds=True,
         full_int32_edges=True,module_sha256=sha(gate.module(p,side))))
    print("SIG128 NORM ACTUAL ABI PAGE PASS",side,checks,flush=True)

def verify(p,side):
    fp=original_verify(p,side)
    norm_api(p,side)
    return fp

gate.verify=verify

def parent():
    gate.prepare()
    for p in gate.T.parameters:
        (gate.G/p).mkdir(exist_ok=True)
        for side in ("current","candidate"):
            verify(p,side)
    gate.parent()

def confirm():
    assert json.loads((gate.G/"parent-completed.json").read_text())["status"]=="PASS"
    CONFIRM.mkdir()
    decisions={}
    for p in gate.T.parameters:
        work=CONFIRM/p;work.mkdir()
        modules={s:gate.module(p,"parent" if s=="candidate" else s) for s in ("reference","current","candidate")}
        for batch,order in enumerate((("candidate","current","reference"),
                                     ("current","reference","candidate"),
                                     ("reference","candidate","current"))):
            for side in order:
                tag=f"formal-{side}-{batch}"
                run(work,tag,[gate.L/"timing-runner","speed-cpu",modules[side],"30",work/(tag+".json"),"56","1"])
        st,hashes,fp,decision=gate.report.recompute(work,"sign-06",p)
        assert fp==json.loads((gate.G/p/"private-acceptance.json").read_text())["fingerprints"]
        save(work/"confirmation.json",dict(status="PASS",decision=decision,statistics=st,
             raw_sha256=hashes,fingerprints=fp,modules={s:sha(m) for s,m in modules.items()}))
        decisions[p]=decision
        print("SIG128 NORM CLEAN CONFIRM",decision,
              {m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/st["wall"]["current"]["end_to_end"][m])
               for m in ("mean_us","median_us")},flush=True)
    save(CONFIRM/"completed.json",dict(status="PASS",decisions=decisions))

def main():
    rec=json.loads((CONFIRM/"completed.json").read_text())
    assert all(v=="PROMOTE" for v in rec["decisions"].values())
    code=inspect.getsource(gate.main)
    code=code.replace('("poly_stream_asm.c", "matrix_stream.h", "implementation.json")',
                      '("poly_norm_asm.c", "poly_norm_check.inc", "implementation.json")')
    scope=dict(vars(gate))
    exec(compile(code,__file__,"exec"),scope)
    scope["main"]()

if __name__=="__main__":
    {"parent":parent,"confirm":confirm,"main":main}[sys.argv[1]]()
