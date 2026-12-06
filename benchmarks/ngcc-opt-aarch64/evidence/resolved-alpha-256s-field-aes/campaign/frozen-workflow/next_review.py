"""Independent rebuild review and raw-sample recomputation before promotion."""
import json
import math
from pathlib import Path
import re
import shlex
import statistics
import sys
from next_pair import H, R, paths, libraries, run, sha, save

def stats(v):
    a = sorted(v)
    pos = .95*(len(a)-1)
    lo, hi = math.floor(pos), math.ceil(pos)
    return dict(samples=len(v),mean_us=statistics.mean(v)/1000,median_us=statistics.median(v)/1000,
        p95_us=(a[lo]+(a[hi]-a[lo])*(pos-lo))/1000,stdev_us=statistics.stdev(v)/1000,
        min_us=min(v)/1000,max_us=max(v)/1000)

def review(name):
    identity, parameter, lane = paths(name)
    operations = ("hash",) if name.startswith(("thunderxof","mofang","llh","feilian")) else ("keygen","encaps","decaps") if name=="yuanyang2048" or name.startswith("pike") else ("keygen","sign","verify")
    summary, hashes, arrays, cases = {}, {}, {}, {}
    incremental = (name.startswith("phoenix") and lane.name.endswith(("r26","r28","r34","r43"))) or name.startswith(("cedrus","alpha","pike","resolved"))
    for side in (("installed","candidate","current") if incremental else ("installed","candidate")):
        arrays[side]={"wall":[],"cpu":[]}
        for batch in range(3):
            p = lane / (f"incremental-current-{batch}.json" if side=="current" else f"formal-{side}-{batch}.json")
            d = json.loads(p.read_text())
            instance = "YuanYang-KEM" if name=="yuanyang2048" else parameter.replace("-","_") if name.startswith("mofang") else parameter
            assert d["id"]==identity and d["instance"]==instance
            assert d["actual_backend"]==("Reference_Implementation" if side=="installed" else "AArch64_Assembly")
            assert d["validation"]=="pass" and d["complete"] and d["samples"]==30 and d["unit"]=="ns"
            assert d["worker_threads"]==1 and d["message_bytes"]==56
            assert d["seed_schedule"]=="original-48-byte-sample-index-v1"
            if name.startswith(("thunderxof","mofang","llh","feilian")):
                assert d["hash_repetitions"] == 256
                for normalized,elapsed in (("measurements","hash_batch_elapsed_ns"),("cpu_measurements","hash_batch_cpu_elapsed_ns")):
                    assert len(d[elapsed]) == 30
                    for sample,batch_ns in zip(d[normalized],d[elapsed]):
                        assert sample["hash"] == batch_ns / 256
            cases[side,batch]=d["public_case_fnv1a64"]
            assert len(cases[side,batch])==30
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(d[key])==30
                for sample in d[key]:
                    assert set(sample)==set(operations) and all(math.isfinite(v) and v>0 for v in sample.values())
                arrays[side][clock]+=d[key]
            hashes[str(p)]=sha(p)
    for batch in range(3):
        assert all(cases[side,batch]==cases["installed",batch] for side in arrays)
    for clock in ("wall","cpu"):
        summary[clock] = {side:{op:stats([sum(s.values()) if op=="end_to_end" else s[op] for s in arrays[side][clock]]) for op in (*operations,"end_to_end")} for side in arrays}
        summary[clock]["e2e_reduction_percent"]={k:100*(1-summary[clock]["candidate"]["end_to_end"][k+"_us"]/summary[clock]["installed"]["end_to_end"][k+"_us"]) for k in ("mean","median")}
        if incremental:
            summary[clock]["incremental_reduction_percent"]={k:100*(1-summary[clock]["candidate"]["end_to_end"][k+"_us"]/summary[clock]["current"]["end_to_end"][k+"_us"]) for k in ("mean","median")}
    promote = min(summary["wall"]["e2e_reduction_percent"].values())>=1 and min(summary["cpu"]["e2e_reduction_percent"].values())>0
    if incremental:
        promote = promote and min(summary["wall"]["incremental_reduction_percent"].values())>=1 and min(summary["cpu"]["incremental_reduction_percent"].values())>0
    save(lane / "statistics.json",summary)
    save(lane / "timing-review.json",dict(candidate_id=identity,parameter=parameter,decision="PROMOTE" if promote else "HOLD",statistics=summary,raw_sha256=hashes,all_public_checksums_equal=True))
    print(json.dumps(dict(name=name,decision="PROMOTE" if promote else "HOLD",wall=summary["wall"]["e2e_reduction_percent"],cpu=summary["cpu"]["e2e_reduction_percent"],incremental={clock:summary[clock].get("incremental_reduction_percent") for clock in ("wall","cpu")})),flush=True)

def closure(name):
    identity, parameter, lane = paths(name)
    frozen = json.loads((lane / "frozen-inputs.json").read_text())
    assert sha(R / "vendor/ngcc/upstream.json")==frozen["reference_receipt"]
    for rel,digest in frozen["sources"].items(): assert sha(lane / rel)==digest,rel
    dependencies = {}
    for folder in ("candidate","parent"):
        receipt = json.loads((lane / folder / "build" / f"{identity}.build.json").read_text())
        for rel,digest in receipt["inputs_sha256"].items():
            assert sha(lane / "candidate/project" / rel)==digest
            assert sha(Path(receipt["source_snapshot"])/rel)==digest
        cwd = lane / folder / "work" / identity
        index = 0
        for line in (lane / folder / "build" / f"{identity}.build.log").read_text().splitlines():
            if not line.startswith("clang ") or " -c " not in line: continue
            argv = shlex.split(line)
            argv.remove("-c")
            out = argv.index("-o")
            del argv[out:out+2]
            tag = f"dependency-{folder}-{index}"
            run(lane,tag,[*argv,"-M","-MT","proof"],cwd)
            text = (lane / (tag+".log")).read_text().replace("\\\n","")
            rules = re.split(r"(?:^|\n)[^\n:]+:\s*",text)
            for rule in rules[1:]:
                for item in shlex.split(rule):
                    p = Path(item)
                    p = (p if p.is_absolute() else cwd / p).resolve()
                    if p.is_file():
                        dependencies[str(p)] = sha(p)
            index+=1
        assert index>0
    save(lane / "dependency-closure.json",dependencies)
    a,b = [json.loads((lane / folder / "build" / f"{identity}.build.json").read_text()) for folder in ("candidate","parent")]
    assert a["inputs_sha256"]==b["inputs_sha256"]
    for k in ("compile_flags","cxxflags","assembly_flags"):
        assert a[k]==b[k]
    libs = [libraries(name)[1],lane / "parent/build/modules" / identity / "lib" / f"lib{parameter}.so"]
    for side,lib in zip(("candidate","parent"),libs):
        run(lane,side+"-symbols",["nm","-g",lib])
        run(lane,side+"-dependencies",["otool","-L",lib])
    symbols = lambda side:sorted(tuple(line.split()[-2:]) for line in (lane/(side+"-symbols.log")).read_text().splitlines() if line.strip())
    deps = lambda side:sorted(line.strip() for line in (lane/(side+"-dependencies.log")).read_text().splitlines()[1:] if line.strip())
    assert symbols("candidate")==symbols("parent")
    assert deps("candidate")==deps("parent")
    for side in ("candidate","parent"):
        api = json.loads((lane / ("api-"+side+"-bound.json")).read_text())
        assert api["status"]=="PASS" and api["integer_checks"]>0
        assert json.loads((lane / ("abi-"+side+".exit.json")).read_text())["exit"]==0
    save(lane / "parent-verification.json",dict(status="PASS",source_inputs_equal_accepted=True,normal_flags_equal=True,
        exports_equal=True,undefined_symbols_equal=True,native_dependencies_equal=True,
        libraries=[dict(path=str(p),sha256=sha(p)) for p in libs],dependency_count=len(dependencies)))
    print(json.dumps(dict(name=name,status="PASS",source_files=len(dependencies))),flush=True)

if __name__ == "__main__":
    action,name = sys.argv[1:]
    {"timing":review,"closure":closure}[action](name)
