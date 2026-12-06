"""Independent raw audit of every shared MOZI parameter; seal HOLD evidence."""
from next_pair import H,R,C,budget,save,sha
import next_mozi_corrected as corrected
import csv
import fcntl
import json
import math
from pathlib import Path
import shutil
import statistics

def main():
    t=corrected.TRIAL;t.frozen()
    complete=json.loads((t.lane/"cohort-completed.json").read_text())
    assert complete["status"]=="PASS"
    computed={}
    for p in t.parameters:
        work=t.lane/p
        review=json.loads((work/"timing-review.json").read_text())
        api=json.loads((work/"api-candidate.json").read_text())
        arrays={clock:{side:[] for side in ("reference","current","candidate")} for clock in ("wall","cpu")}
        for side in ("reference","current","candidate"):
            assert api["libraries"][side]==sha(t.module(p,side))
            for batch in range(3):
                tag=f"formal-{side}-{batch}"
                path=work/(tag+".json");raw=json.loads(path.read_text())
                assert sha(path)==review["raw_sha256"][tag]
                assert raw["id"]=="hash-20" and raw["instance"]==p
                assert raw["samples"]==30 and raw["worker_threads"]==1
                assert raw["unit"]=="ns" and raw["message_bytes"]==56 and raw["hash_repetitions"]==256
                assert raw["seed_schedule"]=="original-48-byte-sample-index-v1"
                assert raw["complete"] is True and raw["validation"]=="pass"
                assert raw["actual_backend"]==("Reference_Implementation" if side=="reference" else "AArch64_Assembly")
                assert raw["public_case_fnv1a64"]==api["runner_fingerprints"]
                assert json.loads((work/(tag+".exit.json")).read_text())["exit"]==0
                assert json.loads((work/(tag+".command.json")).read_text())["argv"]==list(map(str,[
                    t.lane/"timing-runner","speed-cpu",t.module(p,side),"30",path,"56","256"]))
                for clock,key,totalkey in (("wall","measurements","hash_batch_elapsed_ns"),
                                          ("cpu","cpu_measurements","hash_batch_cpu_elapsed_ns")):
                    assert len(raw[key])==len(raw[totalkey])==30
                    for row,total in zip(raw[key],raw[totalkey]):
                        assert set(row)=={"hash"} and math.isfinite(total) and total>0
                        assert row["hash"]==total/256
                        arrays[clock][side].append(row["hash"])
            files=sorted((work/("kat-"+side)).glob("KAT_*.txt"))
            assert len(files)==2
            assert {f.name:sha(f) for f in files}==json.loads((work/"kat-reference-hashes.json").read_text())
        stats={};accept=True
        for clock,values in arrays.items():
            assert all(len(v)==90 for v in values.values())
            numbers={side:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for side,v in values.items()}
            gains={side:{m:100*(1-numbers["candidate"][m]/numbers[side][m]) for m in ("mean_ns","median_ns")} for side in ("reference","current")}
            assert numbers==review["statistics"][clock]["statistics"]
            for side,row in gains.items():
                for metric,value in row.items():
                    assert math.isclose(value,review["statistics"][clock]["reductions_percent"][side][metric],abs_tol=1e-10)
                    accept &= value>=1 if clock=="wall" else value>0
            stats[clock]=dict(statistics=numbers,reductions_percent=gains)
        decision="PROMOTE" if accept else "HOLD"
        assert decision==review["decision"]==complete["decisions"][p]
        computed[p]=dict(decision=decision,statistics=stats,raw_sha256=review["raw_sha256"])
        for side in ("current","candidate"):
            receipt=json.loads((t.lane/side/p/"build/hash-20.build.json").read_text())
            assert receipt["build_exit"]==0 and len(receipt["modules"])==1
            assert receipt["modules"][0]["sha256"]==sha(t.module(p,side))
            for rel,value in receipt["inputs_sha256"].items():
                assert sha(t.lane/side/"project"/rel)==sha(Path(receipt["source_snapshot"])/rel)==value
    shared="PROMOTE" if all(v["decision"]=="PROMOTE" for v in computed.values()) else "HOLD"
    assert shared==complete["shared_decision"]
    save(t.lane/"independent-raw-audit.json",dict(status="PASS",shared_decision=shared,
        parameters=computed,raw_records=90,total_samples=2700,helper_sha256=sha(__file__)))
    if shared=="PROMOTE":
        print("MOZI RAW AUDIT ALL PROMOTE; RELEASE GATES STILL REQUIRED",flush=True)
        return
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        frozen=json.loads((t.lane/"frozen-inputs.json").read_text())
        for rel in frozen["changed_sources"]:
            assert sha(R/rel)==sha(t.lane/"current/project"/rel)
        previous=json.loads((t.lane/"previous-table-rows.json").read_text())
        with (R/"benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as f:
            assert [row for row in csv.DictReader(f) if row["candidate_id"]=="hash-20" and row["parameter"] in t.parameters]==previous
        dest=R/"benchmarks/ngcc-opt-aarch64/evidence/mozi-fused-api-attempt"
        dest.mkdir()
        def copy(source,target):
            assert source.suffix not in (".so",".dylib",".o",".a",".pyc")
            target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
            assert sha(target)==sha(source)
        for filename in ("cohort-completed.json","frozen-inputs.json","runner-freeze.json",
            "previous-table-rows.json","feature-correction.json","independent-raw-audit.json"):
            copy(t.lane/filename,dest/filename)
        for p in t.parameters:
            work=t.lane/p
            for f in work.iterdir():
                if f.is_file() and f.suffix in (".json",".log"):copy(f,dest/"parameters"/p/f.name)
            for side in ("reference","current","candidate"):
                for f in (work/("kat-"+side)).glob("KAT_*.txt"):
                    copy(f,dest/"parameters"/p/("kat-"+side)/f.name)
            for side in ("current","candidate"):
                recpath=t.lane/side/p/"build/hash-20.build.json"
                copy(recpath,dest/"parameters"/p/side/"build.json")
                copy(recpath.with_suffix(".log"),dest/"parameters"/p/side/"build.log")
                receipt=json.loads(recpath.read_text())
                for rel in receipt["inputs_sha256"]:
                    copy(Path(receipt["source_snapshot"])/rel,dest/"parameters"/p/side/"source"/rel)
        for f in (t.lane/"screen").iterdir():
            if f.suffix in (".json",".log",".S",".c"):copy(f,dest/"screen"/f.name)
        for f in t.lane.glob("next_*.py"):copy(f,dest/"tools"/f.name)
        copy(Path(__file__),dest/"tools"/Path(__file__).name)
        prior=C/"mozi-fused-r100"
        for name in ("frozen-inputs.json","next_mozi_trial.py"):
            copy(prior/name,dest/"feature-correction/prior"/name)
        save(dest/"decision.json",dict(status="PASS",decision="HOLD",shared_assembly=True,
            all_parameters_checked=True,source_unchanged=True,table_unchanged=True,raw_records=90))
        (dest/"README.md").write_text("""# MOZI 三输入异或融合完整 API 尝试

六处三输入异或融合通过独立 GF(16) 矩阵模型、ABI、别名与保护页检查。
十个参数全部完成完整 Hash/XOF API、非整字节、跨块、重叠、RNG 和生成 KAT 比较。
每个参数参考、冻结当前与候选各三批 30 样本，原始 90 份测量经独立复算。
共享汇编要求全部参数达到完整 API 收益门槛，本次整组判为 HOLD。
每个参数的具体收益与决定见 independent-raw-audit.json。当前源码与对比行保持不变。
平台特性字段纠正过程与先前冻结输入已保留；本次仅测试 MOZI。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"})
        for rel,value in json.loads((dest/"manifest.json").read_text()).items():assert sha(dest/rel)==value
    save(t.lane/"hold-archived.json",dict(status="PASS",decision="HOLD",archive=str(dest)))
    print("MOZI SHARED FULL API HOLD SEALED",flush=True)

if __name__=="__main__":
    with budget.slot():main()
