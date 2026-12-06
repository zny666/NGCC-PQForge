"""Verify bounded row-tail initialization against its exact accepted predecessor."""
import csv
from pathlib import Path
from verify_scloud_fused_evidence import load,sha,recompute
import verify_scloud_transpose_evidence as base

WORKFLOW="kem-scloud-rowpad"

def model(d):
    rec=load(d/"primitive/screen.json")
    assert rec["status"]=="PASS"
    assert rec["source_sha256"]==sha(d/"candidate/source/vendor/ngcc-opt-aarch64/kem-35/matrix_rowpad_asm.c")
    assert rec["current_sha256"]==sha(d/"current/source/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c")
    assert len(rec["profiles"])==20
    for r in rec["profiles"].values():
        assert r["status"]=="PASS" and r["cases"]==768 and r["sanitizers"]
        assert r["decoder_actual_source"] and r["initialized_read_mask"]
        assert r["poison_values"]==6 and r["full_and_fallback_writes"]
        # Generator mocks isolate buffer initialization; full KATs check real generators.
        assert r["cryptographic_generation_mocked"]

def validate(directory):
    d=Path(directory)
    result=base.validate(d,workflow=WORKFLOW,model_validator=model)
    pub=load(d/"publication.json")
    assert pub["parameter"] in ("Scloudplus-128-AES-packed10","Scloudplus-192-AES-packed10")
    first=load(d/"initial/review.json")
    for stage in ("initial","second"):
        _,hashes,fp,decision=recompute(d/stage/"raw","kem-35",pub["parameter"])
        assert decision=="PROMOTE" and fp==load(d/"acceptance.json")["fingerprints"]
        assert load(d/stage/"review.json")["raw_sha256"]==hashes
    assert first["decision"]=="PROMOTE"
    prior=load(d/"previous/accepted-package.json")
    old=d/"previous/accepted"
    assert sha(old/"manifest.json")==prior["manifest_sha256"]
    base.validate(old)
    stats,_,_,decision=recompute(old/"raw","kem-35",pub["parameter"])
    assert decision=="PROMOTE"
    for row in load(d/"previous/table-rows.json"):
        for key,value in stats["wall"]["candidate"][row["operation"]].items():
            assert abs(float(row[key])-value)<1.1e-6
    assert sha(old/"candidate/source/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c")==sha(
        d/"current/source/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c")
    original=load(d/"current/source/vendor/ngcc-opt-aarch64/kem-35/implementation.json")
    final=load(d/"candidate/source/vendor/ngcc-opt-aarch64/kem-35/implementation.json")
    assert {k:v for k,v in original.items() if k!="overrides"}=={k:v for k,v in final.items() if k!="overrides"}
    assert set(original["overrides"])==set(final["overrides"])
    selected={f"Scloudplus-{n}-AES-packed10" for n in (128,192)}
    for p in original["overrides"]:
        want=original["overrides"][p]
        if p in selected:
            import copy
            want=copy.deepcopy(want)
            want["replace"]["ref/matrix_reference.c"]="matrix_rowpad_asm.c"
        assert final["overrides"][p]==want
    return result

if __name__=="__main__":
    import json,sys
    print(json.dumps(validate(sys.argv[1]),indent=2))
