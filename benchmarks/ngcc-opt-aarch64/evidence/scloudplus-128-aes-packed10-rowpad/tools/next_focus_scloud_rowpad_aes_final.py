"""Final two-AES configuration; independent fresh confirmation without resampling."""
import fcntl
import json
import shutil
import sys
from pathlib import Path
import next_focus_scloud_fused as trial
from next_pair import C,H,sha,save

PRIOR=C/"focus-scloud-rowpad-select-r232"
L=C/"focus-scloud-rowpad-aes-final-r234"
PARAMETERS=tuple(f"Scloudplus-{n}-AES-packed10" for n in (128,192))
trial.L=L
trial.PARAMETERS=PARAMETERS

def setup():
    rec=json.loads((PRIOR/"freeze.json").read_text())
    done=json.loads((PRIOR/"completed.json").read_text())
    assert done["status"]=="PASS"
    assert all(done["decisions"][p]=="PROMOTE" for p in PARAMETERS)
    for rel,digest in rec["sources"].items():assert sha(PRIOR/rel)==digest
    for path,digest in rec["helpers"].items():assert sha(path)==digest
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        L.mkdir()
        for side in ("current","candidate"):
            shutil.copytree(PRIOR/"current/project",L/side/"project",symlinks=True)
        target=L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35"
        shutil.copy2(PRIOR/"candidate/project/vendor/ngcc-opt-aarch64/kem-35/matrix_rowpad_asm.c",target/"matrix_rowpad_asm.c")
        config=json.loads((target/"implementation.json").read_text())
        original=json.loads(json.dumps(config))
        for p in PARAMETERS:
            assert config["overrides"][p]["replace"]["ref/matrix_reference.c"]=="matrix_asm.c"
            config["overrides"][p]["replace"]["ref/matrix_reference.c"]="matrix_rowpad_asm.c"
        assert config["default"]==original["default"]
        for p in set(config["parameters"])-set(PARAMETERS):
            assert config["overrides"].get(p)==original["overrides"].get(p)
        save(target/"implementation.json",config)
        for name in ("timing-runner","runner-freeze.json","parent_kem_api.py","previous-comparison.csv","ngcc_kat"):
            shutil.copy2(PRIOR/name,L/name)
        save(L/"freeze.json",dict(parameters=PARAMETERS,helper_sha256=sha(trial.__file__),
            adapter_sha256=sha(__file__),verifier_sha256=sha(L/"parent_kem_api.py"),
            prior_freeze_sha256=sha(PRIOR/"freeze.json"),prior_completed_sha256=sha(PRIOR/"completed.json"),
            helpers={str(p):sha(p) for p in (Path(__file__),Path(trial.__file__),H/"next_pair.py")},
            source_commit=rec["source_commit"],
            sources={str(p.relative_to(L)):sha(p) for side in ("current","candidate")
                     for p in (L/side/"project").rglob("*") if p.is_file() and not p.is_symlink()}))
    print("FINAL TWO AES PROFILES FROZEN",flush=True)

def frozen():
    trial.frozen()
    rec=json.loads((L/"freeze.json").read_text())
    for path,digest in rec["helpers"].items():assert sha(path)==digest
    assert sha(PRIOR/"freeze.json")==rec["prior_freeze_sha256"]
    assert sha(PRIOR/"completed.json")==rec["prior_completed_sha256"]

def cohort():
    frozen()
    for p in PARAMETERS:
        for side in ("current","candidate"):trial.build(p,side)
        trial.verify(p)
    frozen()
    save(L/"completed.json",dict(status="PASS",publication_pending=True,
        decisions={p:json.loads((L/p/"timing-review.json").read_text())["decision"] for p in PARAMETERS}))
    print("FINAL TWO AES CONFIRMATION COMPLETE",flush=True)

if __name__=="__main__":{"setup":setup,"cohort":cohort}[sys.argv[1]]()
