"""Correct a model-only 1024 sigma transcription before any model measurements."""
from next_pair import H,budget,save,sha
import next_duet_trial as trial
import next_duet_model as model
import json
import shutil

model.SIGMA[1024]=(8,2,11,0,5,9,3,10,1,7,4,6)
model.digest.cache_clear()

def freeze():
    t=trial.TRIAL;t.frozen();dest=t.lane/"model-correction-01";dest.mkdir()
    save(dest/"reason.json",dict(reason="1024 sigma transcription corrected before public model/API verification; original frozen helper retained.",corrected_sigma=model.SIGMA[1024],original_model_sha256=sha(H/"next_duet_model.py"),stopped_command="sjyazjywtr"))
    shutil.copy2(__file__,dest/"next_duet_resume.py")
    save(t.lane/"model-correction-freeze.json",{str(H/"next_duet_resume.py"):sha(__file__)})

def check():
    for p,v in json.loads((trial.TRIAL.lane/"model-correction-freeze.json").read_text()).items():assert sha(p)==v
    trial.TRIAL.frozen()

def cohort():
    t=trial.TRIAL;check();decisions={}
    for p in trial.PARAMETERS:
        work=t.lane/p;work.mkdir(exist_ok=True)
        for side in ("current","candidate"):
            base=t.lane/side/p
            if base.exists():
                assert not (base/"build"/(t.identity+".build.json")).exists()
                shutil.move(str(base),str(t.lane/"model-correction-01"/(side+"-"+p+"-interrupted")))
            t.build(p,side)
        fp=trial.full(t,p);trial.extra(t,p,"candidate")
        for side in ("reference","current","candidate"):trial.kat(t,p,side)
        promote=t.timing(p,fp) if p=="Duet-512" else False
        decisions[p]="PROMOTE" if promote else "UNCHANGED" if p!="Duet-512" else "HOLD"
        if promote or p!="Duet-512":
            t.build(p,"parent");assert trial.full(t,p,"parent")==fp
            trial.extra(t,p,"parent");trial.kat(t,p,"parent")
        save(work/"parameter-completed.json",dict(status="PASS",decision=decisions[p],publication_pending=True))
    check();save(t.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,publication_pending=True))
    print("DUET CORRECTED COHORT FINISHED",json.dumps(decisions),flush=True)

if __name__=="__main__":
    freeze();cohort()
