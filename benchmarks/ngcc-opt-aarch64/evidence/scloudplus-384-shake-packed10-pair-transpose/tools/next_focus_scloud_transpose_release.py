"""Validate, install and archive the independently confirmed pair layout."""
import csv
import fcntl
import gzip
import io
import json
import shutil
import sys
from types import SimpleNamespace
import next_focus_scloud_transpose_confirm_resume as confirm
import next_focus_scloud_gates as g
from next_pair import H, R, C, save, sha
from next_focus_scloud_main import normalized

t = confirm.t
g.final = SimpleNamespace(base=t, L=t.L, PARAMETERS=t.PARAMETERS)
g.G = C / "focus-scloud-transpose-release-gates-r165"
sys.path.insert(0, str(R / "tools"))
import verify_scloud_transpose_evidence as verifier

def copy(src, dst):
    src, dst = __import__("pathlib").Path(src), __import__("pathlib").Path(dst)
    assert src.suffix not in (".so", ".dylib", ".a", ".o", ".pyc")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)

def install():
    assert json.loads((g.G / "completed.json").read_text())["status"] == "PASS"
    control = t.L / "current/project/vendor/ngcc-opt-aarch64/kem-35"
    candidate = t.L / "candidate/project/vendor/ngcc-opt-aarch64/kem-35"
    dest = R / "vendor/ngcc-opt-aarch64/kem-35"
    with (H.parent / "main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for p in t.PARAMETERS:
            assert verifier.recompute(t.L / p, "kem-35", p)[3] == "PROMOTE"
        for file in control.rglob("*"):
            if file.is_file():
                assert sha(dest / file.relative_to(control)) == sha(file)
        shutil.copy2(candidate / "matrix_asm.c", dest / "matrix_asm.c")
        try:
            for p in t.PARAMETERS:
                g.build(p, "main", R)
                replay = g.replay(p, "main")
                g.bridge(p, "main")
                values = [g.kat(p, s)["generated_sha256"] for s in ("reference", "current", "candidate", "parent", "main")]
                assert all(v == values[0] for v in values)
                closure = g.closure(p, "main")
                a = json.loads((t.L / "candidate" / p / "build/kem-35.build.json").read_text())
                b = json.loads((g.G / "main" / p / "build/kem-35.build.json").read_text())
                assert a["inputs_sha256"] == b["inputs_sha256"]
                ca = json.loads((g.G / p / "dependencies-candidate.json").read_text())
                assert normalized(ca, t.L / "candidate/project", a["source_snapshot"]) == normalized(closure, R, b["source_snapshot"])
                for key in ("compile_flags", "cxxflags", "assembly_flags"):
                    assert a[key].replace(str(t.L / "candidate/project"), "<PROJECT>") == b[key].replace(str(R), "<PROJECT>")
                st, hashes, fp, decision = verifier.recompute(t.L / p, "kem-35", p)
                assert decision == "PROMOTE" and replay["fingerprints"] == fp
                acc = json.loads((g.G / p / "private-acceptance.json").read_text())
                acc.update(actual_main_verified=True, statistics=st, raw_sha256=hashes, fingerprints=fp,
                           modules={s: sha(g.module(p, s)) for s in ("reference", "current", "candidate", "parent", "main")},
                           closures={s: json.loads((g.G / p / ("dependencies-" + s + ".json")).read_text())
                                     for s in ("reference", "current", "candidate", "parent", "main")},
                           full_kat_sha256=values[0])
                save(g.G / p / "main-acceptance.json", acc)
                print("SCLOUD TRANSPOSE ACTUAL MAIN VERIFIED", p, flush=True)
        except Exception:
            shutil.copy2(control / "matrix_asm.c", dest / "matrix_asm.c")
            save(g.G / "rollback.json", dict(status="RESTORED_PREDECESSOR", source_sha256=sha(dest / "matrix_asm.c")))
            raise
        save(g.G / "main-completed.json", dict(status="PASS", parameters=t.PARAMETERS))

def package(p, previous):
    d = R / "benchmarks/ngcc-opt-aarch64/evidence" / (p.lower() + "-pair-transpose")
    d.mkdir()
    a = json.loads((g.G / p / "main-acceptance.json").read_text())
    a["normalized_flags"] = {}
    for side in ("current", "candidate", "parent", "main"):
        base = (g.G if side in ("parent", "main") else t.L) / side / p
        rec = json.loads((base / "build/kem-35.build.json").read_text())
        root = R if side == "main" else (g.G if side == "parent" else t.L) / side / "project"
        a["normalized_flags"][side] = {key: rec[key].replace(str(root), "<PROJECT>")
                                       for key in ("compile_flags", "cxxflags", "assembly_flags")}
        copy(base / "build/kem-35.build.json", d / side / "build.json")
        copy(base / "build/kem-35.build.log", d / side / "build.log")
        for rel in rec["inputs_sha256"]:
            copy(__import__("pathlib").Path(rec["source_snapshot"]) / rel, d / side / "source" / rel)
        for name in ("replay", "hash-bridge"):
            copy(g.G / p / (name + "-" + side + ".json"), d / side / (name + ".json"))
    for side, closure in a["closures"].items():
        for path in closure:
            copy(path, d / "compiled-closure" / side / path.lstrip("/"))
    for tag in a["raw_sha256"]:
        copy(t.L / p / (tag + ".json"), d / "raw" / (tag + ".json"))
        for suffix in (".command.json", ".exit.json", ".log"):
            copy(t.L / p / (tag + suffix), d / "runner-replay" / (tag + suffix))
    for side in ("reference", "current"):
        for suffix in (".json", ".command.json", ".exit.json", ".log"):
            copy(t.L / p / ("full-api-" + side + suffix), d / "full-api" / (side + suffix))
    initial = confirm.confirmation.FIRST
    if not (initial / p).exists():
        initial = confirm.confirmation.SECOND
    copy(initial / p / "timing-review.json", d / "initial/review.json")
    for tag in json.loads((initial / p / "timing-review.json").read_text())["raw_sha256"]:
        copy(initial / p / (tag + ".json"), d / "initial/raw" / (tag + ".json"))
    copy(t.L / "previous-comparison.csv", d / "previous/comparison.csv")
    save(d / "previous/table-rows.json", [r for r in previous if r["candidate_id"] == "kem-35" and r["parameter"] == p])
    # Preserve the preceding accepted package where a fused release exists.
    old = R / "benchmarks/ngcc-opt-aarch64/evidence" / (p.lower() + "-fused-squeeze")
    if old.exists():
        save(d / "previous/accepted-package.json", dict(path=str(old.relative_to(R)),
             manifest_sha256=sha(old / "manifest.json")))
    model = C / "focus-scloud-transpose-gates-r158"
    for name in ("pair-model.json", "pair-layout-model.c", "pair-model.log", "pair-sanitized.log"):
        copy(model / name, d / name)
    for side in ("reference", "current", "candidate", "parent", "main"):
        copy(g.G / p / ("kat-" + side + ".json"), d / "generated-kat" / side / "receipt.json")
        copy(g.G / p / ("kat-" + side) / "kat.log", d / "generated-kat" / side / "kat.log")
    for name, digest in a["full_kat_sha256"].items():
        generated = g.G / p / "kat-main/kat-generated" / name
        submitted = R / "vendor/ngcc/kem-35/Implementations and Test_Vectors/Test_Vectors" / name
        assert sha(generated) == sha(submitted) == digest
        for src, folder in ((generated, "generated-kat/shared"), (submitted, "submitted-kat")):
            target = d / folder / (name + ".gz")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(gzip.compress(src.read_bytes(), mtime=0))
    for name in ("freeze.json", "runner-freeze.json"):
        copy(t.L / name, d / name)
    for name in ("next_focus_scloud_transpose.py", "next_focus_scloud_transpose_remaining.py",
                 "next_focus_scloud_transpose_gates.py", "next_focus_scloud_transpose_remaining_gates.py",
                 "next_focus_scloud_transpose_confirm.py", "next_focus_scloud_transpose_confirm_resume.py",
                 "next_focus_scloud_transpose_release.py", "next_focus_scloud_fused.py",
                 "next_focus_scloud_gates.py", "next_pair.py", "next_guarded_region.py",
                 "next_hash_direct_acceptance_resume.py"):
        copy(H / name, d / "tools" / name)
    for name in ("verify_scloud_transpose_evidence.py", "verify_scloud_fused_evidence.py"):
        copy(R / "tools" / name, d / "tools" / name)
    copy(H.parent / "four-worker-budget/budget.py", d / "tools/budget.py")
    save(d / "acceptance.json", a)
    save(d / "parent-review.json", dict(status="PASS", decision="PROMOTE", raw_sha256=a["raw_sha256"]))
    save(d / "publication.json", dict(workflow=verifier.WORKFLOW, state="RELEASED", decision="PROMOTE",
         candidate_id="kem-35", parameter=p, statistics=a["statistics"], actual_main_verified=True,
         comparison_scope="此前安装实现→NEON 成对矩阵转置（增量）", samples_per_side=90, native_limit=4))
    w = a["statistics"]["wall"]
    gains = {m: 100 * (1 - w["candidate"]["end_to_end"][m] / w["current"]["end_to_end"][m])
             for m in ("mean_us", "median_us")}
    (d / "README.md").write_text(f"""# {p} 成对矩阵转置

完整 KEM 平均耗时降低 {gains['mean_us']:.2f}%，中位数降低 {gains['median_us']:.2f}%。
用 NEON 交错指令准备 SME 成对矩阵输入，保留原始行数据供回退路径使用。
首轮测量及独立重新编译后的复测均通过完整 KEM 平均值、中位数和 CPU 门槛。
本表采用独立复测的最终数据，各侧 90 个样本、单线程、三批轮换。
2,640 组独立转置模型、整数边界、偏移、页面边界及 ASan/UBSan 检查通过。
完整 API、随机数状态、完整提交 KAT、二次构建、依赖闭包与实际主树构建通过。
保留首轮原始样本、前序最终表及前序已接受证据的哈希。测试主机为 macOS AArch64。
""")
    save(d / "manifest.json", {str(f.relative_to(d)): sha(f) for f in d.rglob("*")
                              if f.is_file() and f.name != "manifest.json"})
    verifier.validate(d)
    return a["statistics"]

def publish():
    assert json.loads((g.G / "main-completed.json").read_text())["status"] == "PASS"
    previous = list(csv.DictReader((t.L / "previous-comparison.csv").open()))
    with (H.parent / "main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
        rows = list(csv.DictReader(table.open()))
        assert [r for r in rows if r["candidate_id"] == "kem-35"] == [r for r in previous if r["candidate_id"] == "kem-35"]
        stats = {p: package(p, previous) for p in t.PARAMETERS}
        for row in rows:
            if row["candidate_id"] == "kem-35" and row["parameter"] in stats:
                row.update({k: str(v) if k == "samples" else f"{v:.6f}"
                            for k,v in stats[row["parameter"]]["wall"]["candidate"][row["operation"]].items()})
        out = io.StringIO()
        writer = csv.DictWriter(out, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
        table.write_text(out.getvalue())
        save(g.G / "released.json", dict(status="PASS", parameters=t.PARAMETERS, comparison_sha256=sha(table)))

if __name__ == "__main__":
    if sys.argv[1] == "gates":
        assert all(v == "PROMOTE" for v in json.loads((t.L / "completed.json").read_text())["decisions"].values())
        g.parent()
        g.finish()
    else:
        {"install": install, "publish": publish}[sys.argv[1]]()
