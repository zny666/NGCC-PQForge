"""Parameter-scoped Scloud refinement; preserve the held 512-AES hotpath."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_scloud_fused as base
from next_pair import R,C,H,PY,save,sha,run
OLD=base.L
L=C/"focus-scloud-selected-r130"
PARAMETERS=tuple(p for p in base.PARAMETERS if p!="Scloudplus-512-AES-packed10")
base.L=L
base.PARAMETERS=PARAMETERS
RENAMES={"pqf_scloud_keccak2_squeeze":"pqf_scloud_fused_keccak2_squeeze",
         "pqf_scloud_keccak2":"pqf_scloud_fused_keccak2",
         "pqf_scloud_keccak":"pqf_scloud_fused_keccak"}

def setup():
    assert json.loads((OLD/"completed.json").read_text())["status"]=="PASS"
    L.mkdir()
    for side in ("current","candidate"):
        shutil.copytree(OLD/"current/project",L/side/"project",symlinks=True)
    overlay=L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35"
    for src,dst in (("hash_asm.c","hash_fused.c"),("asm/keccak.S","asm/keccak_fused.S")):
        text=(OLD/"candidate/project/vendor/ngcc-opt-aarch64/kem-35"/src).read_text()
        for old,new in RENAMES.items():text=text.replace(old,new)
        (overlay/dst).write_text(text)
    config=json.loads((overlay/"implementation.json").read_text())
    for p in PARAMETERS:
        if p not in config["overrides"]:
            config["overrides"][p]=json.loads(json.dumps(config["default"]))
        entry=config["overrides"][p]
        entry["replace"]["common/hash_aes_shake.c"]="hash_fused.c"
        entry["add"].append("asm/keccak_fused.S")
    save(overlay/"implementation.json",config)
    # Both original shared files remain byte-identical to the accepted predecessor.
    for rel in ("hash_asm.c","asm/keccak.S"):
        assert sha(overlay/rel)==sha(OLD/"current/project/vendor/ngcc-opt-aarch64/kem-35"/rel)
    assert config["overrides"]["Scloudplus-512-AES-packed10"]==json.loads(
        (OLD/"current/project/vendor/ngcc-opt-aarch64/kem-35/implementation.json").read_text())["overrides"]["Scloudplus-512-AES-packed10"]
    for name in ("timing-runner","runner-freeze.json","parent_kem_api.py","previous-comparison.csv","ngcc_kat"):
        shutil.copy2(OLD/name,L/name)
    save(L/"freeze.json",dict(parameters=PARAMETERS,helper_sha256=sha(base.__file__),
        sources={str(f.relative_to(L)):sha(f) for side in ("current","candidate") for f in (L/side/"project").rglob("*") if f.is_file() and not f.is_symlink()},
        verifier_sha256=sha(L/"parent_kem_api.py"),
        parent_trial_sha256=sha(OLD/"freeze.json")))
    save(L/"selector-freeze.json",dict(helper_sha256=sha(__file__),renames=RENAMES,
        held_parameter="Scloudplus-512-AES-packed10",primitive_evidence=str(OLD/"primitive")))
    print("SCLOUD SELECTED NINE PROFILES FROZEN",flush=True)

def cohort():
    base.frozen()
    assert sha(__file__)==json.loads((L/"selector-freeze.json").read_text())["helper_sha256"]
    for p in PARAMETERS:
        for side in ("current","candidate"):base.build(p,side)
        base.verify(p)
    base.frozen()
    save(L/"completed.json",dict(status="PASS",publication_pending=True,
         decisions={p:json.loads((L/p/"timing-review.json").read_text())["decision"] for p in PARAMETERS}))
    print("SCLOUD SELECTED COHORT COMPLETE",flush=True)
if __name__=="__main__":{"setup":setup,"cohort":cohort}[sys.argv[1]]()
