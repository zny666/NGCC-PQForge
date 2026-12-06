"""Independent validation of sealed new-coverage source and sample archives."""
import hashlib
import json
import math
from pathlib import Path
import statistics

WORKFLOW="hash-new-coverage"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_text())


def stats(values):
    assert len(values)==90 and all(math.isfinite(v) and v>0 for v in values)
    ordered=sorted(values)
    pos=.95*(len(values)-1)
    lo=int(pos)
    return dict(samples=90,mean_us=statistics.mean(values)/1000,
        median_us=statistics.median(values)/1000,
        p95_us=(ordered[lo]+(ordered[lo+1]-ordered[lo])*(pos-lo))/1000,
        stdev_us=statistics.stdev(values)/1000,min_us=min(values)/1000,max_us=max(values)/1000)


def recompute(directory,identity,parameter):
    directory=Path(directory)
    arrays={clock:{side:[] for side in ("reference","current","candidate")}
            for clock in ("wall","cpu")}
    hashes={}
    fingerprints=None
    for side in ("reference","current","candidate"):
        for batch in range(3):
            tag=f"formal-{side}-{batch}"
            path=directory/(tag+".json")
            raw=load(path)
            assert (raw["id"],raw["instance"])==(identity,parameter)
            assert raw["actual_backend"]==("AArch64_Assembly" if side=="candidate" else "Reference_Implementation")
            assert raw["validation"]=="pass" and raw["complete"] is True
            assert (raw["samples"],raw["message_bytes"],raw["hash_repetitions"],raw["worker_threads"])==(30,56,256,1)
            assert raw["unit"]=="ns" and raw["seed_schedule"]=="original-48-byte-sample-index-v1"
            if fingerprints is None:
                fingerprints=raw["public_case_fnv1a64"]
            assert len(fingerprints)==30 and raw["public_case_fnv1a64"]==fingerprints
            for clock,key,total in (("wall","measurements","hash_batch_elapsed_ns"),
                                    ("cpu","cpu_measurements","hash_batch_cpu_elapsed_ns")):
                assert len(raw[key])==len(raw[total])==30
                for row,elapsed in zip(raw[key],raw[total]):
                    assert set(row)=={"hash"} and row["hash"]==elapsed/256
                    arrays[clock][side].append(row["hash"])
            hashes[tag]=sha(path)
    result={clock:{side:{"end_to_end":stats(v),"hash":stats(v)} for side,v in sides.items()}
            for clock,sides in arrays.items()}
    promote=all((1-result[clock]["candidate"]["end_to_end"][metric]/
                 result[clock][side]["end_to_end"][metric])*100 >= (1 if clock=="wall" else 1e-12)
                for clock in arrays for side in ("reference","current") for metric in ("mean_us","median_us"))
    for clock in result:
        result[clock]["installed"]=result[clock]["reference"]
    return result,hashes,fingerprints,"PROMOTE" if promote else "HOLD"


def validate(dest):
    dest=Path(dest)
    manifest=load(dest/"manifest.json")
    assert set(manifest)=={str(p.relative_to(dest)) for p in dest.rglob("*")
                          if p.is_file() and p.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(dest/rel)==value,rel
    pub=load(dest/"publication.json")
    assert pub["workflow"]==WORKFLOW and pub["state"]=="RELEASED" and pub["decision"]=="PROMOTE"
    identity,p=pub["candidate_id"],pub["parameter"]
    statistics_,hashes,fingerprints,decision=recompute(dest/"raw",identity,p)
    assert statistics_==pub["statistics"] and decision=="PROMOTE"
    assert load(dest/"parent-review.json")["raw_sha256"]==hashes
    acceptance=load(dest/"acceptance.json")
    assert acceptance["status"]=="PASS" and acceptance["raw_sha256"]==hashes
    assert acceptance["fingerprints"]==fingerprints
    assert acceptance["current_equals_reference"] is True
    assert set(acceptance["closure_sha256"])=={"reference","candidate","parent","main"}
    for side,closure in acceptance["closure_sha256"].items():
        for absolute,value in closure.items():
            assert sha(dest/"compiled-closure"/side/absolute.lstrip("/"))==value
    for side in ("candidate","parent","main"):
        receipt=load(dest/side/"build.json")
        assert receipt["build_exit"]==0
        for rel,value in receipt["inputs_sha256"].items():
            assert sha(dest/side/"source"/rel)==value
        assert receipt["inputs_sha256"]==load(dest/"candidate/build.json")["inputs_sha256"]
        api=load(dest/side/"api.json")
        assert api["status"]=="PASS"
        if (dest/side/"oracle.json").exists():
            assert load(dest/side/"oracle.json")["status"]=="PASS"
        replay=load(dest/side/"runner-abi.json")
        assert replay["status"]=="PASS" and replay["fingerprints"]==fingerprints and replay["api_abi"]
    for side in ("reference","current","candidate","parent","main"):
        files=list((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert {f.name:sha(f) for f in files}==acceptance["kat_sha256"]
    assert load(dest/"previous/table-rows.json")==[]
    return dict(raw_records=9,prior_raw_records=0,parameter=p)
