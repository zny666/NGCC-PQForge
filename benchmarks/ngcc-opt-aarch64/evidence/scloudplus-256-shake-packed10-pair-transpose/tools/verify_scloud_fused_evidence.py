"""Read-only audit of Scloud fused squeeze samples and sealed release inputs."""
import gzip
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

WORKFLOW="kem-scloud-fused-squeeze"
OPS=("keygen","encaps","decaps","end_to_end")
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):
    return json.loads(Path(path).read_text())
def summarize(values):
    assert len(values)==90 and all(math.isfinite(v) and v>0 for v in values)
    ordered=sorted(values);pos=89*.95;i=int(pos)
    return dict(samples=90,mean_us=statistics.mean(values)/1000,median_us=statistics.median(values)/1000,
        p95_us=(ordered[i]+(ordered[i+1]-ordered[i])*(pos-i))/1000,stdev_us=statistics.stdev(values)/1000,
        min_us=ordered[0]/1000,max_us=ordered[-1]/1000)
def recompute(directory,identity,parameter):
    assert identity=="kem-35" and parameter.startswith("Scloudplus-")
    arrays={clock:{side:{op:[] for op in OPS} for side in ("reference","current","candidate")} for clock in ("wall","cpu")}
    hashes={};fp=None
    for side in ("reference","current","candidate"):
        for batch in range(3):
            tag=f"formal-{side}-{batch}";path=Path(directory)/(tag+".json");raw=load(path)
            assert (raw["id"],raw["instance"])==(identity,parameter)
            assert raw["complete"] is True and raw["validation"]=="pass"
            assert (raw["samples"],raw["worker_threads"],raw["message_bytes"],raw["unit"],raw["hash_repetitions"])==(30,1,56,"ns",1)
            assert raw["actual_backend"]==("Reference_Implementation" if side=="reference" else "AArch64_Assembly")
            assert raw["seed_schedule"]=="original-48-byte-sample-index-v1"
            if fp is None:fp=raw["public_case_fnv1a64"]
            assert len(fp)==30 and fp==raw["public_case_fnv1a64"]
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(raw[key])==30
                for row in raw[key]:
                    assert set(row)==set(OPS[:-1])
                    for op in OPS[:-1]:arrays[clock][side][op].append(row[op])
                    arrays[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag]=sha(path)
    result={clock:{side:{op:summarize(v) for op,v in rows.items()} for side,rows in sides.items()} for clock,sides in arrays.items()}
    promote=True
    for clock in result:
        for side in ("reference","current"):
            for metric in ("mean_us","median_us"):
                gain=100*(1-result[clock]["candidate"]["end_to_end"][metric]/result[clock][side]["end_to_end"][metric])
                promote &= gain>=1 if clock=="wall" else gain>0
        result[clock]["installed"]=result[clock]["current"]
    return result,hashes,fp,"PROMOTE" if promote else "HOLD"

def validate(directory):
    d=Path(directory);manifest=load(d/"manifest.json")
    assert set(manifest)=={str(p.relative_to(d)) for p in d.rglob("*") if p.is_file() and p.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(d/rel)==value,rel
    pub=load(d/"publication.json")
    assert (pub["workflow"],pub["state"],pub["decision"])==(WORKFLOW,"RELEASED","PROMOTE")
    st,hashes,fp,decision=recompute(d/"raw",pub["candidate_id"],pub["parameter"])
    assert decision=="PROMOTE" and st==pub["statistics"]
    a=load(d/"acceptance.json")
    assert a["status"]=="PASS" and a["actual_main_verified"]
    assert a["statistics"]==st and a["raw_sha256"]==hashes and a["fingerprints"]==fp
    assert load(d/"parent-review.json")["raw_sha256"]==hashes
    assert set(a["closures"])=={"reference","current","candidate","parent","main"}
    for side,closure in a["closures"].items():
        for path,value in closure.items():assert sha(d/"compiled-closure"/side/path.lstrip("/"))==value
    candidate=load(d/"candidate/build.json")
    for side in ("current","candidate","parent","main"):
        build=load(d/side/"build.json")
        assert build["build_exit"]==0 and build["modules"][0]["sha256"]==a["modules"][side]
        for rel,value in build["inputs_sha256"].items():assert sha(d/side/"source"/rel)==value
        if side in ("parent","main"):assert build["inputs_sha256"]==candidate["inputs_sha256"]
        assert a["normalized_flags"][side]==a["normalized_flags"]["candidate"]
        replay=load(d/side/"replay.json")
        assert replay["status"]=="PASS" and replay["module_sha256"]==a["modules"][side]
        assert replay["reference_sha256"]==a["modules"]["reference"] and replay["fingerprints"]==fp
        assert replay["rng165"] and len(replay["records"])==30
        bridge=load(d/side/"hash-bridge.json")
        assert bridge["status"]=="PASS" and bridge["module_sha256"]==a["modules"][side]
        assert bridge["checks"]==11267 and bridge["independent_hashlib"] and bridge["exact_page_bounds"] and bridge["overlap_copy_order"] and bridge["abi"]
    for side in ("reference","current","candidate","parent","main"):
        kat=load(d/"generated-kat"/side/"receipt.json")
        assert kat["status"]=="pass" and kat["exit_code"]==0 and kat["module_sha256"]==a["modules"][side]
        assert kat["generated_sha256"]==a["full_kat_sha256"]
    for name,value in a["full_kat_sha256"].items():
        content=gzip.decompress((d/"generated-kat/shared"/(name+".gz")).read_bytes())
        assert hashlib.sha256(content).hexdigest()==value
        submitted=gzip.decompress((d/"submitted-kat"/(name+".gz")).read_bytes())
        assert content==submitted and hashlib.sha256(submitted).hexdigest()==a["submitted_kat_sha256"][name]
        assert re.findall(rb"^Count = (\d+)$",content,re.M)==[str(i).encode() for i in range(10)]
    rows=load(d/"previous/table-rows.json");assert len(rows)==4
    records=load(d/"previous/results.json")
    entry=next(r for r in records["results"] if r["parameter"]==pub["parameter"])
    arrays={op:[] for op in OPS}
    for rec in entry["records"]:
        path=d/"previous/raw"/Path(rec["raw"]).name
        assert sha(path)==rec["sha256"]
        if rec["kind"]!="optimized":continue
        raw=load(path);assert raw["complete"] and raw["validation"]=="pass"
        for sample in raw["measurements"]:
            for op in OPS[:-1]:arrays[op].append(sample[op])
            arrays["end_to_end"].append(sum(sample.values()))
    for row in rows:
        stat=summarize(arrays[row["operation"]])
        for key in ("mean_us","median_us"):assert abs(float(row[key])-stat[key])<1.1e-6
    return dict(parameter=pub["parameter"],raw_records=9,prior_raw_records=len(entry["records"]))
if __name__=="__main__":
    import sys
    print(json.dumps(validate(sys.argv[1]),indent=2))
