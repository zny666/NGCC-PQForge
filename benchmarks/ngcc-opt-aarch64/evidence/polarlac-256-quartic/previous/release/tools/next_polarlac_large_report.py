"""Independent raw recomputation for whole-transform refinement over accepted SM3."""
from next_polarlac_report import sha,load,summarize,kat_records
import next_polarlac_family_report as prior
from pathlib import Path

WORKFLOW="kem-whole-refinement"
PARAMETERS={"POLARLAC-256":512,"POLARLAC-512":1024,"POLARLAC-512-Star":1024}


def recompute(directory,identity,parameter):
    assert identity=="kem-30" and parameter in PARAMETERS
    sides=("reference","current","candidate")
    operations=("keygen","encaps","decaps")
    arrays={clock:{side:{op:[] for op in (*operations,"end_to_end")} for side in sides} for clock in ("wall","cpu")}
    hashes={};fingerprints=None
    for batch in range(3):
        for side in sides:
            tag=f"formal-{side}-{batch}";path=Path(directory)/(tag+".json");raw=load(path)
            assert (raw["id"],raw["instance"])==(identity,parameter)
            assert raw["complete"] is True and raw["validation"]=="pass"
            assert (raw["samples"],raw["worker_threads"],raw["message_bytes"],raw["unit"])==(30,1,56,"ns")
            assert raw["actual_backend"]==("Reference_Implementation" if side=="reference" else "AArch64_Assembly")
            assert raw["seed_schedule"]=="original-48-byte-sample-index-v1" and raw["hash_repetitions"]==1
            if fingerprints is None:fingerprints=raw["public_case_fnv1a64"]
            assert len(fingerprints)==30 and raw["public_case_fnv1a64"]==fingerprints
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(raw[key])==30
                for row in raw[key]:
                    assert set(row)==set(operations)
                    for op in operations:arrays[clock][side][op].append(row[op])
                    arrays[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag]=sha(path)
    result={clock:{side:{op:summarize(v) for op,v in rows.items()} for side,rows in values.items()} for clock,values in arrays.items()}
    accepted=True
    for clock,values in result.items():
        for side in ("reference","current"):
            for metric in ("mean_us","median_us"):
                gain=100*(1-values["candidate"]["end_to_end"][metric]/values[side]["end_to_end"][metric])
                accepted &= gain>=1 if clock=="wall" else gain>0
        values["installed"]=values["current"]
    return result,hashes,fingerprints,"PROMOTE" if accepted else "HOLD"


def validate(dest):
    dest=Path(dest);manifest=load(dest/"manifest.json")
    assert set(manifest)=={str(f.relative_to(dest)) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(dest/rel)==value
    pub=load(dest/"publication.json");p=pub["parameter"]
    assert (pub["workflow"],pub["state"],pub["decision"])==(WORKFLOW,"RELEASED","PROMOTE")
    stats,hashes,fp,decision=recompute(dest/"raw",pub["candidate_id"],p)
    assert decision=="PROMOTE" and stats==pub["statistics"]
    a=load(dest/"acceptance.json")
    assert a["status"]=="PASS" and a["statistics"]==stats and a["raw_sha256"]==hashes and a["fingerprints"]==fp
    assert a["current_equals_reference"] is False and a["actual_main_verified"] and a["current_source_verified"]
    assert load(dest/"parent-review.json")["raw_sha256"]==hashes
    assert set(a["closure_sha256"])=={"reference","current","candidate","parent","main"}
    for side,closure in a["closure_sha256"].items():
        for path,value in closure.items():assert sha(dest/"compiled-closure"/side/path.lstrip("/"))==value
    candidate=load(dest/"candidate/build.json")
    for side in ("current","candidate","parent","main"):
        build=load(dest/side/"build.json");assert build["build_exit"]==0
        for rel,value in build["inputs_sha256"].items():assert sha(dest/side/"source"/rel)==value
        if side=="parent":
            assert build["inputs_sha256"]==candidate["inputs_sha256"]
        if side=="main":
            scope=load(dest/"main-source-scope.json")
            assert scope["status"]=="PASS" and scope["parameter"]==p
            ca,ma=scope["candidate_config"],scope["main_config"]
            assert ca["overrides"][p]==ma["overrides"][p]
            assert {k:v for k,v in ca.items() if k not in ("description","overrides")}=={k:v for k,v in ma.items() if k not in ("description","overrides")}
            x,y=candidate["inputs_sha256"],build["inputs_sha256"]
            diff={rel:dict(candidate=x.get(rel),main=y.get(rel)) for rel in set(x)|set(y) if x.get(rel)!=y.get(rel)}
            assert diff==scope["differences"] and set(diff)<=set(scope["allowed_uncompiled_differences"])
        assert a["normalized_flags"][side]==a["normalized_flags"]["candidate"]
        api=load(dest/side/"api.json");abi=load(dest/side/"runner-abi.json")
        assert api["status"]=="PASS" and api["full_records"]==30 and api["cross_decapsulations"]==60
        assert api["null_or_length_failures"]==25 and api["exact_drng_state_bytes"]==165
        assert api["implicit_rejection_and_mutated_sk_cases"]==abi["sizes"][2]+38
        assert abi["status"]=="PASS" and abi["api_abi"] and abi["kernel_abi"] and abi["whole_transform_abi"] and abi["fingerprints"]==fp
        oracle=load(dest/side/"oracle.json")
        assert oracle["status"]=="PASS" and oracle["checks"]==16*(512+PARAMETERS[p])+4 and oracle["basis_per_direction"]==PARAMETERS[p]
        assert abi["whole_transform_integer_checks"]==oracle["checks"]
        symmetric=load(dest/side/"symmetric.json")
        assert symmetric["status"]=="PASS" and symmetric["differential_cases"]>=9276 and symmetric["drng_cases"]>=678
        assert len(load(dest/side/"api-records/api-full-records.json"))==30
    for side in ("reference","current","candidate","parent","main"):
        files=list((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert kat_records(files)==100 and {f.name:sha(f) for f in files}==a["kat_sha256"]
    rows=load(dest/"previous/table-rows.json")
    assert len(rows)==4 and {r["operation"] for r in rows}=={"keygen","encaps","decaps","end_to_end"}
    assert all((r["candidate_id"],r["parameter"])==("kem-30",p) for r in rows)
    sealed=prior.validate(dest/"previous/evidence")
    assert sealed["parameter"]==p and sealed["raw_records"]==9
    old=load(dest/"previous/evidence/publication.json")["statistics"]["wall"]["candidate"]
    for row in rows:
        for metric in ("mean_us","median_us"):assert abs(float(row[metric])-old[row["operation"]][metric])<=1.1e-6
    native=load(dest/"native-symmetric/native-symmetric.json")
    assert native["status"]=="PASS" and native["sanitized_glue"] and native["actual_scalar_vector_trace"]
    assert native["xof_first_second_allocation_failures"] and native["assembly_instrumentation"] is False
    return dict(parameter=p,raw_records=9,prior_raw_records=9)
