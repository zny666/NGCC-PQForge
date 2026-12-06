"""Freeze only promoted profiles; preserve held AES implementations exactly."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_scloud_fused as base
import next_focus_scloud_selected as selected
from next_pair import C,R,H,save,sha
OLD=selected.L
L=C/"focus-scloud-final-r135"
PARAMETERS=tuple(p for p in selected.PARAMETERS if json.loads((OLD/p/"timing-review.json").read_text())["decision"]=="PROMOTE")
assert len(PARAMETERS)==8
base.L=L
base.PARAMETERS=PARAMETERS
def setup():
    assert json.loads((OLD/"completed.json").read_text())["status"]=="PASS"
    L.mkdir()
    for side in ("current","candidate"):
        shutil.copytree(OLD/side/"project",L/side/"project",symlinks=True)
    overlay=L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35"
    config=json.loads((overlay/"implementation.json").read_text())
    previous=json.loads((L/"current/project/vendor/ngcc-opt-aarch64/kem-35/implementation.json").read_text())
    for p in ("Scloudplus-128-AES-packed10","Scloudplus-512-AES-packed10"):
        config["overrides"][p]=previous["overrides"][p]
    save(overlay/"implementation.json",config)
    for p in PARAMETERS:
        assert config["overrides"][p]==json.loads((OLD/"candidate/project/vendor/ngcc-opt-aarch64/kem-35/implementation.json").read_text())["overrides"][p]
    for name in ("timing-runner","runner-freeze.json","parent_kem_api.py","previous-comparison.csv","ngcc_kat"):
        shutil.copy2(OLD/name,L/name)
    save(L/"freeze.json",dict(parameters=PARAMETERS,helper_sha256=sha(base.__file__),
        sources={str(f.relative_to(L)):sha(f) for side in ("current","candidate") for f in (L/side/"project").rglob("*") if f.is_file() and not f.is_symlink()},
        verifier_sha256=sha(L/"parent_kem_api.py"),parent_trial_sha256=sha(OLD/"freeze.json")))
    save(L/"selector-freeze.json",dict(helper_sha256=sha(__file__),parameters=PARAMETERS,
        held_parameters=["Scloudplus-128-AES-packed10","Scloudplus-512-AES-packed10"],
        reason="Final source configuration contains only profiles that passed the preceding wall mean/median and CPU gates."))
    print("SCLOUD FINAL EIGHT FROZEN",flush=True)
def cohort():
    base.frozen()
    for p in PARAMETERS:
        for side in ("current","candidate"):base.build(p,side)
        base.verify(p)
    base.frozen()
    save(L/"completed.json",dict(status="PASS",publication_pending=True,
        decisions={p:json.loads((L/p/"timing-review.json").read_text())["decision"] for p in PARAMETERS}))
    print("SCLOUD FINAL COHORT COMPLETE",flush=True)
if __name__=="__main__":{"setup":setup,"cohort":cohort}[sys.argv[1]]()
