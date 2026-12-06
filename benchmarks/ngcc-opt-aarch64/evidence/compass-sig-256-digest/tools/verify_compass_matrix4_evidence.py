"""Read-only audit of a sealed COMPASS matrix4 release and its native samples."""
import hashlib
import json
import math
import statistics
from pathlib import Path

WORKFLOW="kem-compass-matrix4"
OPS=("keygen","encaps","decaps","end_to_end")
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):
    return json.loads(Path(path).read_text())
def summarize(values):
    assert len(values)==90 and all(math.isfinite(v) and v>0 for v in values)
    ordered=sorted(values)
    return dict(samples=90,mean_us=statistics.mean(values)/1000,
                median_us=statistics.median(values)/1000,
                p95_us=(ordered[84]+(ordered[85]-ordered[84])*.55)/1000,
                stdev_us=statistics.stdev(values)/1000,
                min_us=ordered[0]/1000,max_us=ordered[-1]/1000)
def recompute(directory,identity,parameter):
    assert identity=="kem-11" and parameter in tuple(f"COMPASS-KEM-{n}" for n in (128,256,384,512))
    arrays={clock:{side:{op:[] for op in OPS} for side in ("reference","current","candidate")} for clock in ("wall","cpu")}
    hashes={};fingerprints=None
    for side in ("reference","current","candidate"):
        for batch in range(3):
            tag=f"formal-{side}-{batch}";path=Path(directory)/(tag+".json");raw=load(path)
            assert (raw["id"],raw["instance"])==(identity,parameter)
            assert raw["complete"] is True and raw["validation"]=="pass"
            assert (raw["samples"],raw["worker_threads"],raw["message_bytes"],raw["unit"],raw["hash_repetitions"])==(30,1,56,"ns",1)
            assert raw["actual_backend"]==("Reference_Implementation" if side=="reference" else "AArch64_Assembly")
            assert raw["seed_schedule"]=="original-48-byte-sample-index-v1"
            if fingerprints is None:fingerprints=raw["public_case_fnv1a64"]
            assert len(fingerprints)==30 and fingerprints==raw["public_case_fnv1a64"]
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(raw[key])==30
                for row in raw[key]:
                    assert set(row)==set(OPS[:-1])
                    for op in OPS[:-1]:arrays[clock][side][op].append(row[op])
                    arrays[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag]=sha(path)
    result={clock:{side:{op:summarize(v) for op,v in rows.items()} for side,rows in sides.items()} for clock,sides in arrays.items()}
    promote=True
    for clock,values in result.items():
        for side in ("reference","current"):
            for metric in ("mean_us","median_us"):
                reduction=100*(1-values["candidate"]["end_to_end"][metric]/values[side]["end_to_end"][metric])
                promote &= reduction>=1 if clock=="wall" else reduction>0
        values["installed"]=values["current"]
    return result,hashes,fingerprints,"PROMOTE" if promote else "HOLD"
def validate(directory, workflow=WORKFLOW, previous_validator=None):
    d=Path(directory);manifest=load(d/"manifest.json")
    assert set(manifest)=={str(p.relative_to(d)) for p in d.rglob("*") if p.is_file() and p.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(d/rel)==value,rel
    pub=load(d/"publication.json")
    assert (pub["workflow"],pub["state"],pub["decision"])==(workflow,"RELEASED","PROMOTE")
    stats,hashes,fp,decision=recompute(d/"raw",pub["candidate_id"],pub["parameter"])
    assert decision=="PROMOTE" and stats==pub["statistics"]
    a=load(d/"acceptance.json")
    assert a["status"]=="PASS" and a["actual_main_verified"]
    assert a["raw_sha256"]==hashes and a["statistics"]==stats and a["fingerprints"]==fp
    assert load(d/"parent-review.json")["raw_sha256"]==hashes
    assert set(a["closures"])=={"reference","current","candidate","parent","main"}
    for side,closure in a["closures"].items():
        for path,value in closure.items():assert sha(d/"compiled-closure"/side/path.lstrip("/"))==value
    candidate=load(d/"candidate/build.json")
    for side in ("current","candidate","parent","main"):
        build=load(d/side/"build.json")
        assert build["build_exit"]==0 and build["modules"][0]["sha256"]==a["modules"][side]
        for rel,value in build["inputs_sha256"].items():assert sha(d/side/"source"/rel)==value
        if side=="parent":assert build["inputs_sha256"]==candidate["inputs_sha256"]
        assert a["normalized_flags"][side]==a["normalized_flags"]["candidate"]
    for side in ("candidate","parent","main"):
        assert "PASS:" in (d/side/"stream.log").read_text()
        assert load(d/side/"independent.exit.json")["exit"]==0
        assert sha(d/side/"transcript.bin")==a["transcript_sha256"]
    for side in ("reference","current","candidate","parent","main"):
        kat=load(d/"generated-kat"/side/"receipt.json")
        assert kat["status"]=="pass" and kat["exit_code"]==0
        assert kat["module_sha256"]==a["modules"][side]
        files={p.name:sha(p) for p in (d/"generated-kat"/side).glob("KAT_*.txt")}
        assert files==a["full_kat_sha256"]==kat["generated_sha256"]
    if previous_validator is not None:
        return previous_validator(d,pub)
    old=load(d/"previous/table-rows.json")
    assert len(old)==4
    rows={op:[] for op in OPS}
    records=load(d/"previous/results.json")
    entry=next(x for x in records["results"] if x["parameter"]==pub["parameter"])
    for record in entry["records"]:
        path=d/"previous/raw"/Path(record["raw"]).name
        assert sha(path)==record["sha256"]
        if record["kind"]!="optimized":continue
        raw=load(path);assert raw["complete"] and raw["validation"]=="pass"
        for sample in raw["measurements"]:
            for op in OPS[:-1]:rows[op].append(sample[op])
            rows["end_to_end"].append(sum(sample.values()))
    for row in old:
        st=summarize(rows[row["operation"]])
        for metric in ("mean_us","median_us"):assert abs(float(row[metric])-st[metric])<1.1e-6
    return dict(parameter=pub["parameter"],raw_records=9,prior_raw_records=len(entry["records"]))

if __name__=="__main__":
    import sys
    print(json.dumps(validate(sys.argv[1]),indent=2))
