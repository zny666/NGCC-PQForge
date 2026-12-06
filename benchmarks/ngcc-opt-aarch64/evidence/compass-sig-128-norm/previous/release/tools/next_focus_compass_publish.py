"""Publish only fully verified matrix4 sources and sample-bound final table rows."""
import csv
import fcntl
import io
import json
import shutil
import sys
from pathlib import Path
from next_pair import R,C,H,save,sha
import next_focus_compass_gates as g
sys.path.insert(0,str(R/"tools"))
import verify_compass_matrix4_evidence as report

def copy(source,dest):
    source,dest=Path(source),Path(dest)
    assert source.suffix not in (".so",".dylib",".a",".o",".pyc")
    dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,dest)

def seal(dest):
    save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})

def package(p,previous_rows):
    work=g.G/p
    a=json.loads((work/"main-gates.json").read_text())
    assert a["status"]=="PASS" and a["actual_main_verified"]
    stats,hashes,fp,decision=report.recompute(g.t.LANE/p,"kem-11",p)
    review=json.loads((g.t.LANE/p/"timing-review.json").read_text())
    assert decision==review["decision"]=="PROMOTE" and hashes==review["raw_sha256"]
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-matrix4")
    if dest.exists():
        report.validate(dest)
        return dest,stats
    dest.mkdir()
    a.update(statistics=stats,raw_sha256=hashes,fingerprints=fp,
             transcript_sha256=sha(g.t.LANE/p/"full-transcript.bin"),publication_pending=False,
             normalized_flags={})
    for side in ("current","candidate","parent","main"):
        base=(g.G if side in ("parent","main") else g.t.LANE)/side/p
        rec=json.loads((base/"build/kem-11.build.json").read_text())
        root=R if side=="main" else (g.G if side=="parent" else g.t.LANE)/side/"project"
        a["normalized_flags"][side]={key:rec[key].replace(str(root),"<PROJECT>") for key in ("compile_flags","cxxflags","assembly_flags")}
        copy(base/"build/kem-11.build.json",dest/side/"build.json")
        copy(base/"build/kem-11.build.log",dest/side/"build.log")
        for rel in rec["inputs_sha256"]:copy(Path(rec["source_snapshot"])/rel,dest/side/"source"/rel)
    for side,closure in a["closures"].items():
        for path in closure:copy(path,dest/"compiled-closure"/side/path.lstrip("/"))
    for tag in hashes:
        copy(g.t.LANE/p/(tag+".json"),dest/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):
            copy(g.t.LANE/p/(tag+suffix),dest/"runner-replay"/(tag+suffix))
    for side in ("candidate","parent","main"):
        for name,dst in ((f"stream-{side}.log","stream.log"),
                         (f"independent-{side}.exit.json","independent.exit.json"),
                         (f"independent-{side}.log","independent.log"),
                         (f"transcript-{side}.bin","transcript.bin")):
            copy(work/name,dest/side/dst)
    for side in ("reference","current","candidate","parent","main"):
        copy(work/("kat-"+side+".json"),dest/"generated-kat"/side/"receipt.json")
        folder=work/("kat-"+side)
        for file in folder.rglob("*"):
            if file.is_file() and file.suffix in (".txt",".log"):
                copy(file,dest/"generated-kat"/side/file.name)
    old=C.parent/"repo-compat/qualified-all/kem-11"
    prior=json.loads((old/"results.json").read_text())
    entry=next(x for x in prior["results"] if x["parameter"]==p)
    copy(old/"results.json",dest/"previous/results.json");copy(old/"plan.json",dest/"previous/plan.json")
    for rec in entry["records"]:
        path=old/rec["raw"];assert sha(path)==rec["sha256"]
        copy(path,dest/"previous/raw"/path.name)
    save(dest/"previous/table-rows.json",[r for r in previous_rows if r["candidate_id"]=="kem-11" and r["parameter"]==p])
    for file in ("frozen-inputs.json","runner-freeze.json","kem-coordinator-freeze.json"):
        copy(g.t.LANE/file,dest/file)
    for name in ("verify.c","model.h","abi.S","stream_matrix4_check.c","verify.py"):
        copy(R/"vendor/ngcc-opt-aarch64/kem-11/tests"/name,dest/"tests"/name)
    helpers=[H/name for name in (
        "next_focus_compass_matrix4.py","next_focus_compass_matrix4_kem.py",
        "next_focus_compass_gates.py","next_focus_compass_gates_resume.py",
        "next_focus_compass_main.py","next_focus_compass_main_resume.py",
        "next_focus_compass_publish.py","next_pair.py")]
    helpers+=[R/"tools/verify_compass_matrix4_evidence.py",H.parent/"four-worker-budget/budget.py"]
    for file in helpers:copy(file,dest/"tools"/file.name)
    runner=json.loads((g.t.LANE/"runner-freeze.json").read_text())
    core=Path(runner["core"]);assert sha(core)==runner["core_sha256"]
    copy(core,dest/"tools"/core.name)
    save(dest/"acceptance.json",a)
    save(dest/"parent-review.json",dict(status="PASS",decision="PROMOTE",statistics=stats,raw_sha256=hashes))
    save(dest/"publication.json",dict(workflow=report.WORKFLOW,state="RELEASED",decision="PROMOTE",
         candidate_id="kem-11",parameter=p,statistics=stats,actual_main_verified=True,
         comparison_scope="当前单路矩阵流→四路 SM3 矩阵流（同批增量）",samples_per_side=90,native_limit=4))
    w=stats["wall"]
    gain=100*(1-w["candidate"]["end_to_end"]["mean_us"]/w["current"]["end_to_end"]["mean_us"])
    median=100*(1-w["candidate"]["end_to_end"]["median_us"]/w["current"]["end_to_end"]["median_us"])
    (dest/"README.md").write_text(f"""# {p} 四路矩阵流优化

完整 KEM 平均耗时相对当前实现降低 {gain:.2f}%，中位数降低 {median:.2f}%。
参考、当前与候选各 90 个样本，三批轮换顺序，所有输入指纹相同。
矩阵流复用四路 SM3 汇编，保留 504/1008/168 字节边界及部分摘要余量。
独立数学、SM3、DRNG、矩阵与完整协议验证，ABI、受保护页面、
拒绝采样、计数器回绕、完整提交 KAT、第二次构建和主树构建全部通过。

本目录保存全部原始样本、编译依赖、构建源文件、KAT 与前序表数据。
收益对应当前 macOS AArch64 主机、单线程、固定样本负载。
""")
    seal(dest);report.validate(dest)
    return dest,stats

def preserve_attempts():
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence/compass-matrix4-attempts"
    if dest.exists():return
    dest.mkdir()
    old=C/"focus-compass-matrix4-r124"
    for file in old.rglob("*"):
        if not file.is_file() or file.is_symlink():continue
        rel=file.relative_to(old)
        if file.suffix in (".json",".log") and "project" not in rel.parts and "sources" not in rel.parts:
            copy(file,dest/"initial-trial"/rel)
    for side in ("current","candidate"):
        root=old/side/"project/vendor/ngcc-opt-aarch64/kem-11"
        for file in root.rglob("*"):
            if file.is_file():copy(file,dest/"initial-trial"/side/"overlay"/file.relative_to(root))
    for name in ("next_focus_compass_matrix4.py","next_focus_compass_matrix4_kem.py",
                 "next_focus_compass_gates.py","next_focus_compass_gates_resume.py",
                 "next_focus_compass_main.py","next_focus_compass_main_resume.py"):
        copy(H/name,dest/"tools"/name)
    for name in ("pqforge-focus-compass-gates.log","pqforge-focus-compass-gates-resume.log",
                 "pqforge-focus-compass-main.log","pqforge-focus-compass-main-resume.log"):
        copy(Path("/tmp")/name,dest/"gate-logs"/name)
    (dest/"README.md").write_text("COMPASS 四路矩阵流的首轮采样参数不匹配、导入路径与构建路径核对记录。首轮未进入主表，后续完整验证见四个参数的 matrix4 证据目录。\n")
    seal(dest)

def publish():
    assert json.loads((g.G/"main-completed.json").read_text())["status"]=="PASS"
    previous=list(csv.DictReader((g.t.LANE/"previous-comparison.csv").open()))
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        current=list(csv.DictReader(table.open()));fields=list(current[0])
        assert [r for r in current if r["candidate_id"]=="kem-11"]==[r for r in previous if r["candidate_id"]=="kem-11"]
        replacements={}
        for p in g.t.PARAMETERS:
            dest,stats=package(p,previous)
            for row in current:
                if row["candidate_id"]=="kem-11" and row["parameter"]==p:
                    st=stats["wall"]["candidate"][row["operation"]]
                    replacements[(p,row["operation"])]=dict(row,**{
                        key:str(value) if key=="samples" else f"{value:.6f}" for key,value in st.items()})
        preserve_attempts()
        rows=[replacements.get((r["parameter"],r["operation"]),r) if r["candidate_id"]=="kem-11" else r for r in current]
        out=io.StringIO();writer=csv.DictWriter(out,fields);writer.writeheader();writer.writerows(rows)
        temporary=table.with_suffix(".matrix4.tmp");temporary.write_text(out.getvalue());temporary.replace(table)
        save(g.G/"released.json",dict(status="PASS",parameters=g.t.PARAMETERS,comparison_sha256=sha(table)))
    print("COMPASS MATRIX4 RELEASED ALL FOUR PARAMETERS",flush=True)
if __name__=="__main__":publish()
