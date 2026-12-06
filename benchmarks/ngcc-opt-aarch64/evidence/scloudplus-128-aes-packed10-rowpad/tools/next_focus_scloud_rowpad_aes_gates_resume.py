"""Import legacy gate configuration before binding the final AES-only lane."""
import json
from pathlib import Path
from types import SimpleNamespace
import next_focus_scloud_gates as g
import next_focus_scloud_rowpad_aes_final as selected
from next_pair import C,H,sha,save

t=selected.trial
t.L=selected.L
t.PARAMETERS=selected.PARAMETERS
g.final=SimpleNamespace(base=t,L=t.L,PARAMETERS=t.PARAMETERS)
g.G=C/"focus-scloud-rowpad-aes-gates-r236"

def gates():
    selected.frozen()
    done=json.loads((t.L/"completed.json").read_text())
    assert done["status"]=="PASS" and all(v=="PROMOTE" for v in done["decisions"].values())
    g.parent()
    g.finish()
    selected.frozen()
    save(g.G/"adapter-freeze.json",dict(helpers={str(p):sha(p) for p in
        (Path(__file__),Path(selected.__file__),Path(g.__file__),Path(t.__file__),H/"next_pair.py")},
        selected_freeze_sha256=sha(t.L/"freeze.json"),
        gate_completed_sha256=sha(g.G/"completed.json")))
    print("FINAL AES ROWPAD RELEASE GATES PASS",flush=True)

if __name__=="__main__":gates()
