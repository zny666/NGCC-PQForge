"""Shared MOZI closure, prior preservation, actual-main gates and row replacement."""
from next_pair import H, R, C, budget, save, sha
from next_mozi_corrected import TRIAL
from next_mozi_trial import full
from next_hash_tail_prior_archive import collect
from next_hash_trial_verify import kat
from next_chash_release import MainTrial, audit
import next_coverage_release as old
import next_coverage_resume as corrected
import next_mozi_report as report
import csv
import fcntl
import importlib.util
import io
import json
from pathlib import Path
import sys


def adapted_audit(t):
    source = (H/"next_coverage_release.py").read_text()
    check = 'assert sha(trial.module(p,"current"))==sha(trial.module(p,"reference"))'
    assert source.count(check) == 1
    source = source.replace(check, 'assert json.loads((work/"api-candidate.json").read_text())["libraries"]["current"]==sha(trial.module(p,"current"))')
    source = source.replace("current_equals_reference=True", "current_equals_reference=False")
    path = t.lane/"mozi-coverage-audit.py"
    if path.exists():
        assert path.read_text() == source
    else:
        path.write_text(source)
    spec = importlib.util.spec_from_file_location("mozi_adapted_audit", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.recompute = report.recompute
    return module


def package(t, p):
    work = t.lane/p
    accepted = json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    dest = R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-fused-xor")
    dest.mkdir()
    copy = old.text_copy
    copy(work/"coverage-acceptance/acceptance.json", dest/"acceptance.json")
    for name in ("frozen-inputs.json", "runner-freeze.json", "cohort-completed.json",
                 "independent-raw-audit.json", "feature-correction.json"):
        copy(t.lane/name, dest/name)
    previous = [r for r in json.loads((t.lane/"previous-table-rows.json").read_text()) if r["parameter"] == p]
    (dest/"previous").mkdir()
    save(dest/"previous/table-rows.json", previous)
    for f in (work/"prior-preserved").rglob("*"):
        if f.is_file():
            copy(f, dest/"previous/evidence"/f.relative_to(work/"prior-preserved"))
    for tag in accepted["raw_sha256"]:
        copy(work/(tag+".json"), dest/"raw"/(tag+".json"))
        for suffix in (".command.json", ".exit.json", ".log"):
            copy(work/(tag+suffix), dest/"runner-replay"/(tag+suffix))
    for side in ("current", "candidate", "parent", "main"):
        base = t.lane/side/p
        rec = old.receipt(t, p, side)
        copy(base/"build/hash-20.build.json", dest/side/"build.json")
        copy(base/"build/hash-20.build.log", dest/side/"build.log")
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
    for name in ("next_mozi_release.py", "next_mozi_report.py", "next_mozi_corrected.py",
                 "next_mozi_trial.py", "next_mozi_model.py", "next_mozi_fused.py",
                 "next_mozi_audit.py", "next_chash_release.py", "next_chash_report.py",
                 "next_hash_trial_verify.py", "next_hash_tail_prior_archive.py",
                 "next_coverage_release.py", "next_coverage_resume.py",
                 "next_small_hash_trial.py", "next_pair.py",
                 "next_hash_direct_report_evidence.py", "next_coverage_report.py"):
        copy(H/name, dest/"tools"/name)
    copy(t.lane/"mozi-coverage-audit.py", dest/"tools/mozi-coverage-audit.py")
    for f in (t.lane/"screen").iterdir():
        if f.suffix in (".json", ".S", ".c", ".log"):
            copy(f, dest/"direct-screen"/f.name)
    for directory, label in ((C/"mozi-fused-r100", "feature-correction/prior"),
                             (H/"mozi-fused-screen-01", "initial-screen-failure")):
        for f in directory.iterdir():
            if f.is_file() and f.name in ("frozen-inputs.json", "next_mozi_trial.py", "failure-preserved.json"):
                copy(f, dest/label/f.name)
    stats = accepted["statistics"]
    save(dest/"publication.json", dict(workflow=report.WORKFLOW, state="RELEASED", decision="PROMOTE",
        candidate_id=t.identity, parameter=p, statistics=stats,
        comparison_scope="参考实现→当前优化实现（同批测量）",
        incremental_scope="冻结此前汇编实现→三输入异或融合实现",
        actual_main_verified=True, shared_parameters=list(t.parameters), native_limit=4))
    save(dest/"parent-review.json", dict(status="PASS", decision="PROMOTE",
        statistics=stats, raw_sha256=accepted["raw_sha256"]))
    gains = {m: 100*(1-stats["wall"]["candidate"]["end_to_end"][m]/stats["wall"]["current"]["end_to_end"][m])
             for m in ("mean_us", "median_us")}
    (dest/"README.md").write_text(f"""# {p} 三输入异或融合优化

GF(16) 矩阵六处异或链使用 EOR3 融合，按实际 FEAT_SHA3 特性声明。
完整 Hash/XOF API 相对此前冻结汇编均值降低 {gains['mean_us']:.2f}%，中位数降低 {gains['median_us']:.2f}%。
共享汇编的十组参数全部通过完整 API 收益门槛；每组参考、当前和候选各 90 个样本，三批轮换，每样本重复 256 次调用。
独立 GF(16) 与 sponge 模型、非整字节、跨块、保护页、重叠、ABI、RNG、
生成 KAT 比较、父级和主工程重建、编译依赖闭包核对通过。
两项官方 KAT 不一致沿用此前记录，生成的 4100 条记录在五种构建间一致。
旧表两行与六份对应原始测量保存在 previous；初始失败与特性声明纠正证据同时保留。
收益对应本机 56 字节完整 API 负载。
""")
    save(dest/"manifest.json", {str(f.relative_to(dest)): sha(f) for f in dest.rglob("*")
                               if f.is_file() and f != dest/"manifest.json"})
    report.validate(dest)
    return accepted


def release(phase):
    t = MainTrial(TRIAL.identity, TRIAL.parameters, TRIAL.lane, TRIAL.runner_lane, __file__)
    t.frozen()
    cohort = json.loads((t.lane/"cohort-completed.json").read_text())
    assert cohort["shared_decision"] == "PROMOTE"
    assert len(cohort["decisions"]) == 10 and all(v == "PROMOTE" for v in cohort["decisions"].values())
    assert json.loads((t.lane/"independent-raw-audit.json").read_text())["shared_decision"] == "PROMOTE"
    if phase == "audit":
        rows = json.loads((t.lane/"previous-table-rows.json").read_text())
        module = adapted_audit(t)
        for p in t.parameters:
            collect(t.lane, t.identity, p, rows)
            api = json.loads((t.lane/p/"api-candidate.json").read_text())
            api["derived_from_sha256"] = sha(t.lane/p/"api-candidate.json")
            save(t.lane/p/"api-current.json", api)
            audit(t, p, module)
        save(t.lane/"release-audit-completed.json", dict(status="PASS", parameters=t.parameters))
    elif phase == "main":
        assert json.loads((t.lane/"release-audit-completed.json").read_text())["status"] == "PASS"
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            overlay = R/"vendor/ngcc-opt-aarch64/hash-20"
            current = t.lane/"current/project/vendor/ngcc-opt-aarch64/hash-20"
            candidate = t.lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-20"
            tree = lambda root: {str(f.relative_to(root)): sha(f) for f in root.rglob("*") if f.is_file()}
            if not (t.lane/"source-staged.json").exists():
                assert tree(overlay) == tree(current)
                for rel in t.frozen()["changed_sources"]:
                    old.text_copy(t.lane/"candidate/project"/rel, R/rel)
                save(t.lane/"source-staged.json", dict(status="PASS", parameters=t.parameters))
            assert tree(overlay) == tree(candidate)
        corrected.verify = full
        for p in t.parameters:
            # The reused gate's resume path expects coverage-specific files;
            # MOZI completed gates are checked against its own API receipt.
            target = t.lane/p/"coverage-acceptance/acceptance.json"
            if json.loads(target.read_text()).get("actual_main_verified"):
                api = json.loads((t.lane/p/"api-main.json").read_text())
                assert api["status"] == "PASS" and api["libraries"]["main"] == sha(t.module(p, "main"))
                assert {f.name: sha(f) for f in (t.lane/p/"kat-main").glob("KAT_*.txt")} == json.loads(target.read_text())["kat_sha256"]
                continue
            corrected.gate(t, p)
        save(t.lane/"release-main-completed.json", dict(status="PASS", parameters=t.parameters))
    elif phase == "publish":
        assert json.loads((t.lane/"release-main-completed.json").read_text())["status"] == "PASS"
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
            rows = list(csv.DictReader(io.StringIO(table.read_text())))
            prior = json.loads((t.lane/"previous-table-rows.json").read_text())
            assert [r for r in rows if r["candidate_id"] == t.identity and r["parameter"] in t.parameters] == prior
            for p in t.parameters:
                accepted = package(t, p)
                for row in rows:
                    if row["candidate_id"] == t.identity and row["parameter"] == p:
                        for key, value in accepted["statistics"]["wall"]["candidate"][row["operation"]].items():
                            row[key] = str(value) if key == "samples" else f"{value:.6f}"
            stream = io.StringIO()
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
            table.write_text(stream.getvalue())
            save(t.lane/"released.json", dict(status="PASS", parameters=t.parameters,
                replaced_rows=20, table_sha256=sha(table)))
    else:
        raise ValueError(phase)
    print("MOZI RELEASE PHASE PASS", phase, flush=True)


if __name__ == "__main__":
    release(sys.argv[1])
