"""Full KEM trial of the screened quartic256 source, with inherited KAT limits."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_polarlac_pointwise_trial as setup_base
import next_focus_polarlac_f_trial as legacy
import next_focus_polarlac_quartic_screen_fixed as fixed
from next_pair import C,H,R,run,save,sha
from next_small_hash_trial import HashTrial
from next_polarlac_family_trial import verify,native_checks
from next_polarlac_whole_resume import kat
from next_polarlac_large_trial import recompute
from next_hash_trial_verify import prepare

SCREEN=C/"focus-polarlac-quartic-r210"
T=HashTrial("kem-30",("POLARLAC-256",),C/"focus-polarlac-quartic-kem-r214",
            legacy.PRIOR.runner_lane,__file__)
# Rebind after all imports, including legacy globals.
setup_base.T=T
setup_base.screen.L=SCREEN
setup_base.screen.PARAMETERS=T.parameters
setup_base.prior.T=T

def setup():
    # The screen stores the single source at its root.
    import inspect
    code=inspect.getsource(setup_base.setup)
    code=code.replace('screen.L / p / "ntt.c"', 'SCREEN / "ntt.c"')
    scope=dict(vars(setup_base),SCREEN=SCREEN)
    exec(compile(code,__file__,"exec"),scope)
    scope["setup"]()
    for name in ("ntt.c","test.c","reference.c","params.h","ntt.h","whole.S",
                 "screen.json","compile-native.command.json","compile-native.exit.json",
                 "compile-native.log","test-native.log","test-native.exit.json",
                 "compile-sanitized.command.json","compile-sanitized.exit.json",
                 "compile-sanitized.log","test-sanitized.log","test-sanitized.exit.json"):
        shutil.copy2(SCREEN/name,T.lane/("quartic-"+name))
    freeze=json.loads((T.lane/"frozen-inputs.json").read_text())
    for path in (Path(__file__),Path(fixed.__file__),Path(fixed.screen.__file__)):
        freeze["helpers"][str(path)]=sha(path)
    save(T.lane/"frozen-inputs.json",freeze)

def exact(p,side):
    fp=verify(T,p,side)
    # Family's old report describes an unchanged transform; replace it with
    # the bound full-int16, overlap and page oracle for this modified source.
    source=T.lane/side/"project/vendor/ngcc-opt-aarch64/kem-30/glue"/p/"ntt.c"
    screen=json.loads((SCREEN/"screen.json").read_text())
    value=sha(source)
    assert value==screen["current_sha256" if side=="current" else "candidate_sha256"]
    save(T.lane/p/("oracle-"+side+".json"),dict(status="PASS",
         checks=screen["model_cases"],ntt_source_unchanged=side=="current",
         scope="Bound quartic full-int16 scalar differential, overlap and exact-page oracle.",
         source_sha256=value,screen_sha256=sha(SCREEN/"screen.json"),
         sanitizers=True,all_overlap_fallback=True))
    return fp

def cohort():
    T.frozen();prepare(T)
    decisions={}
    for p in T.parameters:
        work=T.lane/p;work.mkdir()
        for side in ("current","candidate"):T.build(p,side)
        fp=exact(p,"current");assert exact(p,"candidate")==fp
        native_checks(T,p)
        for side in ("reference","current","candidate"):kat(T,p,side)
        for batch,order in enumerate((("reference","current","candidate"),
                                     ("candidate","reference","current"),
                                     ("current","candidate","reference"))):
            for side in order:
                tag=f"formal-{side}-{batch}"
                run(work,tag,[T.lane/"timing-runner","speed-cpu",T.module(p,side),
                             "30",work/(tag+".json"),"56","1"])
        st,hashes,fingerprints,decision=recompute(work,"kem-30",p)
        assert fingerprints==fp
        save(work/"timing-review.json",dict(status="PASS",statistics=st,
             raw_sha256=hashes,decision=decision,publication_pending=True))
        decisions[p]=decision
        print("POLAR QUARTIC FULL KEM",p,decision,
              {s:{m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/
                             st["wall"][s]["end_to_end"][m])
                  for m in ("mean_us","median_us")} for s in ("reference","current")},flush=True)
        if decision=="PROMOTE":
            T.build(p,"parent");assert exact(p,"parent")==fp;kat(T,p,"parent")
    T.frozen()
    save(T.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,
         publication_pending=True))

if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
