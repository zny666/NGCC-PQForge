"""Independent full API sample and sealed C Hash refinement validator."""
from next_hash_direct_report_evidence import raw_check,summary
from next_coverage_report import sha,load
from pathlib import Path
import math

WORKFLOW="hash-fused-lookup"


def recompute(directory,identity,p):
    directory=Path(directory);arrays={clock:{side:[] for side in ("reference","current","candidate")} for clock in ("wall","cpu")}
    hashes={};fingerprints=None
    for side in ("reference","current","candidate"):
        for batch in range(3):
            tag=f"formal-{side}-{batch}";path=directory/(tag+".json");raw=load(path)
            raw_check(raw,identity,p,side=="reference")
            assert raw["hash_repetitions"]==256
            if fingerprints is None:fingerprints=raw["public_case_fnv1a64"]
            assert raw["public_case_fnv1a64"]==fingerprints
            for clock,key,total in (("wall","measurements","hash_batch_elapsed_ns"),("cpu","cpu_measurements","hash_batch_cpu_elapsed_ns")):
                assert len(raw[total])==30
                for row,elapsed in zip(raw[key],raw[total]):
                    assert row["hash"]==elapsed/256 and math.isfinite(elapsed) and elapsed>0
                    arrays[clock][side].append(row["hash"])
            hashes[tag]=sha(path)
    stats={clock:{side:{"hash":summary(v),"end_to_end":summary(v)} for side,v in sides.items()} for clock,sides in arrays.items()}
    promote=all((1-stats[clock]["candidate"]["end_to_end"][metric]/stats[clock][side]["end_to_end"][metric])*100 >= (1 if clock=="wall" else 1e-12)
                for clock in stats for side in ("reference","current") for metric in ("mean_us","median_us"))
    for clock in stats:stats[clock]["installed"]=stats[clock]["reference"]
    return stats,hashes,fingerprints,"PROMOTE" if promote else "HOLD"


def validate(dest):
    dest=Path(dest);manifest=load(dest/"manifest.json")
    assert set(manifest)=={str(f.relative_to(dest)) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(dest/rel)==value,rel
    pub=load(dest/"publication.json");p=pub["parameter"]
    assert (pub["workflow"],pub["state"],pub["decision"])==(WORKFLOW,"RELEASED","PROMOTE")
    assert pub["candidate_id"]=="hash-03" and p in ("CHash_512","CHash_1024")
    stats,hashes,fp,decision=recompute(dest/"raw",pub["candidate_id"],p)
    accepted=load(dest/"acceptance.json")
    assert decision=="PROMOTE" and pub["statistics"]==accepted["statistics"]==stats
    assert accepted["raw_sha256"]==hashes and accepted["fingerprints"]==fp
    assert accepted["actual_main_verified"] and accepted["reference_flags_equal"]
    assert set(accepted["closure_sha256"])=={"reference","current","candidate","parent","main"}
    for side,closure in accepted["closure_sha256"].items():
        for name,value in closure.items():assert sha(dest/"compiled-closure"/side/name.lstrip("/"))==value
    for side in ("current","candidate","parent","main"):
        build=load(dest/side/"build.json");api=load(dest/side/"api.json")
        assert build["build_exit"]==0 and api["status"]=="PASS"
        assert api["libraries"][side]==build["modules"][0]["sha256"]
        assert api["runner_fingerprints"]==fp and api["integer_records"] and api["overlap_checks"]==513
        for rel,value in build["inputs_sha256"].items():assert sha(dest/side/"source"/rel)==value
        if side!="current":
            assert build["inputs_sha256"]==load(dest/"candidate/build.json")["inputs_sha256"]
            extra=load(dest/side/"xof-kernel.json")
            assert extra["status"]=="PASS" and extra["xof_checks"]==42 and extra["library_sha256"]==build["modules"][0]["sha256"]
    for side in ("reference","current","candidate","parent","main"):
        files=list((dest/"generated-kat"/side).glob("KAT_*.txt"))
        assert {f.name:sha(f) for f in files}==accepted["kat_sha256"]
    for tag,value in hashes.items():
        assert load(dest/"runner-replay"/(tag+".exit.json"))["exit"]==0
        argv=load(dest/"runner-replay"/(tag+".command.json"))["argv"]
        assert argv[1]=="speed-cpu" and argv[3]=="30" and argv[5:]==["56","256"]
    previous=load(dest/"previous/table-rows.json")
    prior=load(dest/"previous/evidence/prior-record.json")
    assert prior["status"]=="PASS" and prior["prior_table_rows"]==previous
    assert len(previous)==2 and len(prior["raw_sha256"])==6
    old_arrays={side:[] for side in ("baseline","optimized")}
    old_fp={}
    for absolute,value in prior["raw_sha256"].items():
        candidates=[f for f in (dest/"previous/evidence").rglob("*.json") if sha(f)==value]
        assert len(candidates)==1
        raw=load(candidates[0]);reference=raw["actual_backend"]=="Reference_Implementation"
        raw_check(raw,pub["candidate_id"],p,reference)
        side="baseline" if reference else "optimized"
        old_arrays[side].extend(r["hash"] for r in raw["measurements"])
        old_fp.setdefault(side,[]).append(raw["public_case_fnv1a64"])
    assert all(v==old_fp["baseline"][0] for arr in old_fp.values() for v in arr)
    old_stats={s:summary(v) for s,v in old_arrays.items()}
    for row in previous:
        for key in ("mean_us","median_us"):assert abs(float(row[key])-old_stats["optimized"][key])<1.1e-6
    return dict(status="PASS",parameter=p,raw_records=9,prior_raw_records=6)
