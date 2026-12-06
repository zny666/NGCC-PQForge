"""QILIN compiler closure, main gates and final rows; three parameters required."""
from next_pair import H, R, budget, save, sha
from next_qilin_trial import TRIAL, full
from next_mozi_release import adapted_audit
from next_qilin_prior import collect
from next_chash_release import MainTrial, audit
import next_coverage_release as old
import next_coverage_resume as corrected
import next_qilin_report as report
import csv
import fcntl
import io
import json
from pathlib import Path
import sys


def package(t, p):
    work = t.lane/p
    accepted = json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    dest = R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-xar")
    dest.mkdir()
    copy = old.text_copy
    copy(work/"coverage-acceptance/acceptance.json", dest/"acceptance.json")
    for name in ("frozen-inputs.json", "runner-freeze.json", "cohort-completed.json", "independent-raw-audit.json"):
        copy(t.lane/name, dest/name)
    (dest/"previous").mkdir()
    save(dest/"previous/table-rows.json", [r for r in json.loads((t.lane/"previous-table-rows.json").read_text())
                                         if r["parameter"] == p])
    for f in (work/"prior-preserved").rglob("*"):
        if f.is_file():
            copy(f, dest/"previous/evidence"/f.relative_to(work/"prior-preserved"))
    for tag in accepted["raw_sha256"]:
        copy(work/(tag+".json"), dest/"raw"/(tag+".json"))
        for suffix in (".command.json", ".exit.json", ".log"):
            copy(work/(tag+suffix), dest/"runner-replay"/(tag+suffix))
    for side in ("current", "candidate", "parent", "main"):
        base = t.lane/side/p
        rec = old.receipt(t,p,side)
        copy(base/"build/hash-23.build.json", dest/side/"build.json")
        copy(base/"build/hash-23.build.log", dest/side/"build.log")
        copy(work/("api-"+side+".json"), dest/side/"api.json")
        for rel in rec["inputs_sha256"]:
            copy(Path(rec["source_snapshot"])/rel, dest/side/"source"/rel)
    for side, closure in accepted["closure_sha256"].items():
        for name in closure:
            copy(Path(name), dest/"compiled-closure"/side/name.lstrip("/"))
    for side in ("reference", "current", "candidate", "parent", "main"):
        for f in (work/("kat-"+side)).glob("KAT_*.txt"):
            copy(f, dest/"generated-kat"/side/f.name)
    for name in ("modules/modules.json", "ngcc-build/build.json"):
        copy(old.BASE/name, dest/"reference"/Path(name).name)
    for name in ("next_qilin_release.py", "next_qilin_report.py", "next_qilin_trial.py",
                 "next_qilin_model.py", "next_qilin_xar.py", "next_qilin_screen.py",
                 "next_qilin_audit.py", "next_qilin_prior.py", "next_mozi_release.py", "next_chash_release.py",
                 "next_chash_report.py", "next_hash_trial_verify.py", "next_hash_tail_prior_archive.py",
                 "next_coverage_release.py", "next_coverage_resume.py", "next_small_hash_trial.py",
                 "next_pair.py", "next_hash_direct_report_evidence.py", "next_coverage_report.py"):
        copy(H/name, dest/"tools"/name)
    copy(t.lane/"mozi-coverage-audit.py", dest/"tools/coverage-audit.py")
    copy(t.lane/"qilin-prior-quantized.py", dest/"tools/qilin-prior-quantized.py")
    copy(t.lane/"prior-preservation-failure.json", dest/"prior-preservation-failure.json")
    for f in (t.lane/"screen").iterdir():
        if f.suffix in (".json", ".S", ".c", ".log"):
            copy(f, dest/"direct-screen"/f.name)
    stats = accepted["statistics"]
    save(dest/"publication.json", dict(workflow=report.WORKFLOW, state="RELEASED", decision="PROMOTE",
        candidate_id=t.identity, parameter=p, statistics=stats, actual_main_verified=True,
        comparison_scope="参考实现→当前优化实现（同批测量）",
        incremental_scope="冻结此前汇编→XAR 循环移位实现", native_limit=4))
    save(dest/"parent-review.json", dict(status="PASS", decision="PROMOTE",
        statistics=stats, raw_sha256=accepted["raw_sha256"]))
    gains = {m:100*(1-stats["wall"]["candidate"]["end_to_end"][m]/stats["wall"]["current"]["end_to_end"][m])
             for m in ("mean_us", "median_us")}
    (dest/"README.md").write_text(f"""# {p} XAR 循环移位优化

64 处两指令 64 位循环移位改为 XAR 与零向量，保留 NEON 路径，声明 FEAT_SHA3。
完整 Hash API 相对此前汇编均值耗时降低 {gains['mean_us']:.2f}%，中位数降低 {gains['median_us']:.2f}%。
共享汇编三组参数全部通过门槛，参考、冻结当前、候选各三批 30 个样本，每样本 256 次完整调用。
独立字级置换与 sponge 模型、非整字节、跨块、重叠、页尾、ABI、RNG、
生成 4100 条 KAT 比较、父级和主工程重建、编译依赖核对通过。
官方 KAT 不一致沿用此前记录；五种构建生成的 KAT 文件一致。
旧表与六份原始测量保存在 previous；直接筛选的原始结果保存在 direct-screen。
旧版单次调用的 CPU 零值样本原样保留，并记录其 1000 ns 时钟精度。
接口检查使用提交算法声明的有效输出长度。收益对应本机 56 字节负载。
""")
    save(dest/"manifest.json", {str(f.relative_to(dest)):sha(f) for f in dest.rglob("*")
                               if f.is_file() and f != dest/"manifest.json"})
    report.validate(dest)
    return accepted


def release(phase):
    t = MainTrial(TRIAL.identity, TRIAL.parameters, TRIAL.lane, TRIAL.runner_lane, __file__)
    t.frozen()
    assert json.loads((t.lane/"cohort-completed.json").read_text())["shared_decision"] == "PROMOTE"
    assert json.loads((t.lane/"independent-raw-audit.json").read_text())["shared_decision"] == "PROMOTE"
    if phase == "audit":
        rows = json.loads((t.lane/"previous-table-rows.json").read_text())
        module = adapted_audit(t)
        module.recompute = report.recompute
        for p in t.parameters:
            collect(t.lane, t.identity, p, rows)
            api = json.loads((t.lane/p/"api-candidate.json").read_text())
            api["derived_from_sha256"] = sha(t.lane/p/"api-candidate.json")
            save(t.lane/p/"api-current.json", api)
            audit(t,p,module)
        save(t.lane/"release-audit-completed.json", dict(status="PASS"))
    elif phase == "main":
        assert json.loads((t.lane/"release-audit-completed.json").read_text())["status"] == "PASS"
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            overlay = R/"vendor/ngcc-opt-aarch64/hash-23"
            current = t.lane/"current/project/vendor/ngcc-opt-aarch64/hash-23"
            candidate = t.lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-23"
            tree = lambda root:{str(f.relative_to(root)):sha(f) for f in root.rglob("*") if f.is_file()}
            assert tree(overlay) == tree(current)
            for rel in t.frozen()["changed_sources"]:
                old.text_copy(t.lane/"candidate/project"/rel, R/rel)
            assert tree(overlay) == tree(candidate)
            save(t.lane/"source-staged.json", dict(status="PASS", parameters=t.parameters))
        corrected.verify = full
        for p in t.parameters:
            corrected.gate(t,p)
        save(t.lane/"release-main-completed.json", dict(status="PASS"))
    elif phase == "publish":
        assert json.loads((t.lane/"release-main-completed.json").read_text())["status"] == "PASS"
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
            rows = list(csv.DictReader(io.StringIO(table.read_text())))
            assert [r for r in rows if r["candidate_id"] == t.identity and r["parameter"] in t.parameters] == json.loads(
                (t.lane/"previous-table-rows.json").read_text())
            for p in t.parameters:
                accepted = package(t,p)
                for row in rows:
                    if row["candidate_id"] == t.identity and row["parameter"] == p:
                        for key, value in accepted["statistics"]["wall"]["candidate"][row["operation"]].items():
                            row[key] = str(value) if key == "samples" else f"{value:.6f}"
            stream = io.StringIO()
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
            table.write_text(stream.getvalue())
            save(t.lane/"released.json", dict(status="PASS", replaced_rows=6, table_sha256=sha(table)))
    else:
        raise ValueError(phase)
    print("QILIN RELEASE PHASE PASS", phase, flush=True)


if __name__ == "__main__":
    release(sys.argv[1])
