"""Seal four source-bound signature stream releases and replace final table rows."""
import csv
import fcntl
import gzip
import io
import json
import re
import shutil
from pathlib import Path
import next_focus_compass_stream_gates as g
from next_pair import H, R, C, save, sha
import verify_compass_sig_stream_evidence_release as report


def copy(source, target):
    source, target = Path(source), Path(target)
    assert source.suffix not in (".so", ".dylib", ".a", ".o", ".pyc")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def package(p, previous):
    a = json.loads((g.G/p/"main-acceptance.json").read_text())
    st, hashes, fp, decision = report.recompute(g.L/p, "sign-06", p)
    assert a["actual_main_verified"] and decision == "PROMOTE" and a["statistics"] == st
    d = R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-matrix-stream")
    assert not d.exists()
    d.mkdir()
    a["normalized_flags"] = {}
    for side in ("current", "candidate", "parent", "main"):
        base = (g.G if side in ("parent", "main") else g.L)/side/p
        rec = json.loads((base/"build/sign-06.build.json").read_text())
        root = R if side == "main" else (g.G if side == "parent" else g.L)/side/"project"
        a["normalized_flags"][side] = {key: rec[key].replace(str(root), "<PROJECT>") for key in ("compile_flags", "cxxflags", "assembly_flags")}
        copy(base/"build/sign-06.build.json", d/side/"build.json")
        copy(base/"build/sign-06.build.log", d/side/"build.log")
        for rel in rec["inputs_sha256"]:
            copy(Path(rec["source_snapshot"])/rel, d/side/"source"/rel)
        check = g.G/("checks-"+side)/p if side in ("parent", "main") else g.L/p
        for name in ("independent-api.json", "matrix-sampler-oracle.json"):
            copy(check/name, d/side/name)
        if side in ("parent", "main"):
            copy(check/"sampler-abi.json", d/side/"sampler-abi.json")
    for side, closure in a["closures"].items():
        for path in closure:
            copy(path, d/"compiled-closure"/side/path.lstrip("/"))
    for tag in hashes:
        copy(g.L/p/(tag+".json"), d/"raw"/(tag+".json"))
        for suffix in (".command.json", ".exit.json", ".log"):
            copy(g.L/p/(tag+suffix), d/"runner-replay"/(tag+suffix))
    a["submitted_kat_records"] = {}
    a["submitted_kat_binding"] = "canonical-strict-manifest"
    a["submitted_manifest_sha256"] = sha(R/"vendor/ngcc/sign-06/kat.sha256")
    a["canonical_kat_sha256"] = {}
    copy(R/"vendor/ngcc/sign-06/kat.sha256", d/"submitted-kat/kat.sha256")
    author = {label: digest for digest, mode, label in
              (line.split() for line in (R/"vendor/ngcc/sign-06/kat.sha256").read_text().splitlines()) if mode == "strict"}
    for side in report.SIDES:
        copy(g.G/p/("kat-"+side+".json"), d/"generated-kat"/side/"receipt.json")
        copy(g.G/p/("kat-"+side)/"kat.log", d/"generated-kat"/side/"kat.log")
    for name, value in a["full_kat_sha256"].items():
        source = g.G/p/"kat-main/kat-generated"/name
        assert sha(source) == value
        a["canonical_kat_sha256"][name] = report.canonical(source.read_bytes())
        assert a["canonical_kat_sha256"][name] == author[p+"/"+name]
        counts = re.findall(rb"^Count = (\d+)$", source.read_bytes(), re.M)
        assert counts and counts == [str(i).encode() for i in range(len(counts))]
        a["submitted_kat_records"][name] = len(counts)
        # The repository keeps author canonical digests; retain reconstructed
        # raw bytes separately and explicitly bind them to that strict manifest.
        for folder, file in (("generated-kat/shared", source), ("submitted-kat", source)):
            target = d/folder/(name+".gz")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(gzip.compress(file.read_bytes(), mtime=0))
    prior = C.parent/"repo-compat/qualified-all/sign-06"
    entry = next(x for x in json.loads((prior/"results.json").read_text())["results"] if x["parameter"] == p)
    for name in ("results.json", "plan.json"):
        copy(prior/name, d/"previous"/name)
    for rec in entry["records"]:
        source = prior/rec["raw"]
        assert sha(source) == rec["sha256"]
        copy(source, d/"previous/raw"/source.name)
    save(d/"previous/table-rows.json", [r for r in previous if r["candidate_id"] == "sign-06" and r["parameter"] == p])
    for name in ("frozen-inputs.json", "runner-freeze.json"):
        copy(g.L/name, d/name)
    for name in ("next_focus_compass_stream_trial.py", "next_focus_compass_stream_screen.py",
                 "next_focus_compass_sig_trial.py", "next_focus_compass_sig_screen.py",
                 "next_focus_compass_stream_gates.py", "next_focus_compass_stream_publish.py",
                 "next_small_hash_trial.py", "next_hash_direct_acceptance_resume.py",
                 "next_pair.py", "next_guarded_region.py", "compass_sig_matrix_stream.h"):
        copy(H/name, d/"tools"/name)
    copy(R/"tools/verify_compass_sig_stream_evidence.py", d/"tools/verify_compass_sig_stream_evidence.py")
    copy(R/"tools/verify_compass_sig_stream_evidence_release.py", d/"tools/verify_compass_sig_stream_evidence_release.py")
    copy(H.parent/"four-worker-budget/budget.py", d/"tools/budget.py")
    copy(H.parent/"breadth-r06/parent_signature_api.py", d/"tools/parent_signature_api.py")
    copy(H.parent/"breadth-r03/parent_kem_api.py", d/"tools/parent_kem_api.py")
    copy(C/"focus-compass-sig-stream-screen-r146/screen.json", d/"screen.json")
    runner = json.loads((g.L/"runner-freeze.json").read_text())
    source = C/"feilian512-breadth-r23/installed/project/tools/ngcc_runner.c"
    assert sha(source) == runner["source_sha256"] and sha(runner["core"]) == runner["core_sha256"]
    assert sha(g.L/"timing-runner") == runner["sha256"]
    copy(source, d/"tools/ngcc_runner.c")
    save(d/"tools/core-receipt.json", dict(path=runner["core"], sha256=runner["core_sha256"]))
    save(d/"acceptance.json", a)
    save(d/"parent-review.json", dict(status="PASS", decision="PROMOTE", statistics=st, raw_sha256=hashes))
    save(d/"publication.json", dict(workflow=report.WORKFLOW, state="RELEASED", decision="PROMOTE",
         candidate_id="sign-06", parameter=p, statistics=st, actual_main_verified=True,
         comparison_scope="此前优化签名实现→矩阵按需生成 SM3 流（同批增量）", samples_per_side=90, native_limit=4))
    current, candidate = st["wall"]["current"]["end_to_end"], st["wall"]["candidate"]["end_to_end"]
    (d/"README.md").write_text(f"""# {p} 矩阵按需生成

完整签名流程平均耗时降低 {(1-candidate['mean_us']/current['mean_us'])*100:.2f}%，
中位数降低 {(1-candidate['median_us']/current['median_us'])*100:.2f}%。
参考、当前、候选各 90 个样本，三批轮换测量，单线程且输入指纹一致。

矩阵采样只生成实际消耗的 SM3 输出，保留前 2048 字节和跨段扩展的
种子、nonce 与计数器编码。公开流接口保持兼容。
每参数 777 次独立 hashlib 采样检查、完整整数 NTT 模型、
46 组密钥/签名/随机数状态对照、页面边界与 ABI、完整提交 KAT、
独立二次构建及实际仓库构建均通过。
提交 KAT 以作者 strict 规范化 SHA256 清单核对；
submitted-kat 中保留该清单及与其匹配的生成原文。

原始样本、前序表与原始数据、五侧编译依赖、源码、KAT 和检查记录
均封存。当前主性能表直接采用本轮结果。
数据对应当前 macOS AArch64 主机、单线程和固定样本负载。
""")
    save(d/"manifest.json", {str(f.relative_to(d)): sha(f) for f in d.rglob("*") if f.is_file() and f.name != "manifest.json"})
    report.validate(d)
    return st


def publish():
    assert json.loads((g.G/"main-completed.json").read_text())["status"] == "PASS"
    previous = list(csv.DictReader((g.L/"previous-comparison.csv").open()))
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        rows = list(csv.DictReader(table.open()))
        fields = list(rows[0])
        assert [r for r in rows if r["candidate_id"] == "sign-06"] == [r for r in previous if r["candidate_id"] == "sign-06"]
        stats = {p: package(p, previous) for p in g.T.parameters}
        for row in rows:
            if row["candidate_id"] == "sign-06" and row["parameter"] in stats:
                stat = stats[row["parameter"]]["wall"]["candidate"][row["operation"]]
                row.update({k: str(v) if k == "samples" else f"{v:.6f}" for k, v in stat.items()})
        out = io.StringIO()
        writer = csv.DictWriter(out, fields)
        writer.writeheader()
        writer.writerows(rows)
        temp = table.with_suffix(".stream.tmp")
        temp.write_text(out.getvalue())
        temp.replace(table)
        save(g.G/"released.json", dict(status="PASS", parameters=g.T.parameters, comparison_sha256=sha(table)))
    print("COMPASS SIG FOUR MATRIX STREAM PROFILES RELEASED", flush=True)


if __name__ == "__main__":
    publish()
