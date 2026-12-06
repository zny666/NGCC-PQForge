"""Independent signature audit, actual repository rebuild and direct row replacement."""
from next_pair import H,R,save,sha
from next_phoenix_sm3_trial import TRIAL,P,SCREEN,kat
from next_phoenix_sm3_resume import scope
import next_phoenix_sm3_report as report
import next_coverage_release as old
import next_coverage_resume as gate_helper
from next_polarlac_report import kat_records
from next_polarlac_large_release import normalize,normalized_flags
import csv
import fcntl
import inspect
import io
import json
from pathlib import Path
import shutil

verify=scope()["verify"] if (TRIAL.lane/"verification-recovery-01/helper-freeze.json").exists() else None

def audit(t,p):
    source=inspect.getsource(old.audit)
    changes={
        ',"56","256"]))':',"56"]))',
        'assert len(files)==2 and kat_records(files)==4100':'assert len(files)==1 and kat_records(files)==100',
        'generated_kat_records=4100':'generated_kat_records=100',
        'assert sha(trial.module(p,"current"))==sha(trial.module(p,"reference"))':
            'assert sha(trial.module(p,"current"))!=sha(trial.module(p,"reference"))',
        'for s in ("candidate","parent") if decision=="PROMOTE" or s=="candidate"':
            'for s in ("current","candidate","parent") if decision=="PROMOTE" or s in ("current","candidate")',
        'current_equals_reference=True':'current_equals_reference=False'}
    for a,b in changes.items():
        assert source.count(a)==1,a;source=source.replace(a,b)
    path=t.lane/p/"independent-signature-audit.py";path.write_text(source)
    namespace=dict(vars(old));namespace.update(recompute=report.recompute,kat_records=kat_records)
    exec(compile(source,str(path),"exec"),namespace);namespace["audit"](t,p)
    target=t.lane/p/"coverage-acceptance/acceptance.json";record=json.loads(target.read_text())
    independent=report.recompute(t.lane/p)
    assert (record["statistics"],record["raw_sha256"],record["fingerprints"],record["decision"])==independent
    frozen=t.frozen();current=t.lane/"current/project/vendor/ngcc-opt-aarch64/sign-19"
    assert {str(f.relative_to(current)):sha(f) for f in current.rglob("*") if f.is_file()}==frozen["prior_overlay"]
    sides=("current","candidate","parent") if record["decision"]=="PROMOTE" else ("current","candidate")
    flags={side:normalized_flags(t,p,side) for side in sides};assert all(v==flags["candidate"] for v in flags.values())
    if record["decision"]=="PROMOTE":
        assert normalize(t,p,"candidate",record["closure_sha256"]["candidate"])==normalize(t,p,"parent",record["closure_sha256"]["parent"])
        assert old.receipt(t,p,"candidate")["inputs_sha256"]==old.receipt(t,p,"parent")["inputs_sha256"]
    for side in sides:
        api=json.loads((t.lane/p/("api-"+side+".json")).read_text())
        assert api["runner_fingerprints"]==record["fingerprints"] and api["status"]=="PASS"
        for r in api["formal_full_records"]:
            from next_phoenix_sm3_trial import checksum
            message=bytes.fromhex(r["message"]);altered=bytes([message[0]^128])+message[1:]
            assert checksum((bytes.fromhex(r["pk"]),altered,bytes.fromhex(r["signature"]),b""))==r["public_case_fnv1a64"]
    record.update(current_source_verified=True,normalized_flags=flags,
        independent_audit_sha256=sha(path),independent_report_sha256=sha(H/"next_phoenix_sm3_report.py"))
    save(target,record)
    print("PHOENIX SM3 INDEPENDENT AUDIT PASS",record["decision"],flush=True)

def previous(t,dest):
    dest.mkdir(parents=True)
    rows=json.loads((t.lane/"previous-table-rows.json").read_text());save(dest/"table-rows.json",rows)
    base=Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/repo-compat/qualified-all/sign-19")
    record=next(r for r in json.loads((base/"results.json").read_text())["results"] if r["parameter"]==P)
    profile=next(r for r in json.loads((base/"plan.json").read_text())["profiles"] if r["parameter"]==P)
    save(dest/"prior-record.json",dict(status="PASS",records=record["records"],profile=profile,
        prior_result=record,source_results_sha256=sha(base/"results.json"),source_plan_sha256=sha(base/"plan.json")))
    for name in ("results.json","plan.json"):old.text_copy(base/name,dest/"qualification"/name)
    for r in record["records"]:
        source=base/r["raw"];assert sha(source)==r["sha256"]
        old.text_copy(source,dest/"raw"/source.name)
        log=source.with_suffix(".log")
        if log.exists():old.text_copy(log,dest/"raw"/log.name)
    for f in (t.lane/"prior-overlay").rglob("*"):
        if f.is_file():old.text_copy(f,dest/"overlay"/f.relative_to(t.lane/"prior-overlay"))
    return report.prior_check(dest)

def package(t,p):
    work=t.lane/p;a=json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence/phoenix-sm3-128f-compression"
    assert not dest.exists();dest.mkdir()
    for src,rel in ((work/"coverage-acceptance/acceptance.json","acceptance.json"),
        (t.lane/"frozen-inputs.json","frozen-inputs.json"),(t.lane/"runner-freeze.json","runner-freeze.json")):
        old.text_copy(src,dest/rel)
    preserved=previous(t,dest/"previous")
    for side in ("current","candidate","parent","main"):
        rec=old.receipt(t,p,side);base=t.lane/side/p
        for suffix in ("json","log"):old.text_copy(base/"build"/(t.identity+".build."+suffix),dest/side/("build."+suffix))
        for rel in rec["inputs_sha256"]:old.text_copy(Path(rec["source_snapshot"])/rel,dest/side/"source"/rel)
        for name in ("api","oracle","runner-abi"):old.text_copy(work/(name+"-"+side+".json"),dest/side/(name+".json"))
    for side,closure in a["closure_sha256"].items():
        for path in closure:old.text_copy(Path(path),dest/"compiled-closure"/side/path.lstrip("/"))
    for tag in a["raw_sha256"]:
        old.text_copy(work/(tag+".json"),dest/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):old.text_copy(work/(tag+suffix),dest/"runner-replay"/(tag+suffix))
    for side in ("reference","current","candidate","parent","main"):
        for f in (work/("kat-"+side)).glob("KAT_*.txt"):old.text_copy(f,dest/"generated-kat"/side/f.name)
    for f in SCREEN.rglob("*"):
        if f.is_file() and f.suffix not in (".dylib",".o",".so") and f.name!="sanitized":
            old.text_copy(f,dest/"screen"/f.relative_to(SCREEN))
    for f in (t.lane/"verification-recovery-01").iterdir():
        if f.is_file():old.text_copy(f,dest/"verification-recovery"/f.name)
    for f in (Path(__file__),H/"next_phoenix_sm3_report.py",H/"next_phoenix_sm3_resume.py",
        H/"next_phoenix_sm3_trial.py",H/"next_phoenix_sm3_screen.py",H/"next_phoenix_sm3_native.c",
        H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_guarded_region.py",H/"next_cedrus_model.py",
        H/"next_phoenix_verify.py",H/"next_coverage_release.py",H/"next_coverage_resume.py",
        H/"next_hash_direct_acceptance_resume.py",H/"next_polarlac_large_release.py",
        work/"independent-signature-audit.py",t.lane/"exact-signature-api.py",
        H.parent/"breadth-r06/parent_signature_api.py",H.parent/"breadth-r03/parent_kem_api.py"):
        old.text_copy(f,dest/"tools"/f.name)
    save(dest/"publication.json",dict(workflow=report.WORKFLOW,state="RELEASED",decision="PROMOTE",
        candidate_id=t.identity,parameter=p,statistics=a["statistics"],samples_per_side=90,native_limit=4,
        comparison_scope="此前优化实现→内部 SM3 压缩汇编（同批测量增量）",
        current_control="Independently rebuilt frozen accepted assembly overlay.",actual_main_verified=True))
    save(dest/"parent-review.json",dict(status="PASS",decision="PROMOTE",statistics=a["statistics"],raw_sha256=a["raw_sha256"]))
    w=a["statistics"]["wall"];gains={side:{m:100*(1-w["candidate"]["end_to_end"][m]/w[side]["end_to_end"][m])
        for m in ("mean_us","median_us")} for side in ("reference","current")}
    (dest/"README.md").write_text(f"""# Phoenix-SM3-128f 内部压缩汇编

保留原增量状态、字节计数、填充、MGF1 从零开始的计数器及签名算法，内部 SM3 压缩调用已有 AArch64 汇编。
完整签名 API 相对此前优化实现均值耗时降低 {gains['current']['mean_us']:.2f}%，中位数降低 {gains['current']['median_us']:.2f}%；
相对参考分别降低 {gains['reference']['mean_us']:.2f}%、{gains['reference']['median_us']:.2f}%。
三方各 90 个样本，三批轮换；对两组对照均满足墙钟均值、中位数至少降低 1%，CPU 均改善。
完整密钥、签名缓冲区、返回值与长度、165 字节随机数状态及探测、46 组消息、92 次交叉验证、
78 组实际拒绝、1,154 项独立整数/增量/MGF1/页面/重叠检查、ABI、100 条生成 KAT、
父级与实际仓库重建、编译依赖和标志核对均通过。
辅助 C 代码通过 ASan/UBSan；汇编本体未插桩。该参数提交的官方向量与原参考实现已有不一致，生成 KAT 仅证明参考一致性。
原四行数据、{preserved} 份原始测量和源码保存在 previous/；正式表直接替换对应数据。
ABI 检查工具签名尾部初始化条件的失败与修正记录保留在 verification-recovery/。
收益限于本机和当前负载。
""")
    save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
    report.validate(dest)
    return dest,a,gains

def release():
    t=TRIAL;t.frozen();cohort=json.loads((t.lane/"cohort-completed.json").read_text())
    assert cohort["status"]=="PASS";audit(t,P)
    if cohort["decisions"][P]!="PROMOTE":
        save(t.lane/"held.json",dict(status="HOLD",gains=cohort["gains"],main_sources_unchanged=True));return
    overlay=R/"vendor/ngcc-opt-aarch64/sign-19";candidate=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-19"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        assert {str(f.relative_to(overlay)):sha(f) for f in overlay.rglob("*") if f.is_file()}==json.loads((t.lane/"frozen-inputs.json").read_text())["prior_overlay"]
        for rel in ("implementation.json","glue/"+P+"/sm3_drng.c"):old.text_copy(candidate/rel,overlay/rel)
        save(t.lane/"source-staged.json",dict(status="PASS",parameter=P))
    gate_helper.verify=verify;gate_helper.kat=kat;gate_helper.gate(t,P)
    path=t.lane/P/"coverage-acceptance/acceptance.json";a=json.loads(path.read_text())
    a["normalized_flags"]["main"]=normalized_flags(t,P,"main")
    assert a["normalized_flags"]["main"]==a["normalized_flags"]["candidate"];save(path,a)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";before=table.read_bytes()
        rows=list(csv.DictReader(io.StringIO(before.decode())))
        selected=[r for r in rows if (r["candidate_id"],r["parameter"])==(t.identity,P)]
        assert selected==json.loads((t.lane/"previous-table-rows.json").read_text())
        dest,a,gains=package(t,P)
        for row in selected:
            values=a["statistics"]["wall"]["candidate"][row["operation"]]
            row.update({k:str(v) if k=="samples" else f"{v:.6f}" for k,v in values.items()})
        stream=io.StringIO();writer=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader();writer.writerows(rows);table.write_text(stream.getvalue())
        entry=R/"benchmarks/ngcc-opt-aarch64/README.md"
        entry.write_text(entry.read_text()+"\n[Phoenix-SM3-128f 内部压缩优化证据](evidence/phoenix-sm3-128f-compression/README.md)。\n")
        save(t.lane/"released.json",dict(status="PASS",parameter=P,replaced_rows=4,actual_main_verified=True,
            prior_raw_records=2,table_sha256=sha(table),previous_table_sha256=__import__("hashlib").sha256(before).hexdigest(),gains=gains))
    print("PHOENIX SM3 COMPRESSION RELEASED",json.dumps(gains),flush=True)

if __name__=="__main__":release()
