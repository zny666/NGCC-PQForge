#!/usr/bin/env python3
"""Export a completed collection's essential evidence, samples and statistics."""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path

from benchmark_all import sha, summarize, write
from documentation_languages import write_document_pair


def publish(source, output):
    source, output = Path(source), Path(output)
    batch = json.loads((source / "baseline.json").read_text())
    if batch["status"] != "complete":
        raise ValueError("only a completed collection can be published")
    recovery = batch.get("process_recovery")
    if not recovery or not recovery.get("restored_at"):
        raise ValueError("repair processes must be restored before publication")
    rows = batch["records"]
    if len(rows) != batch["expected_profiles"] or len({r["key"] for r in rows}) != len(rows):
        raise ValueError("collection has missing or duplicate profiles")
    if sum(r["status"] != "excluded" for r in rows) != batch["expected_measured_profiles"]:
        raise ValueError("measurement policy and profile coverage differ")
    rows = [row for row in rows if row["kind"] == "ngcc"]
    if not rows or any(row.get("api") not in (None, "reference") or
                       (row["status"] == "pass" and row.get("backend") not in
                        ("Reference_Implementation", "reference")) for row in rows):
        raise ValueError("publication requires reference profiles")
    if output.exists():
        raise ValueError("use a fresh publication directory")
    summary, records, statuses = [], [], []
    for row in rows:
        status = {key: row[key] for key in (
            "key", "id", "kind", "module", "instance", "backend", "api", "profile_origin",
            "status", "samples", "reason", "error", "module_sha256", "observed_max_threads")
            if key in row}
        status.setdefault("samples", 0)
        statuses.append(status)
        if row["status"] != "pass":
            continue
        raw = source / row["raw_path"]
        if not raw.resolve().is_relative_to(source.resolve()) or sha(raw) != row["raw_sha256"]:
            raise ValueError("raw sample bytes differ from the collection receipt")
        data = json.loads(raw.read_text())
        if data.get("validation") != "pass" or data.get("unit") != "ns" or data["samples"] != row["samples"]:
            raise ValueError("raw sample validation or count mismatch")
        if (data.get("scope") not in (None, "pqforge-reference-api") or
                data.get("actual_backend") not in (None, "Reference_Implementation", "reference")):
            raise ValueError("raw samples must use the reference implementation and API")
        if row["kind"] == "ngcc":
            if data["id"] != row["id"] or data["instance"] != row["instance"]:
                raise ValueError("NGCC sample identity mismatch")
        elif data["algorithm"] != row["id"] or data["actual_backend"] != row["backend"]:
            raise ValueError("integrated sample identity mismatch")
        identity = {key: row[key] for key in ("key", "id", "instance", "backend", "api", "profile_origin")}
        summary.extend(summarize(data, identity))
        records.append({**status, "raw_sha256": row["raw_sha256"],
                        "data_sha256": hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
                        "collector_sha256": row.get("collector_sha256", batch["tool_sha256"]),
                        "data": data})
    evidence_keys = (
        "expected_profiles", "expected_measured_profiles",
        "ngcc_modules", "ngcc_candidates", "environment", "validation_scope", "timing_scope",
        "sampling", "source_commit", "source_receipt_sha256", "build_report_sha256",
        "package_manifest_sha256", "compile_flags", "runner_compile_flags", "collection_scope",
        "runner_source_sha256", "runner_sha256", "tool_sha256", "performance_policy")
    evidence = {key: batch[key] for key in evidence_keys if key in batch}
    evidence.update(expected_profiles=len(rows),
                    expected_measured_profiles=sum(row["status"] != "excluded" for row in rows),
                    ngcc_candidates=len({row["id"] for row in rows}),
                    ngcc_modules=len(rows),
                    sample_count=sum(row["samples"] for row in rows if row["status"] == "pass"))
    if "sampling" in evidence:
        evidence["sampling"] = {key: value for key, value in evidence["sampling"].items() if key != "integrated"}
    libraries = {}
    for path, digest in batch.get("runtime_libraries_sha256", {}).items():
        name = Path(path).name
        if not (name.startswith("libpqforge") or name.startswith("libcrypto")):
            continue
        if name in libraries and libraries[name] != digest:
            raise ValueError("runtime library names are ambiguous")
        libraries[name] = digest
    evidence["runtime_libraries_sha256"] = libraries
    evidence["status_counts"] = dict(collections.Counter(row["status"] for row in rows))
    evidence["repair_processes_restored"] = True
    evidence["publication_tool_sha256"] = sha(__file__)
    evidence["sleep_audits"] = [
        {key: value for key, value in json.loads(path.read_text()).items() if key in (
            "status", "sleep_started", "full_wake", "affected_module", "invalidated_partial_samples",
            "retained_successful_profiles", "latest_retained_result", "action")}
        for path in sorted(source.glob("sleep-audit-*.json"))]
    evidence["automatically_invalidated_sleep_runs"] = len(batch.get("sleep_invalidations", []))
    output.mkdir(parents=True)
    write(output / "performance.json", {"schema": 1, "evidence": evidence,
                                       "statuses": statuses, "records": records, "summary": summary})
    for name, data in (("performance.csv", summary), ("statuses.csv", statuses)):
        fields = sorted({key for row in data for key in row})
        with (output / name).open("w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(data)
    counts = evidence["status_counts"]
    english = (
        "# Reference performance results\n\n"
        f"Processed {len(rows)} profiles: " + ", ".join(f"{n} {status}" for status, n in sorted(counts.items())) +
        ".\n\n`performance.json` retains verified raw operation samples and source/binary fingerprints. "
        "`performance.csv` provides per-operation statistics; `statuses.csv` includes exclusions and failures.\n\n"
        "This macOS collection uses one worker without hard CPU binding or asserted core isolation. "
        "UVW signature and the two TRINE-512 profiles remain excluded by policy. "
        "Zero durations are explicitly clock-limited observations. "
        "Warmup, validation and result I/O are excluded from operation timings; "
        "the complete KEX protocol includes both peers and protocol bookkeeping.\n\n"
        "Full execution logs, process identities and invalidated samples remain in the local collection cache. "
        "API sample validation and full KAT coverage are recorded separately.\n")
    status_labels = {"pass": "成功", "excluded": "排除", "restricted": "受限",
                     "fail": "失败", "failed": "失败", "error": "错误"}
    chinese = (
        "# 参考性能结果\n\n"
        f"已处理 {len(rows)} 个参数条目：" +
        "、".join(f"{n} 项{status_labels.get(status, status)}" for status, n in sorted(counts.items())) +
        "。\n\n`performance.json` 保留经过校验的原始操作样本和源码／二进制指纹。"
        "`performance.csv` 提供逐操作统计；`statuses.csv` 包含排除和失败状态。\n\n"
        "本次 macOS 采集使用单个工作线程，未硬绑核，也未声明核心隔离。"
        "UVW 签名和两个 TRINE-512 参数条目仍按策略排除。"
        "零耗时明确标记为时钟分辨率受限的观测。"
        "操作计时不包含预热、验证和结果 I/O；完整 KEX 协议包含双方和协议管理步骤。\n\n"
        "完整执行日志、进程标识和失效样本保存在本地采集缓存。"
        "API 样本验证与完整 KAT 覆盖分别记录。\n")
    write_document_pair(output / "README.md", chinese, english)
    return {"profiles": len(rows), "status_counts": counts, "output": str(output)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(publish(args.source, args.output), indent=2))


if __name__ == "__main__":
    main()
