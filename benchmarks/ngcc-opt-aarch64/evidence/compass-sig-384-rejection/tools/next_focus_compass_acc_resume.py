"""Fresh signature matrix trial; preserve original public call dispatch."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_compass_acc_trial as trial
from next_pair import C,H,R,save,sha
from next_small_hash_trial import HashTrial
OLD=trial.T
T=HashTrial(OLD.identity,OLD.parameters,C/"focus-compass-accumulate-r139",OLD.runner_lane,__file__)
trial.T=T
trial.original.T=T
def setup():
    OLD.frozen()
    T.lane.mkdir()
    for side in ("current","candidate"):shutil.copytree(OLD.lane/side/"project",T.lane/side/"project",symlinks=True)
    overlay=T.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    text=(overlay/"polyvec_reference.inc").read_text()
    a=text.index("void polyvecl_pointwise_acc_montgomery(")
    b=text.index("\n/*************************************************",a)
    replacement='''extern void pqf_compass_accumulate(int32_t *, const int32_t *, const int32_t *,
    unsigned long, unsigned long, uint32_t, uint32_t);
void polyvecl_pointwise_acc_montgomery(poly *w, const polyvecl *u, const polyvecl *v)
{
    pqf_compass_accumulate(w->coeffs, u->vec[0].coeffs, v->vec[0].coeffs, N, L, Q, QINV);
}
'''
    (overlay/"polyvec_asm.c").write_text('#include "reduce.h"\n'+text[:a]+replacement+text[b:])
    for name in ("timing-runner","runner-freeze.json","previous-comparison.csv"):shutil.copy2(OLD.lane/name,T.lane/name)
    rec=json.loads((OLD.lane/"frozen-inputs.json").read_text())
    rec["sources"]={str(p.relative_to(T.lane)):sha(p) for side in ("current","candidate") for p in (T.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()}
    rec["helpers"][str(Path(__file__))]=sha(__file__)
    save(T.lane/"frozen-inputs.json",rec)
    save(T.lane/"predecessor-failure.json",dict(lane=str(OLD.lane),frozen_sha256=sha(OLD.lane/"frozen-inputs.json"),
        reason="Renaming the reference accumulation changed internal matrix dispatch and lacked a forward declaration. Fresh trial replaces only the target body and keeps every public call using the optimized symbol."))
    print("COMPASS MATRIX DISPATCH REPAIRED IN FRESH TRIAL",flush=True)
if __name__=="__main__":{"setup":setup,"cohort":trial.original.cohort}[sys.argv[1]]()
