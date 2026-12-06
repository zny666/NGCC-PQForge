"""Seal confirmed digest cohorts, retaining the actual prior accepted releases."""
import csv
import fcntl
import gzip
import io
import json
import re
import shutil
import sys
from pathlib import Path
from next_pair import H, R, C, save as save_raw, sha
sys.path.insert(0, str(R / "tools"))
import verify_compass_digest_evidence as report
import verify_compass_sig_stream_evidence_release as sig
import verify_compass_matrix4_evidence as kem

EV = R / "benchmarks/ngcc-opt-aarch64/evidence"

def save(path, value):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    save_raw(path, value)

def copy(source, dest):
    source, dest = Path(source), Path(dest)
    assert source.suffix not in (".so", ".dylib", ".o", ".a", ".pyc")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)

def package(identity, p, previous):
    is_sig = identity == "sign-06"
    lane = C / ("focus-compass-digest-kem-r170" if is_sig else "focus-compass-kem-digest-r171")
    gates = C / ("focus-compass-digest-gates-r172" if is_sig else "focus-compass-kem-digest-gates-r174")
    confirmation = C / ("focus-compass-digest-confirm-r173" if is_sig else "focus-compass-kem-digest-confirm-r175")
    validator = sig if is_sig else kem
    d = EV / (p.lower() + "-digest")
    if (d / "manifest.json").exists():
        report.validate(d)
        return json.loads((d / "publication.json").read_text())["statistics"]
    d.mkdir(exist_ok=True)
    a = json.loads((gates / p / ("main-acceptance.json" if is_sig else "main-gates.json")).read_text())
    st, hashes, fp, decision = validator.recompute(confirmation / p, identity, p)
    assert decision == "PROMOTE" and a["actual_main_verified"]
    a.update(statistics=st, raw_sha256=hashes, fingerprints=fp, publication_pending=False, normalized_flags={})
    copy(confirmation / p / "confirmation.json", d / "confirmation.json")
    first, first_hashes, first_fp, first_decision = validator.recompute(lane / p, identity, p)
    assert first_decision == "PROMOTE" and first_fp == fp
    save(d / "initial/review.json", dict(statistics=first, raw_sha256=first_hashes, fingerprints=first_fp))
    for source, folder, records in ((lane/p, "initial/raw", first_hashes), (confirmation/p, "raw", hashes)):
        for tag in records:
            copy(source / (tag+".json"), d / folder / (tag+".json"))
            for suffix in (".command.json", ".exit.json", ".log"):
                copy(source / (tag+suffix), d / (folder+"-replay") / (tag+suffix))
    for side in ("current", "candidate", "parent", "main"):
        base = (gates if side in ("parent", "main") else lane) / side / p
        build = json.loads((base / "build" / (identity+".build.json")).read_text())
        root = R if side == "main" else (gates if side == "parent" else lane) / side / "project"
        a["normalized_flags"][side] = {key:build[key].replace(str(root), "<PROJECT>")
                                      for key in ("compile_flags", "cxxflags", "assembly_flags")}
        for suffix, target in ((".build.json", "build.json"), (".build.log", "build.log")):
            copy(base / "build" / (identity+suffix), d / side / target)
        for rel in build["inputs_sha256"]:
            copy(Path(build["source_snapshot"]) / rel, d / side / "source" / rel)
        if is_sig:
            check = gates / ("checks-"+side) / p if side in ("parent", "main") else lane / p
            for name in ("independent-api.json", "matrix-sampler-oracle.json"):
                copy(check / name, d / side / name)
            if side in ("parent", "main"):
                copy(check / "sampler-abi.json", d / side / "sampler-abi.json")
    for side, closure in a["closures"].items():
        for path in closure:
            copy(path, d / "compiled-closure" / side / path.lstrip("/"))
    if is_sig:
        screen = C / "focus-compass-digest-r169"
        copy(screen / "screen.json", d / "screen.json")
        a["submitted_kat_binding"] = "canonical-strict-manifest"
        manifest = R / "vendor/ngcc/sign-06/kat.sha256"
        a["submitted_manifest_sha256"] = sha(manifest)
        copy(manifest, d / "submitted-kat/kat.sha256")
        author = {label:digest for digest, mode, label in
                  (line.split() for line in manifest.read_text().splitlines()) if mode == "strict"}
        a["canonical_kat_sha256"], a["submitted_kat_records"] = {}, {}
        for side in sig.SIDES:
            copy(gates/p/("kat-"+side+".json"), d/"generated-kat"/side/"receipt.json")
            copy(gates/p/("kat-"+side)/"kat.log", d/"generated-kat"/side/"kat.log")
        for name, value in a["full_kat_sha256"].items():
            content = (gates/p/"kat-main/kat-generated"/name).read_bytes()
            assert sha(gates/p/"kat-main/kat-generated"/name) == value
            a["canonical_kat_sha256"][name] = sig.canonical(content)
            assert sig.canonical(content) == author[p+"/"+name]
            counts = re.findall(rb"^Count = (\d+)$", content, re.M)
            assert counts and counts == [str(i).encode() for i in range(len(counts))]
            a["submitted_kat_records"][name] = len(counts)
            for folder in ("generated-kat/shared", "submitted-kat"):
                target = d/folder/(name+".gz")
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(gzip.compress(content, mtime=0))
    else:
        a["transcript_sha256"] = sha(lane/p/"full-transcript.bin")
        for side in ("candidate", "parent", "main"):
            for source, target in ((f"stream-{side}.log", "stream.log"),
                                   (f"independent-{side}.exit.json", "independent.exit.json"),
                                   (f"independent-{side}.log", "independent.log"),
                                   (f"transcript-{side}.bin", "transcript.bin")):
                copy(gates/p/source, d/side/target)
        for side in ("reference", "current", "candidate", "parent", "main"):
            copy(gates/p/("kat-"+side+".json"), d/"generated-kat"/side/"receipt.json")
            for file in (gates/p/("kat-"+side)).rglob("*"):
                if file.is_file() and file.suffix in (".txt", ".log"):
                    copy(file, d/"generated-kat"/side/file.name)
    old = EV / (p.lower() + ("-matrix-stream" if is_sig else "-matrix4"))
    validator.validate(old)
    shutil.copytree(old, d/"previous/release", dirs_exist_ok=True)
    a["previous_manifest_sha256"] = sha(old/"manifest.json")
    copy(lane/"previous-comparison.csv", d/"previous/comparison.csv")
    save(d/"previous/table-rows.json", [r for r in previous if r["candidate_id"] == identity and r["parameter"] == p])
    for name in ("frozen-inputs.json", "runner-freeze.json"):
        copy(lane/name, d/name)
    for file in H.glob("next_focus_compass*"):
        if file.is_file() and file.suffix in (".py", ".h", ".c"):
            copy(file, d/"tools"/file.name)
    for name in ("verify_compass_digest_evidence.py", "verify_compass_matrix4_evidence.py",
                 "verify_compass_sig_stream_evidence.py", "verify_compass_sig_stream_evidence_release.py"):
        copy(R/"tools"/name, d/"tools"/name)
    save(d/"acceptance.json", a)
    save(d/"parent-review.json", dict(status="PASS", decision="PROMOTE", statistics=st, raw_sha256=hashes))
    save(d/"publication.json", dict(workflow=report.WORKFLOWS[identity], state="RELEASED", decision="PROMOTE",
         candidate_id=identity, parameter=p, statistics=st, actual_main_verified=True,
         comparison_scope="此前优化实现→NEON 四路 SM3 摘要转置（独立复测）", samples_per_side=90, native_limit=4))
    gains = {m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/st["wall"]["current"]["end_to_end"][m])
             for m in ("mean_us", "median_us")}
    (d/"README.md").write_text(f"""# {p} 摘要转置优化

完整流程平均耗时下降 {gains['mean_us']:.2f}%，中位数下降 {gains['median_us']:.2f}%。
采用 NEON 四路摘要转置及字节序转换，保留不足四路的输出顺序和边界语义。
主表采用独立重新编译后的第二组测量，参考、当前、候选各 90 样本，
三批轮换、单线程、相同公开输入指纹；首轮原始样本同时封存。

独立 SM3/矩阵/整数数学模型、完整 API、随机数状态、页面边界与 ABI、
完整 KAT、二次构建和实际仓库构建均通过。
{"签名 KAT 按作者 strict 规范化 SHA256 清单核对，并保存生成原文。" if is_sig else "KEM KAT 按作者完整提交清单核对。"}
previous/release 保存实际前序已接受的完整证据，previous/comparison.csv
绑定本轮替换前的主表。收益对应当前 macOS AArch64 主机和固定样本负载。
""")
    save(d/"manifest.json", {str(f.relative_to(d)):sha(f) for f in d.rglob("*") if f.is_file() and f.name != "manifest.json"})
    report.validate(d)
    print("DIGEST SEALED", p, gains, flush=True)
    return st

def publish():
    assert json.loads((C/"compass-digest-main-completed.json").read_text())["status"] == "PASS"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        rows = list(csv.DictReader(table.open()))
        fields = list(rows[0])
        for identity, prefix, lane in (
            ("sign-06", "COMPASS-SIG", "focus-compass-digest-kem-r170"),
            ("kem-11", "COMPASS-KEM", "focus-compass-kem-digest-r171")):
            previous = list(csv.DictReader((C/lane/"previous-comparison.csv").open()))
            assert [r for r in rows if r["candidate_id"] == identity] == [r for r in previous if r["candidate_id"] == identity]
            stats = {f"{prefix}-{n}":package(identity, f"{prefix}-{n}", previous) for n in (128,256,384,512)}
            for row in rows:
                if row["candidate_id"] == identity:
                    st = stats[row["parameter"]]["wall"]["candidate"][row["operation"]]
                    row.update({k:str(v) if k == "samples" else f"{v:.6f}" for k,v in st.items()})
        out = io.StringIO()
        writer = csv.DictWriter(out, fields)
        writer.writeheader()
        writer.writerows(rows)
        temporary = table.with_suffix(".digest.tmp")
        temporary.write_text(out.getvalue())
        temporary.replace(table)
    print("ALL EIGHT COMPASS DIGEST PROFILES RELEASED", flush=True)

if __name__ == "__main__":
    publish()
