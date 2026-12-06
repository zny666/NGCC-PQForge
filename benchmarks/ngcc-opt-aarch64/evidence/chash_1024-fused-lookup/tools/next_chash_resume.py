"""Resume only the unstarted 1024 parameter; retain frozen original workflow."""
from next_pair import H,save,sha
from next_chash_fused_trial import TRIAL,PARAMETERS,extra
from next_chash_model import digest
from next_hash_trial_verify import verify,kat
import json
import shutil
from pathlib import Path


def main():
    t=TRIAL;t.frozen();recovery=t.lane/"directory-resume-01";recovery.mkdir()
    shutil.copy2(H/"next_chash_fused_trial.py",recovery/"original-frozen-coordinator.py")
    save(recovery/"failure.json",dict(
        error="FileExistsError: prior archive pre-created the 1024 work directory before strict mkdir.",
        completed_parameter="CHash_512",remaining_parameter="CHash_1024",
        original_helper_sha256=sha(H/"next_chash_fused_trial.py")))
    save(t.lane/"resume-helper-freeze.json",{str(Path(__file__).resolve()):sha(__file__)})
    complete=json.loads((t.lane/"CHash_512/parameter-completed.json").read_text())
    assert complete["status"]=="PASS" and complete["decision"]=="PROMOTE"
    p="CHash_1024";width=1024
    (t.lane/p).mkdir(exist_ok=True)
    t.build(p,"current");t.build(p,"candidate");extra(t,p,"candidate")
    full=lambda msg,bits:digest(msg,bits,width)
    fingerprints=verify(t,p,full,width,736)
    for side in ("reference","current","candidate"):kat(t,p,side)
    promote=t.timing(p,fingerprints)
    if promote:
        t.build(p,"parent");extra(t,p,"parent")
        assert verify(t,p,full,width,736,side="parent")==fingerprints
        kat(t,p,"parent")
    t.frozen()
    save(t.lane/p/"parameter-completed.json",dict(status="PASS",decision="PROMOTE" if promote else "HOLD",publication_pending=True))
    decisions={p:json.loads((t.lane/p/"parameter-completed.json").read_text())["decision"] for p in PARAMETERS}
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,publication_pending=True))
    save(recovery/"summary.json",dict(status="PASS",completed_parameter_reused=True,decisions=decisions))
    print("CHASH RESUMED COHORT FINISHED",json.dumps(decisions),flush=True)


if __name__=="__main__":main()
