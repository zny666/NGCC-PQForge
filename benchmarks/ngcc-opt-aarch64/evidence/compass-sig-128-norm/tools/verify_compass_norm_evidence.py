"""Verify the selective SIG128 norm release, raw cohorts and digest predecessor."""
import csv
from pathlib import Path
from verify_compass_matrix4_evidence import load,sha
import verify_compass_digest_evidence as prior
import verify_compass_sig_stream_evidence_release as sig

WORKFLOWS={"sign-06":"signature-compass-norm"}

def previous(directory,pub):
    d=Path(directory)
    assert (pub["candidate_id"],pub["parameter"])==("sign-06","COMPASS-SIG-128")
    a=load(d/"acceptance.json")
    old=d/"previous/release"
    assert sha(old/"manifest.json")==a["previous_manifest_sha256"]
    prior.validate(old)
    predecessor=load(old/"publication.json")
    assert predecessor["parameter"]==pub["parameter"]
    prefix="vendor/ngcc-opt-aarch64/sign-06/"
    current=load(d/"current/build.json")["inputs_sha256"]
    candidate=load(d/"candidate/build.json")["inputs_sha256"]
    sources={k:v for k,v in load(old/"main/build.json")["inputs_sha256"].items()
             if k.startswith(prefix) and "/tests/" not in k and not k.endswith("implementation.json")}
    assert sources and prefix+"poly_stream_asm.c" in sources
    assert all(current[k]==v for k,v in sources.items())
    original=load(d/"current/source"/prefix/"implementation.json")
    oldconfig=load(old/"main/source"/prefix/"implementation.json")
    assert original["default"]==oldconfig["default"]
    assert "COMPASS-SIG-128" not in original["overrides"]
    assert set(original["overrides"])=={"COMPASS-SIG-384"}
    expected=load(d/"candidate/source"/prefix/"implementation.json")
    unchanged=dict(expected)
    unchanged["overrides"]=dict(expected["overrides"])
    specialization=unchanged["overrides"].pop("COMPASS-SIG-128")
    assert unchanged==original
    spec=dict(original["default"])
    spec["replace"]=dict(spec["replace"],**{"poly.c":"poly_norm_asm.c"})
    assert specialization==spec
    for side in ("candidate","parent","main"):
        assert load(d/side/"source"/prefix/"implementation.json")==expected
        assert load(d/side/"build.json")["inputs_sha256"]==candidate
    for side in ("current","candidate","parent","main"):
        norm=load(d/side/"norm-api.json")
        assert norm["status"]=="PASS" and norm["checks"]==7168
        assert norm["native_abi"] and norm["exact_page_bounds"] and norm["full_int32_edges"]
        assert norm["module_sha256"]==a["modules"][side]
    inc=(d/"candidate/source"/prefix/"poly_norm_check.inc").read_text()
    primitive=(d/"primitive/poly_norms.inc").read_text()
    assert inc==primitive[:primitive.index("uint64_t poly_sqnorm")]
    assert sha(d/"primitive/poly_norms.inc")==load(d/"primitive/256/screen.json")["source_sha256"]
    for n in (256,512):
        screen=load(d/f"primitive/{n}/screen.json")
        assert screen["status"]=="PASS" and screen["page_cases"]==8192 and screen["sanitizers"]
        for tag in ("native","sanitized"):
            assert load(d/f"primitive/{n}/test-{tag}.exit.json")["exit"]==0
            argv=load(d/f"primitive/{n}/compile-{tag}.command.json")["argv"]
            assert "-UNDEBUG" in argv
            if tag=="sanitized":assert "-fsanitize=address,undefined" in argv
    rows=load(d/"previous/table-rows.json")
    snapshot=list(csv.DictReader((d/"previous/comparison.csv").open()))
    assert rows==[r for r in snapshot if r["candidate_id"]=="sign-06" and r["parameter"]==pub["parameter"]]
    assert len(rows)==4
    for row in rows:
        st=predecessor["statistics"]["wall"]["candidate"][row["operation"]]
        for key in ("mean_us","median_us","p95_us","stdev_us","min_us","max_us"):
            assert abs(float(row[key])-st[key])<1.1e-6
        assert int(row["samples"])==st["samples"]
    first,h,fp,decision=sig.recompute(d/"initial/raw","sign-06",pub["parameter"])
    review=load(d/"initial/review.json")
    assert decision=="PROMOTE" and first==review["statistics"]
    assert h==review["raw_sha256"] and fp==review["fingerprints"]
    final,fh,ff,fd=sig.recompute(d/"raw","sign-06",pub["parameter"])
    confirmation=load(d/"confirmation.json")
    assert confirmation["status"]=="PASS" and fd==confirmation["decision"]=="PROMOTE"
    assert final==confirmation["statistics"]==pub["statistics"]
    assert fh==confirmation["raw_sha256"] and fh!=h and ff==fp==confirmation["fingerprints"]
    assert confirmation["modules"]=={s:a["modules"]["parent" if s=="candidate" else s]
                                     for s in ("reference","current","candidate")}
    return dict(parameter=pub["parameter"],raw_records=9,initial_raw_records=9,
                norm_checks_per_module=7168,primitive_cases=16384)

def validate(directory):
    return sig.validate(directory,workflow=WORKFLOWS["sign-06"],previous_validator=previous)

if __name__=="__main__":
    import json,sys
    print(json.dumps(validate(sys.argv[1]),indent=2))
