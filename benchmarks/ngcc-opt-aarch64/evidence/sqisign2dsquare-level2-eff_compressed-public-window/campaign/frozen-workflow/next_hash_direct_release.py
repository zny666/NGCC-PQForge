"""Source-only stage, actual workspace closure/API, then exact selected CSV rows."""
import csv
import fcntl
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
from next_pair import H,R,C,budget,save,sha
from next_hash_direct_acceptance_resume import selected as hash_selected,dependencies,kat_records
from next_hash_trial_verify import verify,kat

WORKFLOW = "hash-direct-blocks"

def selected(kind,p):
    if kind == "mofang":
        from next_mofang_release_adapter import selected as mofang_selected
        return None,mofang_selected(p)
    return hash_selected(kind,p)

def root_for(trial,side):
    return trial.lane/("candidate" if side == "parent" else side)/"project"

def acceptance(trial,p):
    target = trial.lane/p/"release-acceptance"
    record = json.loads((target/"acceptance.json").read_text())
    assert record["status"] == "PASS" and record["decision"] == "PROMOTE"
    helper = "next_mofang_release_proof.py" if trial.identity == "hash-19" else "next_hash_direct_acceptance_resume.py"
    assert record["helper_path"] == str(H/helper)
    assert record["helper_sha256"] == sha(record["helper_path"])
    for tag,value in record["raw_sha256"].items():
        assert sha(trial.lane/p/(tag+".json")) == value
    for closure in record["compiler_dependencies"].values():
        for path,value in closure.items():
            assert sha(path) == value
    baseline = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
    assert sha(baseline/"modules/modules.json") == record["baseline_manifest_sha256"]
    assert sha(baseline/"ngcc-build/build.json") == record["baseline_build_receipt_sha256"]
    assert sha(trial.module(p,"reference")) == record["baseline_module_record"]["sha256"]
    kat_root = trial.lane/record.get("generated_kat_relative",p)
    for side in ("reference","current","candidate","parent"):
        files = sorted((kat_root/("kat-"+side)).glob("KAT_*.txt"))
        assert len(files) == 2 and kat_records(files) == record["generated_kat_records"]
        assert {path.name:sha(path) for path in files} == record["generated_kat_hashes"]
    for name,value in record.get("streaming_sha256",{}).items():
        assert sha(trial.lane/p/name) == value
    return record

def destination(p):
    return R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-direct-blocks")

def table_rows(trial,p,data):
    fields = csv.DictReader(io.StringIO(data.decode())).fieldnames
    rows = list(csv.DictReader(io.StringIO(data.decode())))
    previous = [r for r in json.loads((trial.lane/"previous-table-rows.json").read_text())
                if r["parameter"] == p]
    current = [r for r in rows if (r["candidate_id"],r["parameter"]) == (trial.identity,p)]
    assert current == previous and len(previous) == 2
    assert {r["operation"] for r in previous} == {"hash","end_to_end"}
    return fields,rows,previous

def seal(dest):
    hashes = {str(p.relative_to(dest)):sha(p) for p in dest.rglob("*")
              if p.is_file() and p != dest/"manifest.json"}
    save(dest/"manifest.json",hashes)

def check_seal(dest):
    hashes = json.loads((dest/"manifest.json").read_text())
    assert set(hashes) == {str(p.relative_to(dest)) for p in dest.rglob("*")
                          if p.is_file() and p != dest/"manifest.json"}
    for rel,value in hashes.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert sha(dest/rel) == value

def copy_text(source,dest):
    assert source.suffix not in (".so",".dylib",".o",".a",".pyc")
    assert b"\0" not in source.read_bytes()[:8192]
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,dest)

def stage(kind,p):
    mod,trial = selected(kind,p)
    record = acceptance(trial,p)
    dest = destination(p)
    accepted = root_for(trial,"candidate")
    before = root_for(trial,"current")
    freeze = trial.frozen()
    selected_changes = [rel for rel in freeze["changed_sources"]
                        if "/"+p+"/" in rel or rel.endswith("/"+p+".c")]
    assert len(selected_changes) == 1
    with (H.parent/"main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease,fcntl.LOCK_EX)
        assert not dest.exists()
        _,_,previous = table_rows(trial,p,(R/"benchmarks/ngcc-opt-aarch64/comparison.csv").read_bytes())
        descriptor = "vendor/ngcc-opt-aarch64/"+trial.identity+"/implementation.json"
        assert sha(R/descriptor) == sha(accepted/descriptor) == sha(before/descriptor)
        for rel in selected_changes:
            assert sha(R/rel) == sha(before/rel)
            assert str((accepted/rel).resolve()) in record["compiler_dependencies"]["candidate"]
        dest.mkdir()
        save(dest/"acceptance.json",record)
        (dest/"previous").mkdir()
        save(dest/"previous/table-rows.json",previous)
        kat_root = trial.lane/record.get("generated_kat_relative",p)
        for side in ("current","candidate","parent"):
            base = trial.lane/side/p
            receipt_path = base/"build"/(trial.identity+".build.json")
            receipt = json.loads(receipt_path.read_text())
            copy_text(receipt_path,dest/side/"build.json")
            copy_text(base/"build"/(trial.identity+".build.log"),dest/side/"build.log")
            for rel,value in receipt["inputs_sha256"].items():
                source = Path(receipt["source_snapshot"])/rel
                assert sha(source) == value
                copy_text(source,dest/side/"source"/rel)
            api_side = "candidate" if side == "current" else side
            copy_text(trial.lane/p/("api-"+api_side+".json"),dest/side/"api.json")
            for path in (kat_root/("kat-"+side)).glob("KAT_*.txt"):
                copy_text(path,dest/"generated-kat"/side/path.name)
        for tag,value in record["raw_sha256"].items():
            copy_text(trial.lane/p/(tag+".json"),dest/"raw"/(tag+".json"))
            for suffix in (".command.json",".exit.json",".log"):
                copy_text(trial.lane/p/(tag+suffix),dest/"runner-replay"/(tag+suffix))
        for name,value in record.get("streaming_sha256",{}).items():
            copy_text(trial.lane/p/name,dest/"streaming"/name)
        for path in (kat_root/"kat-reference").glob("KAT_*.txt"):
            copy_text(path,dest/"generated-kat/reference"/path.name)
        baseline = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
        for source,name in ((baseline/"modules/modules.json","modules.json"),
                            (baseline/"ngcc-build/build.json","build.json"),
                            (baseline/"ngcc-build"/(trial.identity+".build.log"),"build.log")):
            copy_text(source,dest/"reference"/name)
        for path in (trial.lane/p/"release-acceptance").glob("dependencies-*"):
            copy_text(path,dest/"compiler-replay"/path.name)
        prior = trial.lane/record["prior_relative"]
        for rel,value in json.loads((prior/"manifest.json").read_text()).items():
            assert sha(prior/rel) == value
        for path in prior.rglob("*"):
            if path.is_file():
                copy_text(path,dest/"previous"/"evidence"/path.relative_to(prior))
        for side,closure in record["compiler_dependencies"].items():
            for path,value in closure.items():
                assert sha(path) == value
                copy_text(Path(path),dest/"compiled-closure"/side/str(Path(path)).lstrip("/"))
        for path in (*[H/f for f in ("next_hash_direct_acceptance.py","next_hash_direct_acceptance_resume.py","next_hash_direct_release.py",
                                    "next_hash_trial_verify.py","next_small_hash_trial.py",
                                    "next_hash_tail_prior_archive.py","next_pair.py","next_guarded_region.py")],
                     trial.coordinator):
            copy_text(path,dest/"tools"/path.name)
        for path in trial.lane.glob("next_*model.py"):
            copy_text(path,dest/"tools"/path.name)
        for path in trial.lane.glob("*freeze.json"):
            copy_text(path,dest/"campaign"/path.name)
        for name in ("frozen-inputs.json","previous-table-rows.json","cohort-completed.json"):
            copy_text(trial.lane/name,dest/"campaign"/name)
        if kind == "eijen":
            copy_text(H/"next_eijen_direct_resume.py",dest/"tools/next_eijen_direct_resume.py")
        if kind == "mofang":
            for name in ("next_mofang_release_adapter.py","next_mofang_release_proof.py",
                         "next_mofang_streaming_audit.py","next_mofang_model.py"):
                copy_text(H/name,dest/"tools"/name)
            for path in (trial.lane/p/"independent-acceptance").iterdir():
                if path.is_file() and path.suffix in (".json",".log"):
                    copy_text(path,dest/"independent-acceptance"/path.name)
        if (trial.lane/"oracle-constants.json").exists():
            copy_text(trial.lane/"oracle-constants.json",dest/"campaign/oracle-constants.json")
        wallcpu = {}
        for clock,stats in record["statistics"].items():
            wallcpu[clock] = {label:{op:stats[side] for op in ("hash","end_to_end")}
                             for label,side in (("installed","reference"),("current","current"),("candidate","candidate"))}
            wallcpu[clock]["e2e_reduction_percent"] = record["reductions_percent"][clock]["reference"]
            wallcpu[clock]["incremental_reduction_percent"] = record["reductions_percent"][clock]["current"]
        raw_full = {str(trial.lane/p/(tag+".json")):v for tag,v in record["raw_sha256"].items()}
        save(dest/"parent-review.json",dict(status="PASS",decision="PROMOTE",
             statistics=wallcpu,raw_sha256=raw_full))
        save(dest/"publication.json",dict(candidate_id=trial.identity,parameter=p,
             workflow=WORKFLOW,state="SOURCE_STAGED",decision="PROMOTE",statistics=wallcpu,
             replaced_rows=previous,staged_source_sha256={rel:sha(accepted/rel) for rel in selected_changes},
             comparison_scope="参考实现→当前优化实现（同批测量）",
             cache_only_identities={str(trial.module(p,s)):sha(trial.module(p,s))
                                    for s in ("reference","current","candidate","parent")}))
        seal(dest)
        for rel in selected_changes:
            shutil.copy2(accepted/rel,R/rel)
        save(trial.lane/p/"source-stage-receipt.json",dict(status="PASS",table_unchanged=True,
             evidence=str(dest),staged_source_sha256={rel:sha(R/rel) for rel in selected_changes}))
    print("HASH DIRECT SOURCE STAGED",p,flush=True)

class MainTrial:
    def __init__(self,trial):
        self.original = trial
        self.lane,self.identity = trial.lane,trial.identity
    def module(self,p,side):
        if side == "main":
            return self.lane/"main"/p/"build/modules"/self.identity/"lib"/("lib"+p+".so")
        return self.original.module(p,side)

def main(kind,p):
    mod,trial = selected(kind,p)
    record = acceptance(trial,p)
    dest = destination(p)
    check_seal(dest)
    assert json.loads((dest/"publication.json").read_text())["state"] == "SOURCE_STAGED"
    spec = importlib.util.spec_from_file_location("hash_main_arm",R/"tools/arm_optimization.py")
    arm = importlib.util.module_from_spec(spec)
    sys.path.insert(0,str(R/"tools"))
    spec.loader.exec_module(arm)
    arm.subprocess.check_output = lambda argv,**kw:budget.run(
        argv,check=True,stdout=subprocess.PIPE,**kw).stdout
    base = trial.lane/"main"/p
    with (H.parent/"main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease,fcntl.LOCK_EX)
        arm.build(trial.identity,[p],base/"work",base/"build",jobs=1)
    receipt = json.loads((base/"build"/(trial.identity+".build.json")).read_text())
    closure = dependencies(trial.lane/p/"release-acceptance","dependencies-main",
          (base/"build"/(trial.identity+".build.log")).read_text().splitlines(),base/"work"/trial.identity)
    expected = record["compiler_dependencies"]["candidate"]
    bindings = {}
    for path,value in closure.items():
        source = Path(path)
        choices = [source]
        if source.is_relative_to(R):
            choices.append(root_for(trial,"candidate")/source.relative_to(R))
        if source.is_relative_to(base/"work"):
            choices.append(trial.lane/"candidate"/p/"work"/source.relative_to(base/"work"))
        match = next((str(c.resolve()) for c in choices if str(c.resolve()) in expected),None)
        assert match and expected[match] == value,(path,match)
        bindings[path] = dict(accepted=match,sha256=value)
    accepted_receipt = json.loads((trial.lane/"candidate"/p/"build"/(trial.identity+".build.json")).read_text())
    for key in ("compile_flags","cxxflags","assembly_flags"):
        assert receipt[key].replace(str(R),"<ROOT>") == accepted_receipt[key].replace(
            str(root_for(trial,"candidate")),"<ROOT>")
    proxy = MainTrial(trial)
    width = int(p.split("-")[1])
    if kind == "mofang":
        from next_mofang_release_adapter import actual_api
        from next_pair import run
        fingerprints = actual_api(proxy,p)
        out = trial.lane/p/"kat-main"
        out.mkdir()
        run(trial.lane/p,"kat-main",[trial.lane/p/"independent-acceptance/ngcc_kat",
            "--out-dir",out,"--count","100","--timeout","0",proxy.module(p,"main")],allowed=(0,2))
    elif kind == "llhshort":
        from next_llh_model import digest
        oracle = lambda message,bits:digest(message,bits,width//8)
    else:
        constants = json.loads((trial.lane/"oracle-constants.json").read_text())
        if kind == "llhwide":
            from next_llh_wide_model import digest
            oracle = lambda message,bits:digest(message,bits,width//8,constants[p])
        else:
            from next_eijen_model import digest,RATES
            oracle = lambda message,bits:digest(message,bits,width,constants)
    if kind != "mofang":
        if not (trial.lane/"abi.dylib").exists():
            shutil.copy2(trial.lane/p/"release-acceptance/abi.dylib",trial.lane/"abi.dylib")
        fingerprints = verify(proxy,p,oracle,width,width if kind != "eijen" else RATES[width]*8,"main")
        assert fingerprints == json.loads((trial.lane/p/"api-candidate.json").read_text())["runner_fingerprints"]
        kat(proxy,p,"main")
    main_kat = sorted((trial.lane/p/"kat-main").glob("KAT_*.txt"))
    assert kat_records(main_kat) == record["generated_kat_records"]
    if kind == "eijen":
        from next_eijen_direct_resume import streaming
        streaming(p,constants,"main",proxy)
    with (H.parent/"main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease,fcntl.LOCK_EX)
        publication = json.loads((dest/"publication.json").read_text())
        for rel,value in publication["staged_source_sha256"].items():
            assert sha(R/rel) == value
        for path,value in closure.items():
            assert sha(path) == value
        for rel,value in receipt["inputs_sha256"].items():
            assert sha(Path(receipt["source_snapshot"])/rel) == value
        report = dict(status="PASS",workflow=WORKFLOW,actual_workspace=str(R),
             accepted_compiled_dependencies_equal=True,bindings=bindings,
             flags_equal=True,library_sha256=sha(proxy.module(p,"main")),helper_sha256=sha(__file__))
        (dest/"main-workspace").mkdir()
        save(dest/"main-workspace/verified.json",report)
        copy_text(base/"build"/(trial.identity+".build.json"),dest/"main-workspace/build.json")
        copy_text(base/"build"/(trial.identity+".build.log"),dest/"main-workspace/build.log")
        copy_text(trial.lane/p/"api-main.json",dest/"main-workspace/api.json")
        if kind == "mofang":
            copy_text(trial.lane/p/"abi-main.json",dest/"main-workspace/abi.json")
        if kind == "eijen":
            copy_text(trial.lane/p/"streaming-main.json",dest/"streaming/streaming-main.json")
        for rel,value in receipt["inputs_sha256"].items():
            copy_text(Path(receipt["source_snapshot"])/rel,dest/"main-workspace/source"/rel)
        for path in (trial.lane/p/"kat-main").glob("KAT_*.txt"):
            copy_text(path,dest/"generated-kat/main"/path.name)
        seal(dest)
        save(trial.lane/p/"main-verification.json",report)
    print("HASH DIRECT ACTUAL MAIN VERIFIED",p,flush=True)

def release(kind,p):
    mod,trial = selected(kind,p)
    record = acceptance(trial,p)
    dest = destination(p)
    check_seal(dest)
    main_report = json.loads((dest/"main-workspace/verified.json").read_text())
    assert main_report["status"] == "PASS" and main_report["helper_sha256"] == sha(__file__)
    with (H.parent/"main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease,fcntl.LOCK_EX)
        publication = json.loads((dest/"publication.json").read_text())
        assert publication["state"] == "SOURCE_STAGED"
        for rel,value in publication["staged_source_sha256"].items():
            assert sha(R/rel) == value
        table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        before = table.read_bytes()
        fields,rows,previous = table_rows(trial,p,before)
        stat = record["statistics"]["wall"]["candidate"]
        new_rows = []
        for row in rows:
            if row in previous:
                row = dict(row,samples="90",**{k:f"{stat[k]:.6f}" for k in
                           ("mean_us","median_us","p95_us","stdev_us","min_us","max_us")})
                new_rows.append(row)
        assert len(new_rows) == 2
        after_rows = [next(n for n in new_rows if n["operation"] == row["operation"])
                      if row in previous else row for row in rows]
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream,fieldnames=fields,lineterminator="\n")
        writer.writeheader()
        writer.writerows(after_rows)
        after = stream.getvalue().encode()
        publication.update(state="RELEASED",rows=new_rows,published_table_sha256=__import__("hashlib").sha256(after).hexdigest())
        save(dest/"publication.json",publication)
        save(dest/"release-receipt.json",dict(status="PASS",replaced_rows=2,added_rows=0,
             prior_raw_preserved=True,actual_main_verified=True,parameter=p,workflow=WORKFLOW))
        w = record["reductions_percent"]["wall"]
        model_scope = "整数模型、" if kind != "mofang" or p in (
            "MoFang-256","MoFang-512","MoFang-256-XOF") else ""
        (dest/"README.md").write_text(f"# {p} AArch64 优化证据\n\n"
            f"一次性调用直接处理整块与最后填充块。每方 3×30 样本。\n\n"
            f"相对参考实现，均值降低 {w['reference']['mean']:.6f}%，中位数降低 {w['reference']['median']:.6f}%；"
            f"相对冻结当前实现，均值降低 {w['current']['mean']:.6f}%，中位数降低 {w['current']['median']:.6f}%。\n\n"
            f"{model_scope}边界、重叠、API/ABI、4100 条生成 KAT、独立重建和实际主目录验证通过。"
            "旧表行、旧源码和此前原始数据已保留。\n\n"
            "[原始样本](raw/) · [验收](acceptance.json) · [主目录验证](main-workspace/verified.json)\n")
        seal(dest)
        assert table.read_bytes() == before
        table.write_bytes(after)
        save(trial.lane/p/"publication-receipt.json",dict(status="PASS",evidence=str(dest),replaced_rows=2))
    print("HASH DIRECT FINAL TABLE RELEASED",p,flush=True)

if __name__ == "__main__":
    {"stage":stage,"main":main,"release":release}[sys.argv[1]](*sys.argv[2:])
