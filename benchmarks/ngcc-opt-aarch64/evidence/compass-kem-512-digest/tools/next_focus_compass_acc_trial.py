"""Full signature trial of fused column-wise Montgomery accumulation."""
import ctypes as CT
import fcntl
import json
import random
import shutil
import sys
from pathlib import Path
import next_focus_compass_sig_trial as original
from next_pair import H,R,C,budget,save,sha
from next_small_hash_trial import HashTrial
from next_focus_compass_acc_screen import oracle
from next_guarded_region import EndRegion
T=HashTrial("sign-06",tuple(f"COMPASS-SIG-{n}" for n in (128,256,384,512)),
    C/"focus-compass-accumulate-r137",original.T.runner_lane,__file__)
original.T=T
old_verify=original.verify
def setup():
    assert json.loads((C/"focus-compass-accumulate-screen-r136/screen.json").read_text())["status"]=="PASS"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        T.lane.mkdir()
        for side in ("current","candidate"):
            root=T.lane/side/"project";root.mkdir(parents=True)
            for folder in ("tools","metadata"):
                shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
            (root/"vendor").mkdir();(root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
            shutil.copytree(R/"vendor/ngcc-opt-aarch64/sign-06",root/"vendor/ngcc-opt-aarch64/sign-06")
        overlay=T.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
        ref=R/"vendor/ngcc/sign-06/Implementations/Reference_Implementation"
        text=(ref/"COMPASS-SIG-128/polyvec.c").read_text()
        assert all((ref/p/"polyvec.c").read_text()==text for p in T.parameters)
        (overlay/"polyvec_reference.inc").write_text(text)
        (overlay/"polyvec_asm.c").write_text('''#include "polyvec.h"
#undef polyvecl_pointwise_acc_montgomery
#define polyvecl_pointwise_acc_montgomery pqf_compass_reference_accumulate
#include "polyvec_reference.inc"
#undef polyvecl_pointwise_acc_montgomery
#define polyvecl_pointwise_acc_montgomery COMPASS_SIG_NAMESPACE(polyvecl_pointwise_acc_montgomery)
#include "reduce.h"
extern void pqf_compass_accumulate(int32_t *, const int32_t *, const int32_t *,
    unsigned long, unsigned long, uint32_t, uint32_t);
void polyvecl_pointwise_acc_montgomery(poly *w, const polyvecl *u, const polyvecl *v)
{
    pqf_compass_accumulate(w->coeffs, u->vec[0].coeffs, v->vec[0].coeffs, N, L, Q, QINV);
}
''')
        shutil.copy2(H/"compass_accumulate.S",overlay/"asm/accumulate.S")
        config=json.loads((overlay/"implementation.json").read_text())
        config["default"]["replace"]["polyvec.c"]="polyvec_asm.c"
        config["assembly"].append("asm/accumulate.S");save(overlay/"implementation.json",config)
        for name in ("timing-runner","runner-freeze.json"):shutil.copy2(T.runner_lane/name,T.lane/name)
        shutil.copy2(R/"benchmarks/ngcc-opt-aarch64/comparison.csv",T.lane/"previous-comparison.csv")
        helpers=[Path(__file__),H/"next_focus_compass_sig_trial.py",H/"next_pair.py",H/"next_small_hash_trial.py",
            H/"compass_accumulate.S",H/"next_focus_compass_acc_screen.py",H/"next_focus_compass_sig_screen.py",H/"next_guarded_region.py",
            H.parent/"breadth-r06/parent_signature_api.py",H.parent/"breadth-r03/parent_kem_api.py"]
        save(T.lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
            sources={str(p.relative_to(T.lane)):sha(p) for side in ("current","candidate") for p in (T.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
            helpers={str(p):sha(p) for p in helpers},baseline_libraries={p:sha(T.module(p,"reference")) for p in T.parameters}))
    print("COMPASS MATRIX ACCUMULATION FULL TRIAL FROZEN",flush=True)
def verify(p):
    level=int(p.split("-")[-1]);n=256 if level<=256 else 512
    cols={128:4,256:7,384:6,512:7}[level]
    q,qi=(2081281,2263105025) if n==256 else (8380417,58728449)
    rng=random.Random(level);checks=0
    with budget.slot():
        libs={s:CT.CDLL(str(T.module(p,s))) for s in ("reference","current","candidate")}
        funcs={s:getattr(lib,f"pqcrystals_COMPASS_SIG{level}_ref_polyvecl_pointwise_acc_montgomery") for s,lib in libs.items()}
        for fn in funcs.values():fn.argtypes=[CT.c_void_p]*3;fn.restype=None
        for case in range(64):
            a=[rng.randrange(-q,q) for _ in range(n*cols)]
            b=[rng.randrange(-q,q) for _ in range(n*cols)]
            aa,bb=bytes((CT.c_int32*(n*cols))(*a)),bytes((CT.c_int32*(n*cols))(*b))
            expected=oracle(a,b,n,cols,q,qi)
            for fn in funcs.values():
                sa,sb,out=EndRegion(aa),EndRegion(bb),EndRegion(bytes(n*4))
                try:fn(out.pointer,sa.pointer,sb.pointer);assert out.bytes()==expected and sa.bytes()==aa and sb.bytes()==bb;checks+=1
                finally:sa.close();sb.close();out.close()
    save(T.lane/p/"accumulate-integer.json",dict(status="PASS",checks=checks,module_sha256={s:sha(T.module(p,s)) for s in funcs}))
    return old_verify(p)
original.verify=verify
if __name__=="__main__":{"setup":setup,"cohort":original.cohort}[sys.argv[1]]()
