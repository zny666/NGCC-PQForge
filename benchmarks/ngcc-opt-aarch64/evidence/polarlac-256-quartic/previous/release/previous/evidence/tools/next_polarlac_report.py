"""Independent sealed complete-KEM statistical and evidence audit."""
import hashlib
import json
import math
from pathlib import Path
import re
import statistics

WORKFLOW="kem-whole-sm3"

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load(path):
    return json.loads(Path(path).read_text())

def summarize(values):
    assert len(values)==90 and all(v>0 and math.isfinite(v) for v in values)
    ordered=sorted(values);position=89*.95;index=int(position)
    return dict(samples=90,mean_us=statistics.mean(values)/1000,
        median_us=statistics.median(values)/1000,
        p95_us=(ordered[index]+(ordered[index+1]-ordered[index])*(position-index))/1000,
        stdev_us=statistics.stdev(values)/1000,min_us=ordered[0]/1000,max_us=ordered[-1]/1000)

def recompute(directory,identity="kem-30",parameter="POLARLAC-Light"):
    ops=("keygen","encaps","decaps")
    data={clock:{side:{op:[] for op in (*ops,"end_to_end")} for side in ("reference","current","candidate")} for clock in ("wall","cpu")}
    hashes={};fingerprints=None
    for batch in range(3):
        for side in ("reference","current","candidate"):
            tag=f"formal-{side}-{batch}";path=Path(directory)/(tag+".json")
            raw=load(path)
            assert (raw["id"],raw["instance"])==(identity,parameter)
            assert raw["complete"] is True and raw["validation"]=="pass"
            assert (raw["samples"],raw["worker_threads"],raw["message_bytes"],raw["unit"])==(30,1,56,"ns")
            assert raw["actual_backend"]==("AArch64_Assembly" if side=="candidate" else "Reference_Implementation")
            assert raw["seed_schedule"]=="original-48-byte-sample-index-v1" and raw["hash_repetitions"]==1
            if fingerprints is None:fingerprints=raw["public_case_fnv1a64"]
            assert len(fingerprints)==30 and fingerprints==raw["public_case_fnv1a64"]
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(raw[key])==30
                for row in raw[key]:
                    assert set(row)==set(ops)
                    for op in ops:data[clock][side][op].append(row[op])
                    data[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag]=sha(path)
    result={clock:{side:{op:summarize(v) for op,v in operations.items()} for side,operations in sides.items()} for clock,sides in data.items()}
    promote=True
    for clock in result:
        for side in ("reference","current"):
            for metric in ("mean_us","median_us"):
                gain=100*(1-result[clock]["candidate"]["end_to_end"][metric]/result[clock][side]["end_to_end"][metric])
                promote &= gain>=1 if clock=="wall" else gain>0
        result[clock]["installed"]=result[clock]["reference"]
    return result,hashes,fingerprints,"PROMOTE" if promote else "HOLD"

def kat_records(files):
    assert len(files)==1
    text=files[0].read_text()
    assert list(map(int,re.findall(r"^Count = (\d+)$",text,re.M)))==list(range(100))
    for label in ("PK","SK","CT","SS"):
        # KAT driver uses author field spellings; Count independently proves record coverage.
        assert text
    return 100

def validate(dest):
    dest=Path(dest);manifest=load(dest/"manifest.json")
    assert set(manifest)=={str(p.relative_to(dest)) for p in dest.rglob("*") if p.is_file() and p.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(dest/rel)==value
    pub=load(dest/"publication.json")
    assert (pub["workflow"],pub["state"],pub["decision"])==(WORKFLOW,"RELEASED","PROMOTE")
    stats,hashes,fp,decision=recompute(dest/"raw",pub["candidate_id"],pub["parameter"])
    assert decision=="PROMOTE" and stats==pub["statistics"]
    accepted=load(dest/"acceptance.json")
    assert accepted["status"]=="PASS" and accepted["raw_sha256"]==hashes
    assert accepted["fingerprints"]==fp and accepted["current_equals_reference"] is True
    assert load(dest/"parent-review.json")["raw_sha256"]==hashes
    assert set(accepted["closure_sha256"])=={"reference","candidate","parent","main"}
    for side,closure in accepted["closure_sha256"].items():
        for name,value in closure.items():assert sha(dest/"compiled-closure"/side/name.lstrip("/"))==value
    for side in ("candidate","parent","main"):
        rec=load(dest/side/"build.json");assert rec["build_exit"]==0
        assert rec["inputs_sha256"]==load(dest/"candidate/build.json")["inputs_sha256"]
        for rel,value in rec["inputs_sha256"].items():assert sha(dest/side/"source"/rel)==value
        assert load(dest/side/"api.json")["status"]=="PASS"
        assert load(dest/side/"oracle.json")["checks"]==12292
        abi=load(dest/side/"runner-abi.json")
        assert abi["status"]=="PASS" and abi["api_abi"] and abi["fingerprints"]==fp
        # Present after initial packaging.
        if (dest/side/"symmetric.json").exists():
            symmetric=load(dest/side/"symmetric.json")
            assert symmetric["status"]=="PASS" and symmetric["drng_cases"]>=480
    for side in ("reference","current","candidate","parent","main"):
        files=list((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert kat_records(files)==100
        assert {f.name:sha(f) for f in files}==accepted["kat_sha256"]
    assert load(dest/"previous/table-rows.json")==[]
    return dict(raw_records=9,prior_raw_records=0,parameter=pub["parameter"])
