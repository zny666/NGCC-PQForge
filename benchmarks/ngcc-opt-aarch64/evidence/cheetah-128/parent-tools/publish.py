"""Publish three accepted parameter updates with exact table preservation."""
import csv
import hashlib
import io
import json
from pathlib import Path
from review_samples import sha
from check_parent import CASES

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
BASE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
TABLE = REPO / "benchmarks/ngcc-opt-aarch64/comparison.csv"
START = "cd8a5f31ee2a2604be2c766177144f807149a481312c132aa76543ac23777845"
FOLDERS = {"cheetah128": "cheetah-128", "weaver128": "weaver-128", "bwkem128": "bw-kem-c128"}
DESCRIPTIONS = {
    "cheetah128": ("Cheetah128 十位窗口采样优化",
                   "每个 ETA=5 系数按原低位顺序读取十位窗口，以两个字节的位运算完成计数；保留顺序重叠行为。",
                   "完整生成 KAT 100 条一致；父级六组输入、90 次精确 API 对照及 12 次交叉解封装通过。"
                   "采样算术及重叠边界检查见验证源码与命令记录。"),
    "weaver128": ("WeaverKEM-128 NEON NTT 优化",
                  "前向 NTT 的 64、32、16、8 阶段采用八路有符号 Montgomery 蝶形；小阶段使用标量，逆变换、常量表与 basemul 包含原始参考源码。",
                  "完整生成 KAT 100 条一致；父级六组输入、90 次精确 API 对照及 12 次交叉解封装通过。"
                  "独立算术预言机覆盖 8720 组输入，算术验证程序通过 ASan+UBSan。"),
    "bwkem128": ("BW_KEM_C128 NEON NTT 优化",
                 "前向及逆向 NTT 的长度至少为八的阶段采用八路 Montgomery 蝶形，逆变换 Barrett 归约和末尾缩放向量化；保留常量表及 basemul 顺序别名行为。",
                 "完整生成 KAT 100 条一致；父级六组输入、90 次精确 API 对照及 12 次交叉解封装通过。"
                 "附加验证覆盖 12 组完整 API、24 次交叉解封装、120 次畸形密文及 144 次无效参数调用。"
                 "独立算术预言机覆盖 16000 组 NTT/逆变换、全部 65536 个 Barrett 输入、30000 组 basemul 及 32 组独立朴素卷积。")
}


def load(path):
    return json.loads(path.read_text())


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def identity(row):
    return tuple(row[k] for k in ("candidate_id", "parameter", "backend", "api", "operation"))


def main():
    baseline = load(HERE / "baseline.json")
    assert sha(TABLE) == START
    for rel, digest in baseline["reference_hashes"].items():
        assert sha(REPO / rel) == digest
    before = TABLE.read_bytes()
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, rows = reader.fieldnames, list(reader)
    original = {identity(row): dict(row) for row in rows}
    assert len(rows) == len(original) == 2050
    publications, links = [], []
    for name, (candidate, parameter) in CASES.items():
        lane, parent_dir = BASE / (name + "-breadth-r03"), HERE / (name + "-parent-build")
        parent, verified = load(HERE / (name + "-parent-review.json")), load(parent_dir / "verified.json")
        assert verified["status"] == parent["parent_source_gate"] == parent["parent_correctness_gate"] == parent["parent_timing_gate"] == "PASS"
        assert sha(lane / "result.json") == parent["result_sha256"]
        for rel, digest in parent["patch_outputs_sha256"].items():
            assert sha(REPO / rel) == digest
        keys = {(candidate, parameter, "AArch64_Assembly", "reference", op)
                for op in ("keygen", "encaps", "decaps", "end_to_end")}
        assert keys <= original.keys()
        changed = []
        for row in rows:
            if identity(row) in keys:
                stat = parent["statistics"]["wall"]["candidate"][row["operation"]]
                row["samples"] = str(stat["samples"])
                for field in ("mean_us", "median_us", "p95_us", "stdev_us", "min_us", "max_us"):
                    row[field] = f"{stat[field]:.6f}"
                changed.append(dict(row))
        assert len(changed) == 4
        artifacts, origins = {}, {}

        def copy(source, destination):
            content = source.read_bytes()
            assert destination not in artifacts, destination
            artifacts[destination] = content
            origins[destination] = {"cache_path": str(source), "sha256": hashlib.sha256(content).hexdigest()}

        for p in sorted(lane.iterdir()):
            if p.is_file() and p.suffix in (".json", ".py", ".c", ".h", ".patch", ".log", ".stdout", ".stderr", ".mk"):
                destination = ("raw/" + p.name if p.name.startswith("formal-") and
                               not p.name.endswith((".command.json", ".exit.json")) else "lane/" + p.name)
                if p.suffix == ".log":
                    destination += ".txt"
                copy(p, destination)
        for side in ("installed", "candidate"):
            build = lane / side / "build"
            copy(build / f"{candidate}.build.json", side + "-build.json")
            copy(build / f"{candidate}.build.log", side + "-build-output.txt")
        for p in sorted((lane / "timing-source").rglob("*")):
            if p.is_file() and p.suffix in (".c", ".h", ".S", ".inc"):
                copy(p, "timing-source/" + str(p.relative_to(lane / "timing-source")))
        copy(lane / f"kat-installed/KAT_KEM_{parameter}.txt", "generated-kat.txt")
        for file in ("review_samples.py", "review_cheetah.py", "review_weaver.py", "review_bwkem.py",
                     "parent_kem_api.py", "check_parent.py", "build_parent.py", "publish.py"):
            copy(HERE / file, "parent-tools/" + file)
        copy(HERE.parent / "breadth-next/review_three.py", "parent-tools/review_three.py")
        copy(HERE / (name + "-parent-review.json"), "parent-review.json")
        copy(HERE / (name + "-independent-api.json"), "parent-independent-api.json")
        for p in sorted(parent_dir.iterdir()):
            if p.is_file() and p.suffix in (".json", ".txt"):
                copy(p, "parent/" + p.name)
        copy(parent_dir / f"build/{candidate}.build.json", "parent-build.json")
        copy(parent_dir / f"build/{candidate}.build.log", "parent-build-output.txt")
        report = load(parent_dir / f"build/{candidate}.build.json")
        for rel in report["inputs_sha256"]:
            copy(Path(report["source_snapshot"]) / rel, "accepted-source/" + rel)
        for rel in verified["reference_and_adapted_api_sha256"]:
            if rel.startswith("adapted-api/"):
                source = parent_dir / "work/api" / rel.removeprefix("adapted-api/")
            else:
                source = REPO / rel
            copy(source, "reference-source/" + rel)
        title, description, correctness = DESCRIPTIONS[name]
        wall = parent["statistics"]["wall"]["e2e_reduction_percent"]
        cpu = parent["statistics"]["cpu"]["e2e_reduction_percent"]
        artifacts["README.md"] = (
            f"# {title}\n\n{description}\n\n"
            "与已安装优化实现配对测量，每侧 30 个样本 × 3 个批次，消息长度 56 字节。"
            "端到端耗时取每个实际样本的密钥生成、封装、解封装之和，全部 90 对公共输出校验值一致，保留全部样本。\n\n"
            f"墙钟均值降低 {wall['mean']:.2f}%、中位数降低 {wall['median']:.2f}%；"
            f"CPU 均值降低 {cpu['mean']:.2f}%、中位数降低 {cpu['median']:.2f}%。"
            "P95 使用线性插值，标准差使用样本标准差。\n\n"
            f"{correctness}\n\n"
            "KAT 表示安装实现与候选实现生成的完整文件精确一致；官方提交向量未提供，原工具报告 NOKAT。"
            "父级普通构建通过，实际返回码、长度、pk/sk/ct/ss、输入字节、边界保护及操作后 DRNG 输出一致。"
            "ASan/UBSan 仅适用于附带算术验证程序；完整 KEM 动态库使用普通构建标志。\n\n"
            "[父级复核](parent-review.json) · [普通构建绑定](parent/verified.json) · "
            "[发布记录](publication.json) · [原始样本](raw/) · [验证源码及命令](lane/)。"
            "完整二进制与依赖快照保存在发布记录所列缓存，仓库保留对应身份及选中源码。\n"
        ).encode()
        publication = {"candidate_id": candidate, "parameter": parameter, "samples": 90,
                       "changed_rows": 4, "preserved_rows": 2046, "rows": changed,
                       "reference_sha256": baseline["reference_hashes"], "parent_module": verified["module"],
                       "wall_e2e_reduction_percent": wall, "cpu_e2e_reduction_percent": cpu,
                       "kat_records_per_side": 100, "kat_sha256": parent["kat_sha256"],
                       "kat_scope": parent["kat_scope"], "source_table_sha256": START,
                       "full_cache_proof": {"path": str(lane), "result_sha256": sha(lane / "result.json")}}
        publications.append((name, artifacts, origins, publication))
        links.append(f"[{title}与实测证据](evidence/{FOLDERS[name]}/README.md)。")
    targets = {(candidate, parameter) for candidate, parameter in CASES.values()}
    assert sum(row != original[identity(row)] for row in rows) == 12
    assert all(row == original[identity(row)] for row in rows
               if (row["candidate_id"], row["parameter"]) not in targets)
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    after = stream.getvalue().encode()
    final_hash = hashlib.sha256(after).hexdigest()
    for name, artifacts, origins, publication in publications:
        publication["published_table_sha256"] = final_hash
        artifacts["publication.json"] = encode(publication)
        artifacts["artifact-origins.json"] = encode(origins)
        artifacts["manifest.json"] = encode({rel: hashlib.sha256(data).hexdigest() for rel, data in artifacts.items()})
        dest = TABLE.parent / "evidence" / FOLDERS[name]
        assert not dest.exists(), dest
        for rel, content in artifacts.items():
            p = dest / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(content)
        print(json.dumps({"parameter": publication["parameter"], "changed_rows": 4, "evidence_files": len(artifacts)}))
    assert TABLE.read_bytes() == before
    TABLE.write_bytes(after)
    readme = TABLE.parent / "README.md"
    readme.write_text(readme.read_text().rstrip() + "\n\n" + "\n\n".join(links) + "\n")
    (HERE / "publication-review.json").write_bytes(encode({
        "source_table_sha256": START, "published_table_sha256": final_hash,
        "changed_rows": 12, "preserved_rows": 2038, "reference_bytes_equal": True}))


if __name__ == "__main__":
    main()
