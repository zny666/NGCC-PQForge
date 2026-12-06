"""Independent sealed signature refinement statistics and evidence checks."""
import hashlib
import json
import math
from pathlib import Path
import re
import statistics

WORKFLOW="signature-sm3-refinement"
P="Phoenix-SM3-128f"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def load(p):
    return json.loads(Path(p).read_text())

def stats(values):
    assert len(values)==90 and all(math.isfinite(v) and v>0 for v in values)
    ordered=sorted(values);pos=89*.95;index=int(pos)
    return dict(samples=90,mean_us=statistics.mean(values)/1000,
        median_us=statistics.median(values)/1000,
        p95_us=(ordered[index]+(ordered[index+1]-ordered[index])*(pos-index))/1000,
        stdev_us=statistics.stdev(values)/1000,min_us=ordered[0]/1000,max_us=ordered[-1]/1000)

def recompute(folder,identity="sign-19",parameter=P):
    assert (identity,parameter)==("sign-19",P)
    operations=("keygen","sign","verify");sides=("reference","current","candidate")
    values={clock:{side:{op:[] for op in (*operations,"end_to_end")} for side in sides} for clock in ("wall","cpu")}
    hashes={};fingerprints=None
    for batch in range(3):
        for side in sides:
            tag=f"formal-{side}-{batch}";path=Path(folder)/(tag+".json");raw=load(path)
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
                    for op in operations:values[clock][side][op].append(row[op])
                    values[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag]=sha(path)
    result={clock:{side:{op:stats(v) for op,v in rows.items()} for side,rows in sides_.items()} for clock,sides_ in values.items()}
    promote=True
    for clock,sides_ in result.items():
        for side in ("reference","current"):
            for metric in ("mean_us","median_us"):
                reduction=100*(1-sides_["candidate"]["end_to_end"][metric]/sides_[side]["end_to_end"][metric])
                promote &= reduction>=1 if clock=="wall" else reduction>0
        sides_["installed"]=sides_["current"]
    return result,hashes,fingerprints,"PROMOTE" if promote else "HOLD"

def prior_check(folder):
    folder=Path(folder);record=load(folder/"prior-record.json")
    rows=load(folder/"table-rows.json");assert len(rows)==4
    values={side:{op:[] for op in ("keygen","sign","verify","end_to_end")} for side in ("baseline","optimized")}
    fingerprints={}
    for entry in record["records"]:
        path=folder/"raw"/Path(entry["raw"]).name
        assert sha(path)==entry["sha256"];raw=load(path)
        assert (raw["id"],raw["instance"],raw["validation"])==("sign-19",P,"pass") and raw["complete"]
        assert raw["actual_backend"]==("Reference_Implementation" if entry["kind"]=="baseline" else "AArch64_Assembly")
        fingerprints[entry["kind"]]=raw.get("public_case_fnv1a64")
        for row in raw["measurements"]:
            assert set(row)=={"keygen","sign","verify"}
            for op in row:values[entry["kind"]][op].append(row[op])
            values[entry["kind"]]["end_to_end"].append(sum(row.values()))
    assert fingerprints["baseline"]==fingerprints["optimized"]
    for row in rows:
        data=values["optimized"][row["operation"]]
        assert len(data)==int(row["samples"])==5
        assert abs(float(row["mean_us"])-statistics.mean(data)/1000)<1.1e-6
        assert abs(float(row["median_us"])-statistics.median(data)/1000)<1.1e-6
    return len(record["records"])

def validate(folder):
    folder=Path(folder);manifest=load(folder/"manifest.json")
    assert set(manifest)=={str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file() and p.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts and sha(folder/rel)==value
    publication=load(folder/"publication.json")
    assert (publication["workflow"],publication["state"],publication["decision"])==(WORKFLOW,"RELEASED","PROMOTE")
    result,hashes,fp,decision=recompute(folder/"raw")
    assert decision=="PROMOTE" and publication["statistics"]==result
    a=load(folder/"acceptance.json")
    assert a["status"]=="PASS" and a["actual_main_verified"] and a["current_source_verified"] and a["reference_flags_equal"]
    assert a["statistics"]==result and a["raw_sha256"]==hashes and a["fingerprints"]==fp
    assert load(folder/"parent-review.json")["raw_sha256"]==hashes
    assert set(a["closure_sha256"])=={"reference","current","candidate","parent","main"}
    for side,closure in a["closure_sha256"].items():
        for path,value in closure.items():assert sha(folder/"compiled-closure"/side/path.lstrip("/"))==value
    candidate=load(folder/"candidate/build.json")
    for side in ("current","candidate","parent","main"):
        build=load(folder/side/"build.json");assert build["build_exit"]==0
        for rel,value in build["inputs_sha256"].items():assert sha(folder/side/"source"/rel)==value
        if side in ("parent","main"):assert build["inputs_sha256"]==candidate["inputs_sha256"]
        api=load(folder/side/"api.json");oracle=load(folder/side/"oracle.json");abi=load(folder/side/"runner-abi.json")
        assert api["status"]=="PASS" and api["formal_full_records_per_side"]==30 and api["cross_verifications"]==92
        assert api["paired_exact_checks"]==202 and api["actual_rejections"]==78
        assert api["runner_fingerprints"]==fp and abi["status"]=="PASS" and abi["api_abi"] and abi["kernel_abi"] and abi["fingerprints"]==fp
        assert oracle["status"]=="PASS" and oracle["integer_checks"]==1154 and oracle["incremental_state_bytes"]==40
        assert oracle["mgf1_counter_starts_at"]==0 and oracle["callee_saved_abi"] and oracle["page_guards"]
    for side in ("reference","current","candidate","parent","main"):
        files=list((folder/"generated-kat"/side).glob("KAT_*.txt"));assert len(files)==1
        assert list(map(int,re.findall(r"^Count = (\d+)$",files[0].read_text(),re.M)))==list(range(100))
        assert {f.name:sha(f) for f in files}==a["kat_sha256"]
    native=load(folder/"screen/native-sanitized.exit.json");assert native["exit"]==0
    return dict(parameter=P,raw_records=9,prior_raw_records=prior_check(folder/"previous"))
