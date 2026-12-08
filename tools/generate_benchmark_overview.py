#!/usr/bin/env python3
"""Join published platform baselines and adopted optimization means."""
import argparse
import csv
from decimal import Decimal
import json
from pathlib import Path
import tempfile
from generate_performance_comparison import display_label
from estimated_cycles import estimated_cycles
from documentation_languages import write_document_pair

ROOT = Path(__file__).resolve().parents[1]
IDENTITY = ("category", "candidate_id", "algorithm", "parameter", "backend", "api", "operation")
PLATFORMS = ("aarch64", "rva23", "x86_64")
FIELDS = [*IDENTITY, *(f"{p}_{metric}" for p in PLATFORMS
                     for metric in ("baseline_us", "best_us", "speedup",
                                    "baseline_cycles_estimated", "best_cycles_estimated"))]
ORDER = {"kem": 0, "sign": 1, "kex": 2, "hash": 3}
OPERATIONS = {"keygen": 0, "encaps": 1, "decaps": 2, "sign": 1, "verify": 2,
              "init_a": 0, "init_b": 1, "pass_1": 2, "pass_2": 3, "pass_3": 4,
              "pass_4": 5, "derive_a": 6, "derive_b": 7, "complete_protocol": 8,
              "hash": 0, "end_to_end": 9, "not_measured": 10}
REQUIRED = {"kem": ("keygen", "encaps", "decaps"),
            "sign": ("keygen", "sign", "verify"),
            "kex": ("complete_protocol",), "hash": ("hash",)}
BACKENDS = {"aarch64": "AArch64_Assembly", "rva23": "RVA23_Assembly",
            "x86_64": "X86_64_Assembly"}


def key(row):
    return tuple(row[field] for field in ("candidate_id", "parameter", "api", "operation"))


def mean(row):
    if row.get("status", "pass") != "pass" or not row.get("mean_us"):
        return None
    if not row.get("samples") or int(row["samples"]) <= 0:
        return None
    value = Decimal(row["mean_us"])
    if not value.is_finite() or value < 0:
        raise ValueError(f"Invalid mean_us: {key(row)}")
    return value


def load(path, backend, aliases=None):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = set((*IDENTITY, "mean_us", "samples")) - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{path}: missing fields {sorted(missing)}")
        rows = list(reader)
    result = {}
    for row in rows:
        row = dict(row)
        row["parameter"] = (aliases or {}).get(
            (row["candidate_id"], row["parameter"], row["api"]), row["parameter"])
        if row["backend"] != backend:
            raise ValueError(f"{path}: unexpected backend {row['backend']}")
        identity = key(row)
        if identity in result:
            raise ValueError(f"{path}: duplicate identity {identity}")
        result[identity] = dict(row, value=mean(row))
    grouped = {}
    for identity, row in list(result.items()):
        grouped.setdefault(identity[:3], {})[row["operation"]] = row
    for identity, ops in grouped.items():
        if "end_to_end" in ops:
            continue
        sample = next(iter(ops.values()))
        required = REQUIRED[sample["category"]]
        if not all(op in ops for op in required):
            continue
        values = [ops[op]["value"] for op in required]
        value = sum(values, Decimal(0)) if all(v is not None for v in values) else None
        result[(*identity, "end_to_end")] = dict(sample, operation="end_to_end", value=value)
    return result


def parameter_aliases(path, baseline):
    """Resolve display-only renames using recorded reference instances and means."""
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    aliases, targets = {}, {}
    for row in data.get("summary") or []:
        identity, instance = row.get("id"), row.get("instance")
        if not identity or not instance or row.get("mean_us") is None:
            continue
        label = display_label(instance)
        if instance == label:
            continue
        api = row.get("api", "reference")
        control = baseline.get((identity, label, api, row.get("operation")))
        if not control or control["value"] is None:
            continue
        if control["value"].quantize(Decimal("0.000001")) != Decimal(
                str(row["mean_us"])).quantize(Decimal("0.000001")):
            raise ValueError(f"Reference alias mean mismatch: {identity}, {instance}")
        source, target = (identity, instance, api), (identity, label, api)
        if target in targets and targets[target] != source:
            raise ValueError(f"Ambiguous reference alias: {target}")
        aliases[source] = label
        targets[target] = source
    return aliases


def number(value):
    return "" if value is None else f"{value:.6f}"


def generate(root=ROOT):
    directory = root / "benchmarks"
    frequency_config = json.loads((directory / "overview-frequencies.json").read_text())
    frequencies = {}
    for platform in PLATFORMS:
        value = frequency_config[platform]["frequency_ghz"]
        frequency = Decimal(value) if value is not None else None
        if frequency is not None and (not frequency.is_finite() or frequency <= 0):
            raise ValueError(f"Invalid estimation frequency: {platform}")
        frequencies[platform] = frequency
    inputs = {}
    metadata = {}
    for platform in PLATFORMS:
        baseline = load(directory / "ngcc" / platform / "comparison.csv",
                        "Reference_Implementation")
        aliases = parameter_aliases(directory / "data" / platform / "performance.json", baseline)
        adopted = load(directory / f"ngcc-opt-{platform}" / "comparison.csv",
                       BACKENDS[platform], aliases)
        inputs[platform] = (baseline, adopted)
        for table in (baseline, adopted):
            for identity, row in table.items():
                existing = metadata.get(identity)
                if existing and existing["category"] != row["category"]:
                    raise ValueError(f"Inconsistent category: {identity}")
                metadata.setdefault(identity, row)
    # Reference labels are authoritative; display-name abbreviations are not join keys.
    for baseline, _ in inputs.values():
        for identity, row in baseline.items():
            metadata[identity] = row
    rows = []
    for identity, source in metadata.items():
        row = {field: source[field] for field in IDENTITY}
        row["backend"] = "Reference_Implementation"
        for platform, (baseline, adopted) in inputs.items():
            old = baseline.get(identity, {}).get("value")
            best = adopted.get(identity, {}).get("value")
            ratio = old / best if old is not None and best is not None and best > 0 else None
            row.update({f"{platform}_baseline_us": number(old),
                        f"{platform}_best_us": number(best),
                        f"{platform}_speedup": "" if ratio is None else f"{number(ratio)}x"})
            for kind in ("baseline", "best"):
                us = row[f"{platform}_{kind}_us"]
                frequency = frequencies[platform]
                row[f"{platform}_{kind}_cycles_estimated"] = estimated_cycles(us, frequency)
        rows.append(row)
    rows.sort(key=lambda row: (ORDER[row["category"]], row["candidate_id"], row["parameter"],
                              row["api"], OPERATIONS.get(row["operation"], 99), row["operation"]))
    csv_path = directory / "overview.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    counts = {platform: {
        "baseline": sum(bool(row[f"{platform}_baseline_us"]) for row in rows),
        "optimized": sum(bool(row[f"{platform}_best_us"]) for row in rows),
        "paired": sum(bool(row[f"{platform}_speedup"]) for row in rows)}
        for platform in PLATFORMS}
    lines = [
        "# 三平台性能 Overview CSV 说明", "",
        "[完整 CSV](overview.csv) · [各平台数据入口](README.md)", "",
        "`overview.csv` 将各平台的参考性能与当前采用优化性能按同一操作对齐，"
        "用于查看平台内的优化倍数和跨平台测量结果。"
        f"当前覆盖 {len({r['candidate_id'] for r in rows})} 个候选、"
        f"{len({(r['candidate_id'], r['parameter']) for r in rows})} 个参数、"
        f"{len(rows)} 行操作，共 22 列。", "",
        "前 7 列为 `category`、`candidate_id`、`algorithm`、`parameter`、`backend`、"
        "`api`、`operation`，沿用参考表标识。数据按候选编号、参数、接口和操作对齐，"
        "`backend` 为 `Reference_Implementation`。", "",
        "随后分别是 `aarch64`、`rva23`、`x86_64` 的 5 列：`baseline_us` 为参考均值，"
        "`best_us` 为当前采用优化实现的均值，`speedup` 为两者之比；"
        "`baseline_cycles_estimated` 和 `best_cycles_estimated` 为对应估算周期数。"
        "耗时单位 µs，倍数以 x 为后缀，小于 1 表示采用实现比参考基线慢。"
        "`best_us` 使用均值，单次最小耗时见各平台 CSV 的 `min_us`。", "",
        "缺少实测、被排除或受限的数值留空；参考或优化均值缺失、优化均值为零时，"
        "倍数留空。x86_64 当前尚未发布实测数据。", "",
        "`end_to_end` 对 KEM 汇总 keygen、encaps、decaps，对签名汇总 keygen、sign、verify；"
        "密钥交换取 complete_protocol，哈希取 hash。优化 CSV 已有 end_to_end 时直接使用，"
        "缺失时按上述规则汇总；必要操作缺失时留空。", "",
        "估算周期数 = 均值 µs × 频率 GHz × 1000，四舍五入到整数。"
        "ARM 使用 M4 Pro 性能核的假定 4.5 GHz，RVA23 使用 K3 记录的 2.2 GHz；"
        "频率与依据见[配置](overview-frequencies.json)。这些值是频率估算，"
        "原测量未记录硬件周期数，ARM 也未绑核或记录有效频率。", "",
        "数据来自各平台的参考 CSV 和采用优化 CSV，入口见[性能目录](README.md)。"
        "各平台使用自己的参考基线，采样条件可能不同；"
        "具体改动的配对收益与验证范围见对应算法的 evidence 说明。", "",
        "生成命令：`python3 tools/generate_benchmark_overview.py`。"
        "`python3 tools/generate_optimized_comparison.py` 也会同步更新 CSV 和本说明。", "",
    ]
    english = [
        "# Three-platform performance Overview CSV guide", "",
        "[Complete CSV](overview.csv) · [Platform data index](README.md)", "",
        "`overview.csv` aligns each platform's reference and currently adopted optimized "
        "performance by operation, showing optimization ratios within each platform and "
        f"measurements across platforms. It covers {len({r['candidate_id'] for r in rows})} "
        f"candidates, {len({(r['candidate_id'], r['parameter']) for r in rows})} parameters, "
        f"and {len(rows)} operation rows, with 22 columns.", "",
        "The first 7 columns are `category`, `candidate_id`, `algorithm`, `parameter`, "
        "`backend`, `api`, and `operation`, using reference-table identities. Data are "
        "aligned by candidate ID, parameter, API, and operation; `backend` is "
        "`Reference_Implementation`.", "",
        "The next 5 columns for each of `aarch64`, `rva23`, and `x86_64` are: "
        "`baseline_us`, the reference mean; `best_us`, the mean of the currently adopted "
        "optimized implementation; `speedup`, their ratio; and "
        "`baseline_cycles_estimated` and `best_cycles_estimated`, the corresponding "
        "estimated cycle counts. Times are in µs. Ratios have an x suffix; values below 1 "
        "mean the adopted implementation is slower than the reference baseline. "
        "`best_us` is a mean; the lowest individual time is `min_us` in each platform CSV.", "",
        "Values without measurements, excluded values, and restricted values are blank. "
        "Ratios are blank when either mean is missing or the optimized mean is zero. "
        "Measured x86_64 data have not yet been published.", "",
        "`end_to_end` sums keygen, encaps, and decaps for KEMs, and keygen, sign, and verify "
        "for signatures; it uses complete_protocol for key exchange and hash for hashes. "
        "Existing end_to_end rows in optimized CSVs are used directly; otherwise the "
        "above rule applies. Missing required operations leave the result blank.", "",
        "Estimated cycles = mean µs × frequency GHz × 1000, rounded to an integer. "
        "ARM uses an assumed 4.5 GHz for M4 Pro performance cores, and RVA23 uses K3's "
        "recorded 2.2 GHz. See the [configuration](overview-frequencies.json) for frequencies "
        "and their basis. These are frequency estimates: the original measurements did "
        "not record hardware cycle counts, and ARM measurements did not pin cores or "
        "record effective frequency.", "",
        "Inputs are each platform's reference and adopted optimized CSVs; see the "
        "[performance index](README.md). Each platform uses its own reference baseline, "
        "and sampling conditions may differ. The corresponding algorithm evidence "
        "documents describe paired gains and validation scope for specific changes.", "",
        "Generate with `python3 tools/generate_benchmark_overview.py`. "
        "`python3 tools/generate_optimized_comparison.py` also updates this CSV and guide.", "",
    ]
    write_document_pair(directory / "overview.md", "\n".join(lines), "\n".join(english))
    print(f"Overview: {len(rows)} rows, {len(FIELDS)} columns; platform coverage {counts}")
    return rows


def check(root=ROOT):
    """Regenerate in isolation and reject stale outputs without modifying them."""
    root = Path(root).resolve()
    outputs = ("overview.csv", "overview.md", "overview-en.md")
    with tempfile.TemporaryDirectory(prefix="pqforge-overview-check-") as folder:
        target = Path(folder)
        sources = [root / "benchmarks/overview-frequencies.json"]
        sources.extend((root / "benchmarks/ngcc").glob("*/comparison.csv"))
        sources.extend((root / "benchmarks").glob("ngcc-opt-*/comparison.csv"))
        sources.extend((root / "benchmarks/data").glob("*/performance.json"))
        for source in sources:
            destination = target / source.relative_to(root)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.symlink_to(source)
        generate(target)
        stale = [name for name in outputs
                 if not (root / "benchmarks" / name).is_file()
                 or (root / "benchmarks" / name).read_bytes()
                 != (target / "benchmarks" / name).read_bytes()]
    if stale:
        raise ValueError("Stale overview outputs: " + ", ".join(stale)
                         + "; run python3 tools/generate_benchmark_overview.py")
    print("Overview outputs verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="Check outputs without writing")
    args = parser.parse_args()
    try:
        (check if args.check else generate)(args.root)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
