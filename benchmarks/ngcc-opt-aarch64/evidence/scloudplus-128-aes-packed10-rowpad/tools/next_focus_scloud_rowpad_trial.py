"""Full KEM evaluation of bounded A-row initialization; independent from Pack10."""
import fcntl
import inspect
import json
import sys
from pathlib import Path
import next_focus_scloud_secret_transpose_trial as base
import next_focus_scloud_rowpad_screen_fixed as screen
from next_pair import C,H,save,sha
trial=base.trial
trial.L=C/"focus-scloud-rowpad-kem-r229"
trial.PARAMETERS=tuple(f"Scloudplus-{n}-{mode}-packed10"
                       for n in (128,192) for mode in ("AES","SHAKE","SM3"))

def setup():
    source=inspect.getsource(base.setup)
    source=source.replace('screen.L/"completed.json"','screen.L/"screen.json"')
    source=source.replace('screen.L/"192/screen.json"','screen.L/"screen.json"')
    scope=dict(vars(base),screen=screen,__file__=__file__)
    exec(compile(source,__file__,"exec"),scope)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX);scope["setup"]()
    rec=json.loads((trial.L/"freeze.json").read_text())
    rec["helpers"]={str(p):sha(p) for p in (Path(__file__),Path(base.__file__),
        Path(screen.__file__),Path(screen.base.__file__),H/"next_pair.py")}
    save(trial.L/"freeze.json",rec)

def frozen():
    trial.frozen()
    for path,digest in json.loads((trial.L/"freeze.json").read_text())["helpers"].items():
        assert sha(path)==digest

def cohort():
    frozen()
    scope=dict(vars(base),screen=screen,__file__=__file__)
    exec(compile(inspect.getsource(base.cohort),__file__,"exec"),scope)
    scope["cohort"]();frozen()

if __name__=="__main__":{"setup":setup,"cohort":cohort}[sys.argv[1]]()
