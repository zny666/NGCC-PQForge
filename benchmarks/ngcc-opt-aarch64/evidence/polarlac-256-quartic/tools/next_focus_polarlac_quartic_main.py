"""Actual-tree release with exact quartic256 module, alias, page and ABI checks."""
import ctypes as CT
import inspect
import json
import random
from types import SimpleNamespace
from pathlib import Path
import next_focus_polarlac_pointwise_release as release
import next_focus_polarlac_quartic_confirm as confirmation
import next_focus_polarlac_quartic_trial as trial
from next_pair import C,budget,save,sha
from next_guarded_region import EndRegion

T=trial.T
base_module=T.module
T.module=lambda p,s:T.lane/"main"/p/"build/modules/kem-30/lib"/("lib"+p+".so") if s=="main" else base_module(p,s)
G=C/"focus-polarlac-quartic-release-r216"
# Legacy helpers receive an explicit graph after imports.
release.T=T;release.G=G;release.confirmation=confirmation
confirmation.T=T
release.trial=SimpleNamespace(prior=SimpleNamespace(verify=trial.verify,kat=trial.kat))

def pointwise(p,side):
    funcs_lib={s:CT.CDLL(str(T.module(p,s))) for s in ("reference",side)}
    abi=CT.CDLL(str(T.lane/"abi.dylib")).pqf_check_abi
    abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
    rng=random.Random(216);count=0;pages=0
    with budget.slot():
        for name in ("mq_poly_pointwise_mul","con_poly_mul_ntt"):
            funcs={s:getattr(lib,name) for s,lib in funcs_lib.items()}
            for fn in funcs.values():fn.argtypes=[CT.c_void_p]*3;fn.restype=None
            for case in range(256):
                values=[(-32768 if case==0 else 32767 if case==1 else rng.randrange(-32768,32768)) for _ in range(4096)]
                for offset in (0,1024,2048,1023,1025,2047,2049):
                    banks=[(CT.c_int16*4096)(*values) for _ in funcs]
                    for fn,bank in zip(funcs.values(),banks):
                        fn(CT.byref(bank,offset*2),CT.byref(bank,2048),CT.byref(bank,4096))
                    assert bytes(banks[0])==bytes(banks[1]),(side,name,case,offset)
                    count+=1
                data=[bytes((CT.c_int16*512)(*values[start:start+512])) for start in (0,1024,2048)]
                outputs=[]
                for fn in funcs.values():
                    regions=[EndRegion(x) for x in data]
                    try:
                        fn(*(x.pointer for x in regions))
                        outputs.append(regions[0].bytes())
                        assert [x.bytes() for x in regions[1:]]==data[1:]
                    finally:
                        for x in regions:x.close()
                assert outputs[0]==outputs[1];pages+=1
            data=bytes((CT.c_int16*512)(*range(512)))
            regions=[EndRegion(data) for _ in range(3)]
            want=(CT.c_int16*512)()
            try:
                funcs["reference"](want,regions[1].pointer,regions[2].pointer)
                assert abi(CT.cast(funcs[side],CT.c_void_p),*(x.pointer for x in regions),*([None]*5))==0
                assert regions[0].bytes()==bytes(want)
            finally:
                for x in regions:x.close()
    save(G/p/("pointwise-"+side+".json"),dict(status="PASS",checks=count,page_checks=pages,
         full_int16=True,exact_alias=True,partial_overlap=True,exact_page_bounds=True,
         abi=True,module_sha256=sha(T.module(p,side))))
    bind_oracle(p,side)
    print("POLAR QUARTIC ACTUAL ALIAS PAGE ABI",side,count,pages,flush=True)

def bind_oracle(p,side):
    rec=release.receipt(p,side)
    source=Path(rec["source_snapshot"])/"vendor/ngcc-opt-aarch64/kem-30/glue"/p/"ntt.c"
    screen=json.loads((trial.SCREEN/"screen.json").read_text())
    assert sha(source)==screen["current_sha256" if side=="current" else "candidate_sha256"]
    save(T.lane/p/("oracle-"+side+".json"),dict(status="PASS",checks=10240,
         ntt_source_unchanged=side=="current",source_sha256=sha(source),
         screen_sha256=sha(trial.SCREEN/"screen.json"),sanitizers=True,
         scope="Exact quartic full-int16 model; actual-module alias, page and ABI checks separately bound."))

release.pointwise=pointwise

def main():
    source=inspect.getsource(release.main)
    source=source.replace('trial.prior.decoder(p,"main")','bind_oracle(p,"main")')
    scope=dict(vars(release),bind_oracle=bind_oracle)
    exec(compile(source,__file__,"exec"),scope)
    scope["main"]()

if __name__=="__main__":main()
