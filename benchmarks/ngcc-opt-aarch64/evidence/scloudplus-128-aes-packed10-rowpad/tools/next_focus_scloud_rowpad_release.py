"""Install and publish the independently confirmed two-profile row-tail change."""
import csv
import fcntl
import gzip
import io
import json
import shutil
import sys
from pathlib import Path
from next_focus_scloud_main import normalized
import next_focus_scloud_rowpad_aes_gates_resume as adapter
from next_pair import C,H,R,sha,save

g=adapter.g
t=adapter.t
sys.path.insert(0,str(R/"tools"))
import verify_scloud_rowpad_evidence as verifier

def copy(src,dst):
    src,dst=Path(src),Path(dst)
    assert src.suffix not in (".so",".dylib",".a",".o",".pyc")
    dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(src,dst)

def install():
    adapter.selected.frozen()
    assert json.loads((g.G/"completed.json").read_text())["status"]=="PASS"
    gate=json.loads((g.G/"adapter-freeze.json").read_text())
    for path,digest in gate["helpers"].items():assert sha(path)==digest
    control=t.L/"current/project/vendor/ngcc-opt-aarch64/kem-35"
    source=t.L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35"
    dest=R/"vendor/ngcc-opt-aarch64/kem-35"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        for p in t.PARAMETERS:assert verifier.recompute(t.L/p,"kem-35",p)[3]=="PROMOTE"
        for f in control.rglob("*"):
            if f.is_file():assert sha(dest/f.relative_to(control))==sha(f)
        assert not (dest/"matrix_rowpad_asm.c").exists()
        for rel in ("matrix_rowpad_asm.c","implementation.json"):copy(source/rel,dest/rel)
        try:
            for p in t.PARAMETERS:
                g.build(p,"main",R)
                replay=g.replay(p,"main");g.bridge(p,"main")
                kats=[g.kat(p,s)["generated_sha256"] for s in ("reference","current","candidate","parent","main")]
                assert all(k==kats[0] for k in kats)
                closure=g.closure(p,"main")
                a=json.loads((t.L/"candidate"/p/"build/kem-35.build.json").read_text())
                b=json.loads((g.G/"main"/p/"build/kem-35.build.json").read_text())
                assert a["inputs_sha256"]==b["inputs_sha256"]
                ca=json.loads((g.G/p/"dependencies-candidate.json").read_text())
                assert normalized(ca,t.L/"candidate/project",a["source_snapshot"])==normalized(closure,R,b["source_snapshot"])
                for key in ("compile_flags","cxxflags","assembly_flags"):
                    assert a[key].replace(str(t.L/"candidate/project"),"<PROJECT>")==b[key].replace(str(R),"<PROJECT>")
                st,hashes,fp,decision=verifier.recompute(t.L/p,"kem-35",p)
                assert decision=="PROMOTE" and replay["fingerprints"]==fp
                acc=json.loads((g.G/p/"private-acceptance.json").read_text())
                acc.update(actual_main_verified=True,statistics=st,raw_sha256=hashes,fingerprints=fp,
                    modules={s:sha(g.module(p,s)) for s in ("reference","current","candidate","parent","main")},
                    closures={s:json.loads((g.G/p/("dependencies-"+s+".json")).read_text())
                              for s in ("reference","current","candidate","parent","main")},
                    full_kat_sha256=kats[0])
                save(g.G/p/"main-acceptance.json",acc)
                print("SCLOUD ROWPAD ACTUAL MAIN PASS",p,flush=True)
        except Exception:
            copy(control/"implementation.json",dest/"implementation.json")
            (dest/"matrix_rowpad_asm.c").unlink()
            save(g.G/"rollback.json",dict(status="RESTORED_PREDECESSOR"))
            raise
        save(g.G/"main-completed.json",dict(status="PASS",parameters=t.PARAMETERS))

def package(p,previous):
    d=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-rowpad")
    d.mkdir()
    a=json.loads((g.G/p/"main-acceptance.json").read_text())
    a["normalized_flags"]={}
    for side in ("current","candidate","parent","main"):
        folder=(g.G if side in ("parent","main") else t.L)/side/p
        rec=json.loads((folder/"build/kem-35.build.json").read_text())
        root=R if side=="main" else (g.G if side=="parent" else t.L)/side/"project"
        a["normalized_flags"][side]={k:rec[k].replace(str(root),"<PROJECT>")
                                     for k in ("compile_flags","cxxflags","assembly_flags")}
        copy(folder/"build/kem-35.build.json",d/side/"build.json")
        copy(folder/"build/kem-35.build.log",d/side/"build.log")
        for rel in rec["inputs_sha256"]:copy(Path(rec["source_snapshot"])/rel,d/side/"source"/rel)
        copy(root/"vendor/ngcc-opt-aarch64/kem-35/implementation.json",
             d/side/"source/vendor/ngcc-opt-aarch64/kem-35/implementation.json")
        for name in ("replay","hash-bridge"):copy(g.G/p/(name+"-"+side+".json"),d/side/(name+".json"))
    # Preserve the control matrix even when another path is the selected compiler input.
    copy(t.L/"current/project/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c",
         d/"current/source/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c")
    for side,closure in a["closures"].items():
        for path in closure:copy(path,d/"compiled-closure"/side/path.lstrip("/"))
    for tag in a["raw_sha256"]:
        copy(t.L/p/(tag+".json"),d/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):copy(t.L/p/(tag+suffix),d/"runner-replay"/(tag+suffix))
    for side in ("reference","current"):
        for suffix in (".json",".command.json",".exit.json",".log"):
            copy(t.L/p/("full-api-"+side+suffix),d/"full-api"/(side+suffix))
    for stage,lane in (("initial","focus-scloud-rowpad-kem-r229"),("second","focus-scloud-rowpad-select-r232")):
        review=json.loads((C/lane/p/"timing-review.json").read_text())
        copy(C/lane/p/"timing-review.json",d/stage/"review.json")
        for tag,digest in review["raw_sha256"].items():
            assert sha(C/lane/p/(tag+".json"))==digest
            copy(C/lane/p/(tag+".json"),d/stage/"raw"/(tag+".json"))
        copy(C/lane/"freeze.json",d/stage/"freeze.json")
    copy(t.L/"previous-comparison.csv",d/"previous/comparison.csv")
    save(d/"previous/table-rows.json",[r for r in previous if r["candidate_id"]=="kem-35" and r["parameter"]==p])
    old=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-pair-transpose")
    verifier.base.validate(old)
    shutil.copytree(old,d/"previous/accepted")
    save(d/"previous/accepted-package.json",dict(path=str(old.relative_to(R)),manifest_sha256=sha(old/"manifest.json")))
    for f in (C/"focus-scloud-rowpad-r228").rglob("*"):
        if f.is_file() and f.suffix not in (".so",".dylib",".a",".o",".pyc"):
            content=f.read_bytes()
            from next_focus_small_products_archive import MAGIC
            if content[:4] not in MAGIC:copy(f,d/"primitive"/f.relative_to(C/"focus-scloud-rowpad-r228"))
    for side in ("reference","current","candidate","parent","main"):
        copy(g.G/p/("kat-"+side+".json"),d/"generated-kat"/side/"receipt.json")
        copy(g.G/p/("kat-"+side)/"kat.log",d/"generated-kat"/side/"kat.log")
    for name,digest in a["full_kat_sha256"].items():
        generated=g.G/p/"kat-main/kat-generated"/name
        submitted=R/"vendor/ngcc/kem-35/Implementations and Test_Vectors/Test_Vectors"/name
        assert sha(generated)==sha(submitted)==digest
        for src,folder in ((generated,"generated-kat/shared"),(submitted,"submitted-kat")):
            target=d/folder/(name+".gz");target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(gzip.compress(src.read_bytes(),mtime=0))
    for name in ("freeze.json","runner-freeze.json"):copy(t.L/name,d/name)
    copy(g.G/"adapter-freeze.json",d/"gate-adapter-freeze.json")
    for name in ("next_focus_scloud_rowpad_screen.py","next_focus_scloud_rowpad_screen_fixed.py",
        "next_focus_scloud_rowpad_trial.py","next_focus_scloud_rowpad_select.py",
        "next_focus_scloud_rowpad_aes_final.py","next_focus_scloud_rowpad_aes_gates_resume.py",
        "next_focus_scloud_rowpad_release.py","next_focus_scloud_fused.py","next_focus_scloud_gates.py",
        "next_focus_scloud_main.py","next_pair.py","next_guarded_region.py","next_hash_direct_acceptance_resume.py"):
        copy(H/name,d/"tools"/name)
    for name in ("verify_scloud_rowpad_evidence.py","verify_scloud_transpose_evidence.py","verify_scloud_fused_evidence.py"):
        copy(R/"tools"/name,d/"tools"/name)
    copy(H.parent/"four-worker-budget/budget.py",d/"tools/budget.py")
    save(d/"acceptance.json",a)
    save(d/"parent-review.json",dict(status="PASS",decision="PROMOTE",raw_sha256=a["raw_sha256"]))
    save(d/"publication.json",dict(workflow=verifier.WORKFLOW,state="RELEASED",decision="PROMOTE",
        candidate_id="kem-35",parameter=p,statistics=a["statistics"],actual_main_verified=True,
        comparison_scope="此前成对矩阵转置实现→限定行尾初始化",samples_per_side=90,native_limit=4))
    wall=a["statistics"]["wall"]
    gain={m:100*(1-wall["candidate"]["end_to_end"][m]/wall["current"]["end_to_end"][m])
          for m in ("mean_us","median_us")}
    (d/"README.md").write_text(f"""# {p} 行尾初始化

完整 KEM 均值下降 {gain['mean_us']:.2f}%，中位数下降 {gain['median_us']:.2f}%。
矩阵生成器写入有效行内容，仅提前初始化解码窗口需要的六字节行尾。
只启用 AES-128/192；其余参数保持此前选择。
20 个原语配置各 768 组毒值、已初始化读取、回退路径与 ASan/UBSan 检查通过。
生成器模拟用于验证缓冲区边界；真实密码生成由完整协议与作者 KAT 验证。
首轮、第二次独立构建及最终两参数构建的完整流程测量均达采纳门槛。
表中采用最终构建数据，每侧 90 个样本、三批轮换、单线程、macOS AArch64。
30 组完整密钥及 165 字节 RNG 回放、页面、偏移、ABI、编译依赖与实际主树通过。
保留三轮原始样本、源码闭包、前序已接受原始证据与完整提交 KAT。
""")
    save(d/"manifest.json",{str(f.relative_to(d)):sha(f) for f in d.rglob("*") if f.is_file() and f.name!="manifest.json"})
    verifier.validate(d)
    return a["statistics"]

def publish():
    assert json.loads((g.G/"main-completed.json").read_text())["status"]=="PASS"
    previous=list(csv.DictReader((t.L/"previous-comparison.csv").open()))
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        rows=list(csv.DictReader(table.open()))
        select=lambda rs:[r for r in rs if r["candidate_id"]=="kem-35" and r["parameter"] in t.PARAMETERS]
        assert select(rows)==select(previous)
        stats={p:package(p,previous) for p in t.PARAMETERS}
        for row in select(rows):
            row.update({k:str(v) if k=="samples" else f"{v:.6f}"
                for k,v in stats[row["parameter"]]["wall"]["candidate"][row["operation"]].items()})
        out=io.StringIO();writer=csv.DictWriter(out,list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)
        temp=table.with_suffix(".rowpad.tmp");temp.write_text(out.getvalue());temp.replace(table)
        save(g.G/"released.json",dict(status="PASS",parameters=t.PARAMETERS,comparison_sha256=sha(table)))
    print("FINAL AES ROWPAD DATA RELEASED",flush=True)

if __name__=="__main__":{"install":install,"publish":publish}[sys.argv[1]]()
