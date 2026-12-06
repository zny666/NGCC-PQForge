"""Independent complete-KEM expansion audit, without Light-only assumptions."""
from next_polarlac_report import sha,load,recompute,kat_records
from pathlib import Path

WORKFLOW="kem-family-sm3"


def validate(dest):
    dest=Path(dest);manifest=load(dest/"manifest.json")
    assert set(manifest)=={str(p.relative_to(dest)) for p in dest.rglob("*") if p.is_file() and p.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(dest/rel)==value
    pub=load(dest/"publication.json");p=pub["parameter"]
    assert (pub["workflow"],pub["state"],pub["decision"])==(WORKFLOW,"RELEASED","PROMOTE")
    stats,hashes,fp,decision=recompute(dest/"raw",pub["candidate_id"],p)
    assert decision=="PROMOTE" and stats==pub["statistics"]
    accepted=load(dest/"acceptance.json")
    assert accepted["status"]=="PASS" and accepted["raw_sha256"]==hashes and accepted["fingerprints"]==fp
    assert accepted["current_equals_reference"] and accepted["actual_main_verified"]
    assert load(dest/"parent-review.json")["raw_sha256"]==hashes
    assert set(accepted["closure_sha256"])=={"reference","candidate","parent","main"}
    for side,closure in accepted["closure_sha256"].items():
        for name,value in closure.items():assert sha(dest/"compiled-closure"/side/name.lstrip("/"))==value
    for side in ("candidate","parent","main"):
        build=load(dest/side/"build.json");assert build["build_exit"]==0
        assert build["inputs_sha256"]==load(dest/"candidate/build.json")["inputs_sha256"]
        for rel,value in build["inputs_sha256"].items():assert sha(dest/side/"source"/rel)==value
        api=load(dest/side/"api.json")
        assert api["status"]=="PASS" and api["full_records"]==30 and api["cross_decapsulations"]==60
        assert api["null_or_length_failures"]==25 and api["exact_drng_state_bytes"]==165
        abi=load(dest/side/"runner-abi.json")
        assert abi["status"]=="PASS" and abi["api_abi"] and abi["kernel_abi"] and abi["fingerprints"]==fp
        assert api["implicit_rejection_and_mutated_sk_cases"]==abi["sizes"][2]+38
        oracle=load(dest/side/"oracle.json");assert oracle["status"]=="PASS"
        if p=="POLARLAC-128":assert oracle["checks"]==12292
        else:assert oracle["ntt_source_unchanged"] is True and oracle["checks"]>=9276
        symmetric_path=dest/side/"symmetric.json"
        if symmetric_path.exists():
            symmetric=load(symmetric_path)
            assert symmetric["status"]=="PASS" and symmetric["differential_cases"]>=9276 and symmetric["drng_cases"]>=678
        records_path=dest/side/"api-records/api-full-records.json"
        if records_path.exists():assert len(load(records_path))==30
    for side in ("reference","current","candidate","parent","main"):
        files=list((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert kat_records(files)==100 and {f.name:sha(f) for f in files}==accepted["kat_sha256"]
    assert load(dest/"previous/table-rows.json")==[]
    if (dest/"native-symmetric/native-symmetric.json").exists():
        native=load(dest/"native-symmetric/native-symmetric.json")
        assert native["status"]=="PASS" and native["actual_scalar_vector_trace"] and native["sanitized_glue"]
        assert native["xof_first_second_allocation_failures"] and native["assembly_instrumentation"] is False
    return dict(raw_records=9,prior_raw_records=0,parameter=p)
