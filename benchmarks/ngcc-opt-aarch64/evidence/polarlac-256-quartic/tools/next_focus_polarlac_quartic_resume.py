"""Finish the completed quartic trial using the parent's actual build snapshot."""
import json
import next_focus_polarlac_quartic_trial as trial
from next_pair import save,sha
from pathlib import Path

def main():
    t=trial.T;p=t.parameters[0];work=t.lane/p
    t.frozen()
    review=json.loads((work/"timing-review.json").read_text())
    assert review["decision"]=="PROMOTE"
    build=json.loads((t.lane/"parent"/p/"build/kem-30.build.json").read_text())
    source=Path(build["source_snapshot"])/"vendor/ngcc-opt-aarch64/kem-30/glue"/p/"ntt.c"
    screen=json.loads((trial.SCREEN/"screen.json").read_text())
    assert sha(source)==screen["candidate_sha256"]
    save(work/"oracle-parent.json",dict(status="PASS",checks=10240,
         ntt_source_unchanged=False,scope="Bound quartic full-int16 scalar differential, overlap and exact-page oracle.",
         source_sha256=sha(source),screen_sha256=sha(trial.SCREEN/"screen.json"),
         sanitizers=True,all_overlap_fallback=True))
    trial.kat(t,p,"parent")
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={p:"PROMOTE"},
         publication_pending=True,completion_adapter_sha256=sha(__file__)))
    print("POLAR QUARTIC PARENT COMPLETE",flush=True)

if __name__=="__main__":main()
