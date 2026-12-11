#!/usr/bin/env python3
"""Publish memory observations separately from time benchmarks (stdlib only)."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from statistics import median

METRICS = ("heap_workspace_peak_bytes", "heap_live_peak_bytes",
           "stack_touched_peak_bytes", "rss_peak_bytes")
OP_MAP = {"heap_workspace_peak_bytes": ("heap", "heap_peak_bytes"),
          "heap_live_peak_bytes": ("heap", "heap_process_live_peak_bytes"),
          "stack_touched_peak_bytes": ("stack", "stack_peak_touched_bytes")}
TYPES = {1: "kem", 2: "sign", 3: "kex", 4: "hash"}
LENGTHS = ("pk_bytes", "sk_bytes", "ct_bytes", "signature_bytes", "ss_bytes",
           "digest_bytes", "pk_b_bytes", "sk_b_bytes")
APPLICABLE = {"kem": LENGTHS[:3] + ("ss_bytes",),
              "sign": ("pk_bytes", "sk_bytes", "signature_bytes"),
              "kex": ("pk_bytes", "sk_bytes", "pk_b_bytes", "sk_b_bytes", "ss_bytes"),
              "hash": ("digest_bytes",)}
IDENTITY = ("candidate_id", "algorithm", "parameter", "module", "type")
TARGET_ORDER = ("aarch64", "rva23")
PLATFORM = {
    "aarch64": ("AArch64", "macOS ARM64，Apple 区分配器",
                "macOS ARM64 with the Apple zone allocator",
                "每配置三个案例，最多四个测试子进程",
                "Each configuration uses three cases and at most four test child processes"),
    "rva23": ("RVA23", "Linux riscv64，glibc 分配器",
              "Linux riscv64 with the glibc allocator",
              "子进程按核绑定并行采集；每配置三个案例，个别极慢的仅参考配置记一个案例",
              "Child processes are pinned one per core; each configuration uses three cases, "
              "except a few very slow reference-only configurations which record one"),
}


def load(path):
    return json.loads(Path(path).read_text())


def memory_directories(root, target):
    return {"reference": root / "benchmarks/ngcc/memory" / target,
            "optimized": root / ("benchmarks/ngcc-opt-" + target) / "memory"}


def load_publication(root, target):
    directories = memory_directories(root, target)
    sources = {b: load(path / "samples.json") for b, path in directories.items()}
    return sources, load(directories["optimized"] / "environment.json")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":"),
                               sort_keys=True) + "\n")


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise ValueError(f"No rows for {path}")
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return fields


def validate(record):
    seen = set()
    checks = {}
    requested = record["requested_samples"]
    for s in record["samples"]:
        key = (s["mode"], s["sample"])
        if key in seen or key[0] not in ("native", "heap", "stack"):
            raise ValueError(f"Duplicate/invalid profile: {record['module']} {key}")
        if not 0 <= key[1] < requested:
            raise ValueError(f"Invalid case: {key}")
        seen.add(key)
        if (s.get("validation") != "pass" or s.get("result") != 0
                or s["id"] != record["candidate_id"]
                or s["parameter"] != record["parameter"]
                or s["backend"] != record["backend"]):
            raise ValueError(f"Invalid identity/result: {record['module']}")
        checks.setdefault(s["sample"], set()).add(s["public_checksum"])
        for op in s["operations"]:
            if op["result"] or op.get("tracker_overflow"):
                raise ValueError("Invalid operation/tracker")
        values = [v for k, v in s.items() if k.endswith("_bytes") and isinstance(v, int)]
        values += [v for op in s["operations"] for k, v in op.items() if k.endswith("_bytes")]
        if any(v < 0 for v in values):
            raise ValueError("Negative byte count")
    if any(len(v) != 1 for v in checks.values()):
        raise ValueError("Cross-mode checksum mismatch")
    if record["status"] == "pass" and len(seen) != 3 * requested:
        raise ValueError("Incomplete pass record")


def compact_sample(s):
    keep = ("mode", "sample", "validation", "result", "id", "parameter",
            "backend", "public_checksum")
    out = {k: s[k] for k in keep}
    if s["mode"] == "native":
        out.update({k: s[k] for k in LENGTHS + (
            "rss_peak_bytes", "io_capacity_bytes", "kex_messages_bytes")})
    out["operations"] = []
    for op in s["operations"]:
        row = {"operation": op["operation"], "result": op["result"],
               "tracker_overflow": op["tracker_overflow"]}
        for new, (mode, old) in OP_MAP.items():
            if s["mode"] == mode:
                row[new] = op[old]
        out["operations"].append(row)
    return out


def import_archive(archive, inventory):
    raw = {(r["backend_kind"], r["module"]): r
           for r in load(archive / "raw-measurements.json")}
    exclusions = {r["module"]: r for r in load(archive / "excluded-and-restricted.json")}
    names = {c["id"]: c["name"] for c in load(inventory)["candidates"]}
    env = load(archive / "environment.json")
    env["source_repository"] = "https://github.com/zny666/NGCC-PQForge"
    flags = env.get("reference_build_flags", "")
    prefix = re.search(r"(/[^\s]+?)/tools/compat/", flags)
    env["reference_build_flags"] = flags.replace(prefix.group(1), "<repo>") if prefix else flags
    for pass_info in env.get("collection_passes", {}).values():
        pass_info.pop("cache", None)
    env["input_sha256"] = {n: digest(archive / n) for n in (
        "raw-measurements.json", "declared-sizes.csv", "environment.json",
        "excluded-and-restricted.json")}
    if (archive / "timeout-plan.json").is_file():
        env["timeout_plan"] = load(archive / "timeout-plan.json")
        env["input_sha256"]["timeout-plan.json"] = digest(archive / "timeout-plan.json")
    env["inventory_sha256"] = digest(inventory)
    env.setdefault("timeout_seconds", 35)
    sources = {b: {"schema": 1, "implementation": b, "commit": env["commit"],
                   "configurations": []} for b in ("reference", "optimized")}
    with (archive / "declared-sizes.csv").open() as f:
        for d in csv.DictReader(f):
            b, module = d["implementation"], d["module"]
            rec = {"candidate_id": d["candidate_id"], "algorithm": names[d["candidate_id"]],
                   "parameter": d["parameter"], "module": module,
                   "implementation": b, "backend": d["backend"], "type": TYPES[int(d["type"])],
                   "requested_samples": env["samples"], "samples": [],
                   "declared": {k: int(v) for k, v in d.items()
                                if k.endswith("_bytes") or k == "kex_passes"}}
            r = raw.get((b, module))
            if r:
                rec.update(status=r["status"], module_sha256=r["module_sha256"],
                           samples=r["samples"], requested_samples=r.get(
                               "requested_samples", env["samples"]))
                validate(rec)
                rec["samples"] = [compact_sample(s) for s in rec["samples"]]
                if "failure" in r:
                    rec["failure"] = {k: v for k, v in r["failure"].items()
                                      if k in ("mode", "sample", "limit_seconds", "exit")}
            elif module in exclusions:
                e = exclusions[module]
                rec["status"] = e["status"] if b == "reference" else "scope_excluded"
                rec["reason"] = e.get("reason", "Reference configuration restricted by original scope")
            else:
                rec["status"] = "not_measured"
                rec["reason"] = "No runtime observation in archive"
            sources[b]["configurations"].append(rec)
    for src in sources.values():
        src["configurations"].sort(key=lambda r: (r["candidate_id"], r["parameter"]))
    return sources, env


def profile_values(rec, metric, operation=None):
    values = []
    mode = "native" if metric == "rss_peak_bytes" else OP_MAP[metric][0]
    for s in rec["samples"]:
        if s["mode"] != mode:
            continue
        if metric == "rss_peak_bytes":
            values.append(s[metric])
        else:
            ops = [o[metric] for o in s["operations"]
                   if metric in o and (operation is None or o["operation"] == operation)]
            if ops:
                values.append(max(ops))
    return values


def module_row(rec):
    row = {k: rec[k] for k in IDENTITY}
    row.update(implementation=rec["implementation"], backend=rec["backend"],
               status=rec["status"], requested_samples=rec["requested_samples"])
    for mode in ("native", "heap", "stack"):
        row[mode + "_samples"] = sum(s["mode"] == mode for s in rec["samples"])
    for m in METRICS:
        v = profile_values(rec, m)
        row[m] = max(v) if v else None
        row[m.replace("_peak_bytes", "_min_bytes")] = min(v) if v else None
        row[m.replace("_peak_bytes", "_median_bytes")] = median(v) if v else None
    row["reason"] = rec.get("reason", "")
    row["failure"] = json.dumps(rec.get("failure", {}), sort_keys=True)
    row["module_sha256"] = rec.get("module_sha256", "")
    return row


def size_row(rec):
    row = {k: rec[k] for k in IDENTITY}
    native = [s for s in rec["samples"] if s["mode"] == "native"]
    row.update(implementation=rec["implementation"], backend=rec["backend"],
               status=rec["status"], native_samples=len(native))
    for k, v in sorted(rec["declared"].items()):
        relevant = (k == "kex_passes" and rec["type"] == "kex") or (
            k.replace("_capacity_bytes", "_bytes") in APPLICABLE[rec["type"]])
        row[k] = v if relevant else None
    for k in LENGTHS:
        vals = [s[k] for s in native] if k in APPLICABLE[rec["type"]] else []
        row[k + "_min"] = min(vals) if vals else None
        row[k + "_max"] = max(vals) if vals else None
    row["variable_signature"] = (len({s["signature_bytes"] for s in native}) > 1
                                 if rec["type"] == "sign" and native else None)
    row["kex_messages_by_sample_bytes"] = (json.dumps(
        [s["kex_messages_bytes"] for s in native], separators=(",", ":"))
        if rec["type"] == "kex" and native else "")
    return row


def publish_navigation(sources, root, target, comparisons):
    directories = memory_directories(root, target)
    cases_zh = ("每配置使用三个案例，native、heap、stack 分别采集；" if target == "aarch64" else
                "每配置默认三个案例，个别极慢的仅参考配置记一个案例（见 environment.json），"
                "native、heap、stack 分别采集；")
    cases_en = ("Each configuration uses three cases measured separately in native, heap and stack modes."
                if target == "aarch64" else
                "Each configuration uses three cases by default; a few very slow reference-only "
                "configurations record one (see environment.json). Modes are measured separately.")
    pairs = sum(r["complete_pair"] for r in comparisons)
    total = sum(len(src["configurations"]) for src in sources.values())
    passes = sum(r["status"] == "pass" for src in sources.values() for r in src["configurations"])
    timeouts = sum(r["status"] == "timeout" for src in sources.values() for r in src["configurations"])
    for kind, directory in directories.items():
        count = len(sources[kind]["configurations"])
        passed = sum(r["status"] == "pass" for r in sources[kind]["configurations"])
        ref = kind == "reference"
        docs = "../../../../docs" if ref else "../../../docs"
        other = "../../../ngcc-opt-" + target + "/memory" if ref else "../../ngcc/memory/" + target
        table = other + "/comparison.csv" if ref else "comparison.csv"
        zh = f"""# {target} {'参考' if ref else '参考与优化'}内存基准

[English](README-en.md) · [测量与复现]({docs}/zh/memory-collection.md) · [合并大表]({table})

本目录记录 {count} 个{'参考' if ref else '优化'}模块，其中 {passed} 个完成全部案例与三种模式。
合并表覆盖 {len(comparisons)} 个参考配置，包含两侧内存、差值、案例数、状态、声明尺寸与实际长度范围。
当前 {passes}/{total} 个实现配置完整通过，完整配对 {pairs} 组，超时 {timeouts} 个。
采集平台为 {PLATFORM[target][1]}；不同目标的操作系统分配器不同，绝对字节数不可跨目标直接比较。

| 文件 | 内容 |
|---|---|
| [modules.csv](modules.csv) | 本侧模块的内存峰值、案例数和状态 |
| [operations.csv](operations.csv) | 本侧 API 操作的堆工作空间、存活堆与栈水位 |
| [samples.json](samples.json) | 本侧可重建的模式、案例、操作与尺寸记录 |
| [sizes.csv](sizes.csv) | {'本侧声明尺寸与实际长度范围' if ref else '全部已构建模块的声明尺寸与实际长度范围'} |
"""
        en = f"""# {target} {'reference' if ref else 'reference and optimized'} memory benchmarks

[中文](README.md) · [Methods and reproduction]({docs}/en/memory-collection.md) · [Combined table]({table})

This directory contains {count} {'reference' if ref else 'optimized'} modules; {passed} completed every case and mode.
The combined table covers {len(comparisons)} reference configurations with both sides' memory, differences,
case counts, statuses, declared sizes and observed length ranges.
Current coverage: {passes}/{total} complete implementation configurations, {pairs} complete pairs, {timeouts} timeouts.
Collected on {PLATFORM[target][2]}; allocators differ between targets, so absolute byte counts are not comparable across them.

| File | Contents |
|---|---|
| [modules.csv](modules.csv) | Module memory peaks, case counts and statuses for this side |
| [operations.csv](operations.csv) | API workspace heap, live heap and stack watermark for this side |
| [samples.json](samples.json) | Rebuildable modes, cases, operations and sizes for this side |
| [sizes.csv](sizes.csv) | {'Declared and observed sizes for this side' if ref else 'Declared and observed sizes for all built modules'} |
"""
        if not ref:
            for filename, label, meaning, english in (
                    ("comparison.csv", "合并主表", "两侧内存和尺寸，含完整配对差值", "Combined memory and sizes, with complete-pair differences"),
                    ("statuses.csv", "状态表", "全部参考配置的两侧状态与失败位置", "Both sides' statuses and failure details"),
                    ("summary.csv", "统计汇总", "全体与四类算法的覆盖和内存变化", "Coverage and memory changes by algorithm type"),
                    ("candidates.csv", "候选覆盖", "每个候选的模块数及完整配对数", "Module and complete-pair counts by candidate"),
                    ("fields.csv", "字段说明", "单位、定义与空白语义", "Units, definitions and blank semantics"),
                    ("environment.json", "环境与来源", "提交、方法、输入摘要与预算", "Commit, methods, input hashes and budgets")):
                zh += f"| [{label}]({filename}) | {meaning} |\n"
                en += f"| [{filename}]({filename}) | {english} |\n"
        zh += f"""

[{'优化与对比目录' if ref else '参考目录'}]({other}/README.md) · [{'参考时间基准' if ref else '优化时间基准'}]({'../../' + target if ref else '..'}/README.md)

字节字段单位为 byte；降低比例使用 0–100 的百分数。空白表示缺测或不适用，已测零保留为 0。
{cases_zh}差值和降低比例按完整配对计算。
"""
        en += f"""

[{'Optimized and comparison directory' if ref else 'Reference directory'}]({other}/README-en.md) · [{'Reference timing' if ref else 'Optimized timing'}]({'../../' + target if ref else '..'}/README-en.md)

Byte fields use bytes; reduction percentages use the 0–100 scale. Blank means missing or not applicable; measured zero is 0.
{cases_en} Differences and reductions use complete pairs.
"""
        (directory / "README.md").write_text(zh)
        (directory / "README-en.md").write_text(en)
    label, zh_platform, en_platform, zh_cases, en_cases = PLATFORM[target]
    extra_zh = ("\nAArch64 与 RVA23 数据来自不同操作系统分配器，绝对字节数不可跨目标直接比较。"
                if target != "aarch64" else "")
    extra_en = ("\nAArch64 and RVA23 figures come from different operating-system allocators; "
                "absolute byte counts are not comparable across targets."
                if target != "aarch64" else "")
    sections = {
        "README.md": f"""## 内存与尺寸数据（{label}）

仓库提供 {label} 参考和优化实现的内存与尺寸实测数据（{zh_platform}）。
**[合并大表](benchmarks/ngcc-opt-{target}/memory/comparison.csv)** 覆盖 {len(comparisons)} 个参考配置，
同一行列出两侧堆工作空间、存活堆、栈水位、RSS、差值、案例数、状态，以及声明尺寸与实际长度范围。
当前 {passes}/{total} 个实现配置完整通过，{pairs} 组完整配对，超时 {timeouts} 个。
{zh_cases}；具体测量口径见 [内存采集说明](docs/zh/memory-collection.md)。{extra_zh}

[参考内存目录](benchmarks/ngcc/memory/{target}/README.md) · [优化与对比目录](benchmarks/ngcc-opt-{target}/memory/README.md)
""",
        "README-en.md": f"""## Memory and size data ({label})

The repository provides measured {label} memory and sizes for reference and optimized implementations ({en_platform}).
The **[combined table](benchmarks/ngcc-opt-{target}/memory/comparison.csv)** covers {len(comparisons)} reference configurations,
with both sides' workspace heap, live heap, stack watermark, RSS, differences, cases, statuses,
declared sizes and observed length ranges in each row.
Current coverage: {passes}/{total} complete implementation configurations, {pairs} complete pairs, {timeouts} timeouts.
{en_cases}; see the [memory collection guide](docs/en/memory-collection.md).{extra_en}

[Reference memory](benchmarks/ngcc/memory/{target}/README-en.md) · [Optimized memory and comparisons](benchmarks/ngcc-opt-{target}/memory/README-en.md)
"""}
    for name, section in sections.items():
        path = root / name
        if path.exists():
            path.write_text(splice_root_section(path.read_text(), target, section))


def splice_root_section(text, target, section):
    """Keep one subsection per target inside the shared memory-data block."""
    outer = re.search(r"<!-- memory-data:start -->(.*?)<!-- memory-data:end -->", text, flags=re.S)
    if not outer:
        return text
    body = outer.group(1)
    parts = dict(re.findall(
        r"<!-- memory-data:([a-z0-9]+):start -->(.*?)<!-- memory-data:\1:end -->", body, flags=re.S))
    if not parts:
        parts["aarch64"] = body
    parts[target] = section
    order = [t for t in TARGET_ORDER if t in parts]
    order += sorted(t for t in parts if t not in order)
    blocks = []
    for t in order:
        body_t = parts[t].strip("\n")
        blocks.append(f"<!-- memory-data:{t}:start -->\n{body_t}\n<!-- memory-data:{t}:end -->")
    inner = "\n\n".join(blocks)
    return text[:outer.start(1)] + "\n" + inner + "\n" + text[outer.end(1):]


def publish(sources, env, root, target):
    directories = memory_directories(root, target)
    for b, src in sources.items():
        for r in src["configurations"]:
            validate(r)
        save(directories[b] / "samples.json", src)
    save(directories["optimized"] / "environment.json", env)
    tables = {}
    rows = {}
    for b, src in sources.items():
        rows[b] = [module_row(r) for r in src["configurations"]]
        dest = directories[b]
        tables[dest / "modules.csv"] = rows[b]
        ops = []
        for r in src["configurations"]:
            names = sorted({o["operation"] for s in r["samples"] for o in s["operations"]})
            for name in names:
                o = {k: r[k] for k in IDENTITY}
                o.update(implementation=b, status=r["status"], operation=name)
                for m in METRICS[:3]:
                    vals = profile_values(r, m, name)
                    o[m] = max(vals) if vals else None
                    o[m + "_samples"] = len(vals)
                ops.append(o)
        tables[dest / "operations.csv"] = ops
    directory = directories["optimized"]
    refs = sources["reference"]["configurations"]
    opts = {r["module"]: r for r in sources["optimized"]["configurations"]}
    opt_rows = {r["module"]: r for r in rows["optimized"]}
    comparisons, statuses = [], []
    for rec, refrow in zip(refs, rows["reference"]):
        opt = opts.get(rec["module"])
        optrow = opt_rows.get(rec["module"], {})
        complete = rec["status"] == "pass" and opt is not None and opt["status"] == "pass"
        row = {k: rec[k] for k in IDENTITY}
        row["reference_status"] = rec["status"]
        row["optimized_status"] = opt["status"] if opt else "not_available"
        row["complete_pair"] = complete
        for side, r in (("reference", refrow), ("optimized", optrow)):
            for mode in ("native", "heap", "stack"):
                row[side + "_" + mode + "_samples"] = r.get(mode + "_samples", 0)
        for m in METRICS:
            a, b = refrow.get(m), optrow.get(m)
            row["reference_" + m], row["optimized_" + m] = a, b
            row["delta_" + m] = b - a if complete else None
            row["reduction_percent_" + m] = 100 * (a - b) / a if complete and a else None
        if complete:
            a = [s for s in rec["samples"] if s["mode"] == "native"]
            b = [s for s in opt["samples"] if s["mode"] == "native"]
            aa, bb = {s["sample"]: s for s in a}, {s["sample"]: s for s in b}
            row["paired_public_outputs_equal"] = aa.keys() == bb.keys() and all(
                aa[i]["public_checksum"] == bb[i]["public_checksum"] for i in aa)
            row["sizes_equal"] = aa.keys() == bb.keys() and all(
                all(aa[i][k] == bb[i][k] for k in LENGTHS + ("kex_messages_bytes",)) for i in aa)
            av, bv = profile_values(rec, METRICS[3]), profile_values(opt, METRICS[3])
            row["rss_observed_ranges_overlap"] = max(min(av), min(bv)) <= min(max(av), max(bv))
        else:
            row.update(paired_public_outputs_equal=None, sizes_equal=None,
                       rss_observed_ranges_overlap=None)
        for side, r, observed in (("reference", rec, refrow), ("optimized", opt, optrow)):
            for field in ("backend", "reason", "failure"):
                row[side + "_" + field] = observed.get(field, "")
            size = size_row(r) if r else {}
            for field in size_row(rec):
                if field not in IDENTITY + ("implementation", "status", "native_samples"):
                    row[side + "_" + field] = size.get(field)
        comparisons.append(row)
        for side, r in (("reference", rec), ("optimized", opt)):
            st = {k: rec[k] for k in IDENTITY}
            st.update(implementation=side, status=r["status"] if r else "not_available",
                      requested_samples=rec["requested_samples"])
            for mode in ("native", "heap", "stack"):
                st[mode + "_samples"] = sum(s["mode"] == mode for s in r["samples"]) if r else 0
            st["reason"] = r.get("reason", "") if r else "No optimized module was built"
            st["failure"] = json.dumps(r.get("failure", {}), sort_keys=True) if r else ""
            statuses.append(st)
    tables[directory / "comparison.csv"] = comparisons
    tables[directory / "sizes.csv"] = [size_row(r) for src in sources.values()
                                      for r in src["configurations"]]
    tables[directories["reference"] / "sizes.csv"] = [size_row(r) for r in refs]
    tables[directory / "statuses.csv"] = statuses
    summary = []
    candidates = []
    for cid in sorted({r["candidate_id"] for r in refs}):
        group = [r for r in comparisons if r["candidate_id"] == cid]
        candidates.append({"candidate_id": cid, "algorithm": group[0]["algorithm"],
                           "type": group[0]["type"], "reference_configurations": len(group),
                           "optimized_configurations": sum(r["optimized_status"] != "not_available" for r in group),
                           "complete_pairs": sum(r["complete_pair"] for r in group)})
    tables[directory / "candidates.csv"] = candidates
    for category in ("all", "kem", "sign", "kex", "hash"):
        group = [r for r in comparisons if category == "all" or r["type"] == category]
        row = {"type": category, "reference_configurations": len(group),
               "optimized_configurations": sum(r["optimized_status"] != "not_available" for r in group),
               "reference_pass": sum(r["reference_status"] == "pass" for r in group),
               "optimized_pass": sum(r["optimized_status"] == "pass" for r in group),
               "complete_pairs": sum(r["complete_pair"] for r in group)}
        for m in METRICS:
            deltas = [r["delta_" + m] for r in group if r["complete_pair"]]
            for label, pred in (("reduced", lambda x: x < 0), ("unchanged", lambda x: x == 0),
                                ("increased", lambda x: x > 0)):
                row[m + "_" + label] = sum(pred(d) for d in deltas)
        summary.append(row)
    tables[directory / "summary.csv"] = summary
    fields = []
    for path, records in tables.items():
        for field in write_csv(path, records):
            unit = "percent (0–100)" if "percent" in field else "bytes" if "bytes" in field else ""
            note = ("API declaration capacity, not observed length" if "capacity" in field else
                    "Additional requested live allocations during one operation" if "heap_workspace" in field else
                    "Whole intercepted requested live heap; excludes mmap/allocator overhead" if "heap_live" in field else
                    "Touched stack watermark; not exact SP maximum" if "stack_touched" in field else
                    "Fresh native process whole validated flow" if "rss" in field else
                    "Paired fixed-seed public output comparison" if "outputs_equal" in field else "")
            if field.startswith("delta_"):
                note += "; optimized minus reference; full pairs only"
            if field.startswith("reduction_percent_"):
                note += "; 100*(reference-optimized)/reference; zero denominator blank"
            fields.append({"table": str(path.relative_to(root)), "field": field,
                           "unit": unit, "definition": note,
                           "empty_semantics": "Missing or not applicable; measured zero remains 0"})
    write_csv(directory / "fields.csv", fields)
    publish_navigation(sources, root, target, comparisons)
    return tables


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path)
    p.add_argument("--inventory", type=Path)
    p.add_argument("--source-root", type=Path)
    p.add_argument("--output-root", required=True, type=Path)
    p.add_argument("--target", default="aarch64")
    args = p.parse_args()
    if args.archive:
        if not args.inventory:
            p.error("--archive requires --inventory")
        sources, env = import_archive(args.archive, args.inventory)
    else:
        if not args.source_root:
            p.error("Provide --archive or --source-root")
        sources, env = load_publication(args.source_root, args.target)
    tables = publish(sources, env, args.output_root, args.target)
    print(json.dumps({str(k.relative_to(args.output_root)): len(v) for k, v in tables.items()}, indent=2))


if __name__ == "__main__":
    main()
