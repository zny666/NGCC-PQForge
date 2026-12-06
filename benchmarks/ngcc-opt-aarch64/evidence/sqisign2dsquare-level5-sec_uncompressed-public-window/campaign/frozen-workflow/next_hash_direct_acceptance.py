"""Independent raw arithmetic, native ABI, dependency and prior evidence gate."""
import ctypes as CT
import importlib
import json
import math
from pathlib import Path
import re
import shlex
import statistics
import sys
from next_pair import H,R,C,budget,run,save,sha
from next_guarded_region import EndRegion
from next_hash_tail_prior_archive import collect

KINDS = {"llhshort":"next_llh_direct_tail_trial",
         "llhwide":"next_llh_wide_trial",
         "eijen":"next_eijen_direct_trial"}

def selected(kind,parameter):
    mod = importlib.import_module(KINDS[kind])
    assert parameter in mod.PARAMETERS
    trial = mod.TRIAL
    assert json.loads((trial.lane/"cohort-completed.json").read_text())["status"] == "PASS"
    trial.frozen()
    return mod,trial

def dependencies(target,tag,lines,cwd):
    result,index = {},0
    for line in lines:
        if not line.startswith("clang ") or " -c " not in line:
            continue
        argv = shlex.split(line)
        argv.remove("-c")
        i = argv.index("-o")
        del argv[i:i+2]
        name = tag+"-"+str(index)
        run(target,name,[*argv,"-M","-MT","proof"],cwd)
        text = (target/(name+".log")).read_text().replace("\\\n","")
        for rule in re.split(r"(?:^|\n)[^\n:]+:\s*",text)[1:]:
            for item in shlex.split(rule):
                p = Path(item)
                p = (p if p.is_absolute() else cwd/p).resolve()
                assert p.is_file(),str(p)
                result[str(p)] = sha(p)
        index += 1
    assert index and result
    save(target/(tag+".json"),result)
    return result

def audit(kind,parameter):
    mod,trial = selected(kind,parameter)
    lane,identity = trial.lane,trial.identity
    work = lane/parameter
    target = work/"release-acceptance"
    target.mkdir()
    review = json.loads((work/"timing-review.json").read_text())
    api = json.loads((work/"api-candidate.json").read_text())
    assert api["status"] == "PASS"
    arrays = {clock:{side:[] for side in ("reference","current","candidate")} for clock in ("wall","cpu")}
    raw_hashes = {}
    for side in ("reference","current","candidate"):
        assert api["libraries"][side] == sha(trial.module(parameter,side))
        for batch in range(3):
            tag = f"formal-{side}-{batch}"
            path = work/(tag+".json")
            raw_hashes[tag] = sha(path)
            assert raw_hashes[tag] == review["raw_sha256"][tag]
            raw = json.loads(path.read_text())
            assert json.loads((work/(tag+".exit.json")).read_text())["exit"] == 0
            assert json.loads((work/(tag+".command.json")).read_text())["argv"] == list(map(str,[
                lane/"timing-runner","speed-cpu",trial.module(parameter,side),"30",path,"56","256"]))
            assert (raw["id"],raw["instance"]) == (identity,parameter)
            assert raw["actual_backend"] == ("Reference_Implementation" if side == "reference" else "AArch64_Assembly")
            assert raw["complete"] and raw["validation"] == "pass"
            assert raw["samples"] == 30 and raw["worker_threads"] == 1 and raw["unit"] == "ns"
            assert raw["hash_repetitions"] == 256 and raw["message_bytes"] == 56
            assert raw["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert raw["public_case_fnv1a64"] == api["runner_fingerprints"]
            for clock,key,total_key in (("wall","measurements","hash_batch_elapsed_ns"),
                                        ("cpu","cpu_measurements","hash_batch_cpu_elapsed_ns")):
                assert len(raw[key]) == len(raw[total_key]) == 30
                for row,total in zip(raw[key],raw[total_key]):
                    assert set(row) == {"hash"} and math.isfinite(total) and total > 0
                    assert row["hash"] == total/256
                    arrays[clock][side].append(row["hash"])
    stats,reduce,accept = {},{},True
    for clock,sides in arrays.items():
        stats[clock] = {}
        for side,values in sides.items():
            assert len(values) == 90
            ordered = sorted(values)
            pos = .95*(len(values)-1)
            lo = int(pos)
            p95 = ordered[lo]+(ordered[lo+1]-ordered[lo])*(pos-lo)
            stats[clock][side] = dict(mean_us=statistics.mean(values)/1000,
                median_us=statistics.median(values)/1000,p95_us=p95/1000,
                stdev_us=statistics.stdev(values)/1000,min_us=min(values)/1000,
                max_us=max(values)/1000,samples=90)
        reduce[clock] = {}
        for side in ("reference","current"):
            reduce[clock][side] = {}
            for key in ("mean","median"):
                v = 100*(1-stats[clock]["candidate"][key+"_us"]/stats[clock][side][key+"_us"])
                assert math.isclose(v,review["statistics"][clock]["reductions_percent"][side][key+"_ns"],
                                    abs_tol=1e-10)
                reduce[clock][side][key] = v
                accept &= v >= 1 if clock == "wall" else v > 0
    assert review["decision"] == ("PROMOTE" if accept else "HOLD")
    sides = ("current","candidate","parent") if accept else ("current","candidate")
    receipts,closures = {},{}
    for side in sides:
        base = lane/side/parameter
        receipt = json.loads((base/"build"/(identity+".build.json")).read_text())
        assert receipt["build_exit"] == 0 and len(receipt["modules"]) == 1
        assert receipt["modules"][0]["sha256"] == sha(trial.module(parameter,side))
        root = lane/("candidate" if side == "parent" else side)/"project"
        for rel,value in receipt["inputs_sha256"].items():
            assert sha(root/rel) == sha(Path(receipt["source_snapshot"])/rel) == value
        receipts[side] = receipt
        closures[side] = dependencies(target,"dependencies-"+side,
            (base/"build"/(identity+".build.log")).read_text().splitlines(),base/"work"/identity)
    for key in ("compile_flags","cxxflags","assembly_flags"):
        values = [shlex.split(receipts[s][key].replace(str(
            lane/("candidate" if s == "parent" else s)/"project"),"<PROJECT>")) for s in sides]
        assert all(x == values[0] for x in values)
    if accept:
        assert receipts["candidate"]["inputs_sha256"] == receipts["parent"]["inputs_sha256"]
        assert json.loads((work/"api-parent.json").read_text())["libraries"]["parent"] == sha(trial.module(parameter,"parent"))
    baseline = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/ngcc-build")
    baseline_receipt = json.loads((baseline/"build.json").read_text())
    entry = next(c for c in baseline_receipt["candidates"] if c["id"] == identity)
    assert entry["build_exit"] == 0
    clean = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-clean-20261202")
    ref_lines = [line for line in Path(entry["log"]).read_text().splitlines()
                 if "-Isrc/"+parameter+" " in line]
    closures["reference"] = dependencies(target,"dependencies-reference",ref_lines,clean/"vendor/ngcc"/identity)
    for a,b in (("cflags","compile_flags"),("cxxflags","cxxflags")):
        x = shlex.split(baseline_receipt[a].replace(str(clean),"<PROJECT>"))
        y = shlex.split(receipts["candidate"][b].replace(str(lane/"candidate/project"),"<PROJECT>"))
        if a == "cflags":
            y.remove("-march=armv8.4-a+crypto+sha3")
        assert sorted(x) == sorted(y)
    # Bind unchanged reference source closure to the exact loaded baseline.
    manifest = clean.parent/"bundled-delivery-verification-20261202/modules/modules.json"
    original = json.loads(manifest.read_text())
    assert sha(trial.module(parameter,"reference")) == json.loads(
        (lane/"frozen-inputs.json").read_text())["baseline_libraries"][parameter]
    kat_hashes = {}
    for side in ("reference",*sides):
        files = sorted((work/("kat-"+side)).glob("KAT_*.txt"))
        assert len(files) == 2
        hashes = {p.name:sha(p) for p in files}
        if not kat_hashes:
            kat_hashes = hashes
        assert hashes == kat_hashes
        assert sum(p.read_text().count("Count =") for p in files) == 4100
    if not (lane/"abi.dylib").exists():
        run(target,"abi-compile",["clang","-dynamiclib",C/"abi8.S","-o",target/"abi.dylib"])
    abi_path = lane/"abi.dylib" if (lane/"abi.dylib").exists() else target/"abi.dylib"
    abi = CT.CDLL(str(abi_path)).pqf_check_abi
    abi.argtypes,abi.restype = [CT.c_void_p]*9,CT.c_int
    width = int(parameter.split("-")[1])
    with budget.slot():
        for side in sides:
            lib = CT.CDLL(str(trial.module(parameter,side)))
            source,out = EndRegion(bytes(range(56))),EndRegion(b"\xa5"*(width//8))
            try:
                assert abi(CT.cast(lib.CryptHash,CT.c_void_p),CT.c_void_p(width),
                           source.pointer,CT.c_void_p(448),out.pointer,*([None]*4)) == 0
                assert out.bytes().hex() == next(r for r in api["integer_records"] if r["bits"] == 448)[
                    "expected" if kind == "llhshort" else "output"]
            finally:
                source.close()
                out.close()
        if not (work/"prior-preserved").exists():
            collect(lane,identity,parameter,json.loads((lane/"previous-table-rows.json").read_text()))
    save(target/"acceptance.json",dict(status="PASS",decision=review["decision"],
        identity=identity,parameter=parameter,statistics=stats,reductions_percent=reduce,
        raw_sha256=raw_hashes,compiler_dependencies=closures,reference_flags_equal=True,
        baseline_manifest_sha256=sha(manifest),baseline_build_receipt_sha256=sha(baseline/"build.json"),
        generated_kat_hashes=kat_hashes,generated_kat_records=4100,
        abi_verified=list(sides),helper_sha256=sha(__file__),publication_pending=True))
    print("HASH DIRECT INDEPENDENT ACCEPTANCE PASS",parameter,review["decision"],flush=True)

if __name__ == "__main__":
    audit(*sys.argv[1:])
