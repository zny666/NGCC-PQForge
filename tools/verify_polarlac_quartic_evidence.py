"""Verify the exact quartic256 release and independently confirmed KEM gains."""
import csv
import inspect
import sys
from pathlib import Path
import verify_polarlac_pointwise_evidence as base
from verify_scloud_fused_evidence import load,sha

WORKFLOW="kem-polarlac-quartic"

def recompute(directory,identity,parameter):
    assert parameter=="POLARLAC-256"
    source=inspect.getsource(base.recompute)
    source=source.replace('("POLARLAC-512", "POLARLAC-512-Star")','("POLARLAC-256",)')
    ns=dict(vars(base))
    exec(compile(source,__file__,"exec"),ns)
    return ns["recompute"](directory,identity,parameter)

def previous(directory,pub):
    d=Path(directory);a=load(d/"acceptance.json")
    old=d/"previous/release"
    assert sha(old/"manifest.json")==a["previous_manifest_sha256"]
    sys.path.insert(0,str(old/"tools"))
    try:
        import next_polarlac_large_report as prior
        assert prior.validate(old)["parameter"]==pub["parameter"]
    finally:sys.path.pop(0)
    prefix="vendor/ngcc-opt-aarch64/kem-30/"
    current=load(d/"current/build.json")["inputs_sha256"]
    candidate=load(d/"candidate/build.json")["inputs_sha256"]
    priorbuild=load(old/"main/build.json")["inputs_sha256"]
    keys=[k for k in priorbuild if k.startswith(prefix+"glue/POLARLAC-256/") or
          k.startswith(prefix+"sm3/") or k in (prefix+"asm/sm3.S",prefix+"asm/polarlac-256-whole.S")]
    assert prefix+"glue/POLARLAC-256/ntt.c" in keys
    assert all(current[k]==priorbuild[k] for k in keys)
    original=load(d/"current/source"/prefix/"implementation.json")
    priorconfig=load(old/"main/source"/prefix/"implementation.json")
    assert original["overrides"]["POLARLAC-256"]==priorconfig["overrides"]["POLARLAC-256"]
    assert load(d/"candidate/source"/prefix/"implementation.json")==original
    changed={k for k in current.keys()|candidate.keys() if current.get(k)!=candidate.get(k)}
    assert changed=={prefix+"glue/POLARLAC-256/ntt.c"}
    rows=load(d/"previous/table-rows.json")
    snapshot=list(csv.DictReader((d/"previous/comparison.csv").open()))
    assert rows==[r for r in snapshot if r["candidate_id"]=="kem-30" and r["parameter"]=="POLARLAC-256"]
    assert len(rows)==4
    predecessor=load(old/"publication.json")
    for row in rows:
        st=predecessor["statistics"]["wall"]["candidate"][row["operation"]]
        for key in ("mean_us","median_us","p95_us","stdev_us","min_us","max_us"):
            assert abs(float(row[key])-st[key])<1.1e-6
        assert int(row["samples"])==st["samples"]
    first,h,fp,decision=recompute(d/"initial/raw","kem-30","POLARLAC-256")
    review=load(d/"initial/review.json")
    assert decision=="PROMOTE" and first==review["statistics"] and h==review["raw_sha256"]
    final,fh,ff,fd=recompute(d/"raw","kem-30","POLARLAC-256")
    confirmation=load(d/"confirmation.json")
    assert fd==confirmation["decision"]=="PROMOTE" and confirmation["status"]=="PASS"
    assert final==confirmation["statistics"]==pub["statistics"]
    assert fh==confirmation["raw_sha256"] and fh!=h and ff==fp==confirmation["fingerprints"]
    assert confirmation["modules"]=={s:a["modules"]["parent" if s=="candidate" else s]
                                     for s in ("reference","current","candidate")}
    screen=load(d/"primitive/screen.json")
    assert screen["all_overlap_fallback"] and screen["exact_page_bounds"]
    assert screen["current_sha256"]==current[prefix+"glue/POLARLAC-256/ntt.c"]
    for side in ("current","candidate","parent","main"):
        pw=load(d/side/"pointwise.json")
        assert pw["page_checks"]==512 and pw["full_int16"] and pw["exact_page_bounds"] and pw["exact_alias"]
        oracle=load(d/side/"oracle.json")
        assert oracle["status"]=="PASS" and oracle["checks"]==10240
        assert oracle["source_sha256"]==load(d/side/"build.json")["inputs_sha256"][prefix+"glue/POLARLAC-256/ntt.c"]
        assert oracle["ntt_source_unchanged"]==(side=="current")
    return dict(parameter="POLARLAC-256",raw_records=9,initial_raw_records=9,prior_raw_records=9)

def validate(directory):
    source=inspect.getsource(base.validate)
    source=source.replace('model["source_sha256"]','model["candidate_sha256"]')
    ns=dict(vars(base),recompute=recompute)
    exec(compile(source,__file__,"exec"),ns)
    return ns["validate"](directory,workflow=WORKFLOW,previous_validator=previous)

if __name__=="__main__":
    import json
    print(json.dumps(validate(sys.argv[1]),indent=2))
