"""Seal pointwise evidence and install independently confirmed final rows."""
import csv
import fcntl
import gzip
import io
import json
from pathlib import Path
import next_focus_polarlac_pointwise_release as release
import next_focus_polarlac_pointwise_screen as screen
from next_pair import R, H, save, sha
from next_coverage_release import text_copy as copy
import sys
sys.path.insert(0, str(R / "tools"))
import verify_polarlac_pointwise_evidence as verifier

T, G = release.T, release.G

def package(p, previous):
    d = R / "benchmarks/ngcc-opt-aarch64/evidence" / (p.lower() + "-pointwise")
    d.mkdir()
    a = json.loads((G / p / "acceptance.json").read_text())
    st, hashes, fp, decision = verifier.recompute(release.confirmation.L / p, "kem-30", p)
    assert decision == "PROMOTE" and (st, hashes, fp) == (a["statistics"], a["raw_sha256"], a["fingerprints"])
    for side in ("current", "candidate", "parent", "main"):
        base = T.lane / side / p
        rec = release.receipt(p, side)
        for suffix in ("json", "log"):
            copy(base / "build" / ("kem-30.build." + suffix), d / side / ("build." + suffix))
        for rel in rec["inputs_sha256"]:
            copy(Path(rec["source_snapshot"]) / rel, d / side / "source" / rel)
        for name in ("api", "oracle", "runner-abi", "symmetric", "decoder"):
            copy(T.lane / p / (name + "-" + side + ".json"), d / side / (name + ".json"))
        for file in (T.lane / p / ("api-records-" + side)).iterdir():
            if file.is_file():
                copy(file, d / side / "api-records" / file.name)
        copy(G / p / ("pointwise-" + side + ".json"), d / side / "pointwise.json")
    for side, closure in a["closures"].items():
        for path in closure:
            copy(path, d / "compiled-closure" / side / path.lstrip("/"))
    for tag in hashes:
        for suffix in (".json", ".command.json", ".exit.json", ".log"):
            copy(release.confirmation.L / p / (tag + suffix),
                 d / ("raw" if suffix == ".json" else "runner-replay") / (tag + suffix))
    first = json.loads((T.lane / p / "timing-review.json").read_text())
    copy(T.lane / p / "timing-review.json", d / "initial/review.json")
    for tag in first["raw_sha256"]:
        copy(T.lane / p / (tag + ".json"), d / "initial/raw" / (tag + ".json"))
    copy(T.lane / "previous-comparison.csv", d / "previous/comparison.csv")
    save(d / "previous/table-rows.json", [r for r in previous if r["candidate_id"] == "kem-30" and r["parameter"] == p])
    prior = R / "benchmarks/ngcc-opt-aarch64/evidence" / (p.lower() + "-new-coverage")
    save(d / "previous/accepted-package.json", dict(path=str(prior.relative_to(R)), manifest_sha256=sha(prior / "manifest.json")))
    for file in (screen.L / p).iterdir():
        if file.is_file() and file.suffix not in (".o", ".dylib") and file.name not in ("native", "sanitized"):
            copy(file, d / "primitive" / file.name)
    for side in ("reference", "current", "candidate", "parent", "main"):
        copy(T.lane / p / ("kat-" + side + ".exit.json"), d / "generated-kat" / side / "exit.json")
        copy(T.lane / p / ("kat-" + side + ".log"), d / "generated-kat" / side / "kat.log")
        for name in a["kat_sha256"]:
            src = T.lane / p / ("kat-" + side) / name
            target = d / "generated-kat" / side / (name + ".gz")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(gzip.compress(src.read_bytes(), mtime=0))
    for tag in ("native-symmetric", "native-sanitized", "native-sanitized-compile", "allocation", "allocation-compile"):
        for suffix in (".json", ".log", ".command.json", ".exit.json"):
            src = T.lane / p / (tag + suffix)
            if src.exists():
                copy(src, d / "native-symmetric" / src.name)
    for name in ("frozen-inputs.json", "runner-freeze.json", "api-helper-adaptation.json"):
        copy(T.lane / name, d / name)
    for name in ("next_focus_polarlac_pointwise_screen.py", "next_focus_polarlac_pointwise_trial.py",
                 "next_focus_polarlac_pointwise_confirm.py", "next_focus_polarlac_pointwise_release.py",
                 "next_focus_polarlac_pointwise_release_resume.py", "next_focus_polarlac_pointwise_publish.py",
                 "next_focus_polarlac_f_trial.py", "next_polarlac_family_trial.py",
                 "next_polarlac_large_trial.py", "next_polarlac_whole_resume.py",
                 "next_pair.py", "next_guarded_region.py", "next_small_hash_trial.py"):
        copy(H / name, d / "tools" / name)
    for name in ("verify_polarlac_pointwise_evidence.py", "verify_scloud_fused_evidence.py"):
        copy(R / "tools" / name, d / "tools" / name)
    copy(H.parent / "four-worker-budget/budget.py", d / "tools/budget.py")
    save(d / "acceptance.json", a)
    save(d / "parent-review.json", dict(status="PASS", decision="PROMOTE", raw_sha256=hashes))
    save(d / "publication.json", dict(workflow=verifier.WORKFLOW, state="RELEASED", decision="PROMOTE",
         candidate_id="kem-30", parameter=p, statistics=st, actual_main_verified=True,
         comparison_scope="此前安装实现→八块并行 NEON 点乘（增量）", samples_per_side=90, native_limit=4))
    w = st["wall"]
    gains = {m: 100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m]) for m in ("mean_us", "median_us")}
    (d / "README.md").write_text(f"""# {p} 八块并行点乘

完整 KEM 平均耗时降低 {gains['mean_us']:.2f}%，中位数降低 {gains['median_us']:.2f}%。
NEON 同时计算八个八系数小块，保留 int16_t 转换及 Montgomery 代表元。
输出与输入完全别名时直接计算，部分重叠时沿用原始顺序。
10,240 组完整整数、别名和页面边界模型及 ASan/UBSan 检查通过。
实际当前、候选、二次构建及主树库各通过 3,584 组整数、别名和 ABI 检查。
完整 KEM API、失败路径、165 字节随机数状态、SM3、编译依赖和主树验证通过。
首轮与独立二次构建复测均通过，最终表采用复测数据，各侧 90 个样本。

完整生成 KAT 各含 100 条，参考、当前、候选、二次构建和主树五侧内容一致。
参考实现原有的作者测试向量不匹配仍存在，KAT 命令返回 2；此处验证生成结果一致性。
前序最终表、已接受证据哈希、两轮原始样本和完整生成 KAT 均保留。测试主机为 macOS AArch64。
""")
    save(d / "manifest.json", {str(f.relative_to(d)): sha(f) for f in d.rglob("*") if f.is_file() and f.name != "manifest.json"})
    verifier.validate(d)
    return st

def main():
    assert json.loads((G / "completed.json").read_text())["status"] == "PASS"
    previous = list(csv.DictReader((T.lane / "previous-comparison.csv").open()))
    with (H.parent / "main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
        rows = list(csv.DictReader(table.open()))
        assert [r for r in rows if r["candidate_id"] == "kem-30"] == [r for r in previous if r["candidate_id"] == "kem-30"]
        stats = {p: package(p, previous) for p in T.parameters}
        for row in rows:
            if row["candidate_id"] == "kem-30" and row["parameter"] in stats:
                row.update({k: str(v) if k == "samples" else f"{v:.6f}"
                            for k,v in stats[row["parameter"]]["wall"]["candidate"][row["operation"]].items()})
        out = io.StringIO()
        writer = csv.DictWriter(out, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
        table.write_text(out.getvalue())
        save(G / "released.json", dict(status="PASS", parameters=T.parameters, comparison_sha256=sha(table)))
    print("POLAR POINTWISE FINAL DATA RELEASED", flush=True)

if __name__ == "__main__":
    main()
