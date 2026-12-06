"""Seal source-bound Scloud evidence and replace its final performance rows."""
import csv
import fcntl
import gzip
import io
import json
import shutil
import sys
from pathlib import Path
import next_focus_scloud_gates as g
from next_pair import H,R,C,save,sha
sys.path.insert(0,str(R/"tools"))
import verify_scloud_fused_evidence as report
def copy(src,dst):
    src,dst=Path(src),Path(dst)
    assert src.suffix not in (".so",".dylib",".a",".o",".pyc")
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
def seal(d):
    save(d/"manifest.json",{str(f.relative_to(d)):sha(f) for f in d.rglob("*") if f.is_file() and f.name!="manifest.json"})
def package(p,previous):
    a=json.loads((g.G/p/"main-acceptance.json").read_text())
    assert a["actual_main_verified"]
    st,hashes,fp,decision=report.recompute(g.final.L/p,"kem-35",p)
    assert decision=="PROMOTE" and a["statistics"]==st
    d=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-fused-squeeze")
    d.mkdir();a["normalized_flags"]={}
    for side in ("current","candidate","parent","main"):
        base=(g.G if side in ("parent","main") else g.final.L)/side/p
        rec=json.loads((base/"build/kem-35.build.json").read_text())
        root=R if side=="main" else (g.G if side=="parent" else g.final.L)/side/"project"
        a["normalized_flags"][side]={key:rec[key].replace(str(root),"<PROJECT>") for key in ("compile_flags","cxxflags","assembly_flags")}
        copy(base/"build/kem-35.build.json",d/side/"build.json")
        copy(base/"build/kem-35.build.log",d/side/"build.log")
        for rel in rec["inputs_sha256"]:copy(Path(rec["source_snapshot"])/rel,d/side/"source"/rel)
        for name in ("replay","hash-bridge"):copy(g.G/p/(name+"-"+side+".json"),d/side/(name+".json"))
    for side,closure in a["closures"].items():
        for path in closure:copy(path,d/"compiled-closure"/side/path.lstrip("/"))
    for tag in hashes:
        copy(g.final.L/p/(tag+".json"),d/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):copy(g.final.L/p/(tag+suffix),d/"runner-replay"/(tag+suffix))
    for side in ("reference","current","candidate","parent","main"):
        copy(g.G/p/("kat-"+side+".json"),d/"generated-kat"/side/"receipt.json")
        copy(g.G/p/("kat-"+side)/"kat.log",d/"generated-kat"/side/"kat.log")
    for name in a["full_kat_sha256"]:
        file=g.G/p/"kat-main/kat-generated"/name
        target=d/"generated-kat/shared"/(name+".gz");target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(gzip.compress(file.read_bytes(),mtime=0))
    prior=C.parent/"repo-compat/qualified-all/kem-35"
    old=json.loads((prior/"results.json").read_text())
    entry=next(x for x in old["results"] if x["parameter"]==p)
    copy(prior/"results.json",d/"previous/results.json")
    copy(prior/"plan.json",d/"previous/plan.json")
    for rec in entry["records"]:
        path=prior/rec["raw"];assert sha(path)==rec["sha256"]
        copy(path,d/"previous/raw"/path.name)
    save(d/"previous/table-rows.json",[r for r in previous if r["candidate_id"]=="kem-35" and r["parameter"]==p])
    for name in ("freeze.json","selector-freeze.json","runner-freeze.json"):
        copy(g.final.L/name,d/name)
    for name in ("next_focus_scloud_fused.py","next_focus_scloud_selected.py","next_focus_scloud_final.py",
        "next_focus_scloud_gates.py","next_focus_scloud_main.py","next_focus_scloud_publish.py","next_pair.py",
        "next_hash_direct_acceptance_resume.py","next_guarded_region.py"):
        copy(H/name,d/"tools"/name)
    copy(R/"tools/verify_scloud_fused_evidence.py",d/"tools/verify_scloud_fused_evidence.py")
    copy(H.parent/"four-worker-budget/budget.py",d/"tools/budget.py")
    copy(H.parent/"breadth-r03/parent_kem_api.py",d/"tools/parent_kem_api.py")
    copy(H.parent/"breadth-r06/parent_signature_api.py",d/"tools/parent_signature_api.py")
    runner=json.loads((g.final.L/"runner-freeze.json").read_text())
    src=C/"feilian512-breadth-r23/installed/project/tools/ngcc_runner.c"
    assert sha(src)==runner["source_sha256"];copy(src,d/"tools/ngcc_runner.c")
    assert sha(runner["core"])==runner["core_sha256"]
    save(d/"tools/core-receipt.json",dict(path=runner["core"],sha256=runner["core_sha256"]))
    save(d/"acceptance.json",a)
    save(d/"parent-review.json",dict(status="PASS",decision="PROMOTE",statistics=st,raw_sha256=hashes))
    save(d/"publication.json",dict(workflow=report.WORKFLOW,state="RELEASED",decision="PROMOTE",candidate_id="kem-35",
        parameter=p,statistics=st,actual_main_verified=True,comparison_scope="当前双路 SHAKE→融合置换与整块输出（同批增量）",samples_per_side=90,native_limit=4))
    w=st["wall"];b=w["current"]["end_to_end"];c=w["candidate"]["end_to_end"]
    (d/"README.md").write_text(f"""# {p} 融合 SHAKE 输出

完整 KEM 平均耗时降低 {(1-c['mean_us']/b['mean_us'])*100:.2f}%，中位数降低 {(1-c['median_us']/b['median_us'])*100:.2f}%。
参考、当前、候选各 90 个样本，分三批轮换测量，输入指纹一致。
融合双路 Keccak 置换与整块输出，减少 A 矩阵行生成中的中间状态写回。
保留双输出重叠时的复制顺序、长输入回退、分块尾部和原始 DRNG 状态。
完整协议与提交 KAT、30 组密钥与 165 字节随机数状态回放、受保护页面、
偏移 0–15、ABI、二次构建、编译依赖及主树构建均通过。

证据保存原始样本、前序性能数据、编译输入与依赖、检查记录和完整生成 KAT。
五侧 KAT 内容一致，公共文件以 gzip 保存，各侧回执保留独立模块哈希。
本轮数据对应当前 macOS AArch64 主机、单线程、固定样本负载。
""")
    seal(d);report.validate(d);return st
def publish():
    assert json.loads((g.G/"main-completed.json").read_text())["status"]=="PASS"
    previous=list(csv.DictReader((g.final.L/"previous-comparison.csv").open()))
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";rows=list(csv.DictReader(table.open()));fields=list(rows[0])
        assert [r for r in rows if r["candidate_id"]=="kem-35"]==[r for r in previous if r["candidate_id"]=="kem-35"]
        stats={p:package(p,previous) for p in g.final.PARAMETERS}
        for row in rows:
            if row["candidate_id"]=="kem-35" and row["parameter"] in stats:
                stat=stats[row["parameter"]]["wall"]["candidate"][row["operation"]]
                row.update({k:str(v) if k=="samples" else f"{v:.6f}" for k,v in stat.items()})
        out=io.StringIO();writer=csv.DictWriter(out,fields);writer.writeheader();writer.writerows(rows)
        temp=table.with_suffix(".fused.tmp");temp.write_text(out.getvalue());temp.replace(table)
        save(g.G/"released.json",dict(status="PASS",parameters=g.final.PARAMETERS,comparison_sha256=sha(table)))
    print("SCLOUD EIGHT PROFILES RELEASED",flush=True)
if __name__=="__main__":publish()
