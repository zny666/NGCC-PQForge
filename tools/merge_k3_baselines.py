#!/usr/bin/env python3
"""Merge per-candidate K3 shard baselines into the single 589-profile reference dataset.

Collection runs `performance.py baseline --id <candidate> --samples auto --cpu 2`
per candidate on two sharded K3 boards. This merger reassembles those outputs
into the published dataset shape (schema/evidence/statuses/records/summary),
using the aarch64 reference publication as the canonical profile inventory and
applying the repository's policy exclusions and sign-19 restricted classification.
"""
import argparse
import collections
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from benchmark_all import summarize, sha, write

RESTRICTED_ERROR = ("author wide SM3 profile is explicitly unavailable; "
                    "experimental profiles are separate")
THREAD_KEYS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
               "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")

K3_ISA = ("rv64imafdcvh_zicbom_zicbop_zicboz_zicntr_zicond_zicsr_zifencei_zihintntl_"
          "zihintpause_zihpm_zimop_zaamo_zalrsc_zawrs_zfa_zfbfmin_zfh_zfhmin_zca_zcb_"
          "zcd_zcmop_zba_zbb_zbc_zbs_zkt_zvbb_zvbc_zve32f_zve32x_zve64d_zve64f_zve64x_"
          "zvfbfmin_zvfbfwma_zvfh_zvfhmin_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_zvksh_"
          "zvkt_smaia_smstateen_ssaia_sscofpmf_ssnpm_sstc_svade_svinval_svnapot_svpbmt_sdtrig")

K3_ENVIRONMENT = {
    "cpu": "SpacemiT K3 Pico ITX (k3-board1, k3-board2)",
    "architecture": "riscv64",
    "os": "Linux-6.18.3-generic-riscv64-with-glibc2.43",
    "worker_threads": 1,
    "cpu_id": 2,
    "cpu_affinity": "single CPU, verified before exec",
    "thread_environment": {name: "1" for name in THREAD_KEYS},
    "isa_profile": "RVA23U64-subset",
    "isa_actual": K3_ISA,
    "isa_deviations": ["Zacas", "Zabha", "Zicclsm"],
    "isa_deviation_note": ("missing from the board-reported ISA string; the scalar "
                           "rv64gc reference kernels do not depend on them"),
    "vlen_bits": 256,
    "cpu_freq_mhz": 2200,
    "frequency_governor": "userspace, cpu2 pinned at 2.2 GHz",
    "compiler": "gcc (Bianbu 15.2.0-16ubuntu1bb5) 15.2.0",
    "timer": "CLOCK_MONOTONIC_RAW",
    "timer_resolution_ns": 1,
    "collection": ("per-candidate performance.py baseline --samples auto --cpu 2, "
                   "sharded across two idle K3 boards; samples 3..30 per parameter "
                   "(15 s phase budget, minimum 3)"),
}


def is_restricted(identity, key):
    return (identity == "sign-19" and "SM3" in key
            and any(level in key for level in ("384", "512"))
            and "PQForge-Wide" not in key)


def load_collections(directories):
    records, statuses, excluded, origins = {}, {}, {}, {}
    for directory in directories:
        for path in sorted(directory.glob("*/performance.json")):
            document = json.loads(path.read_text())
            origins[str(path)] = sha(path)
            for row in document["statuses"]:
                identity = (row["id"], row["module"])
                if row["status"] == "excluded":
                    excluded[identity] = row
                statuses[identity] = row
            for row in document["records"]:
                identity = (row["id"], row["module"])
                if identity in records:
                    raise ValueError("duplicate collected profile: " + str(identity))
                records[identity] = row
    return records, statuses, excluded, origins


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collections", nargs="+", type=Path, required=True)
    parser.add_argument("--reference", type=Path,
                        default=ROOT / "benchmarks/data/aarch64/performance.json")
    parser.add_argument("--policy", type=Path,
                        default=ROOT / "metadata/ngcc/performance-policy.json")
    parser.add_argument("--output", type=Path, required=True, help="fresh output directory")
    parser.add_argument("--env", type=Path, help="JSON environment evidence overrides")
    parser.add_argument("--build-reports", nargs="*", type=Path, default=[])
    args = parser.parse_args()
    if args.output.exists():
        parser.error("use a fresh output directory")

    canonical = json.loads(args.reference.read_text())["statuses"]
    if len(canonical) != 589:
        parser.error("canonical reference inventory must hold 589 profiles")
    policy = json.loads(args.policy.read_text())
    whole_exclusions = {row["id"]: row["exclusion_reason"] for row in policy["candidates"]
                        if row.get("performance_collection") is False}
    records, collected_statuses, collected_excluded, origins = load_collections(args.collections)

    environment = dict(K3_ENVIRONMENT)
    if args.env:
        environment.update(json.loads(args.env.read_text()))

    statuses, merged_records, summary, gaps = [], [], [], []
    for row in canonical:
        key, identity, module = row["key"], row["id"], row["module"]
        base = {k: row[k] for k in ("key", "id", "kind", "module", "backend", "api") if k in row}
        base.setdefault("kind", "ngcc")
        base.setdefault("backend", "Reference_Implementation")
        base.setdefault("api", "reference")
        if identity in whole_exclusions:
            statuses.append({**base, "instance": None, "profile_origin": None,
                             "status": "excluded", "samples": 0,
                             "reason": whole_exclusions[identity]})
            continue
        if is_restricted(identity, key):
            statuses.append({**base, "instance": None, "profile_origin": "author",
                             "status": "restricted", "samples": 0, "error": RESTRICTED_ERROR})
            continue
        if (identity, module) in collected_excluded:
            source = collected_excluded[(identity, module)]
            statuses.append({**base, "instance": None, "profile_origin": None,
                             "status": "excluded", "samples": 0,
                             "reason": source.get("reason", "policy exclusion")})
            continue
        collected = records.get((identity, module))
        collected_status = collected_statuses.get((identity, module), {})
        if not collected or collected_status.get("status") != "pass":
            gaps.append({"key": key, "id": identity, "module": module,
                         "collected_status": collected_status.get("status", "missing")})
            continue
        data = collected["data"]
        if data.get("instance") != row.get("instance"):
            gaps.append({"key": key, "id": identity, "module": module,
                         "collected_status": "instance mismatch: " + str(data.get("instance"))})
            continue
        origin = "experimental" if "PQForge-Wide" in key else "author"
        status = {**base, "instance": data["instance"], "profile_origin": origin,
                  "status": "pass", "samples": data["samples"],
                  "module_sha256": collected.get("module_sha256"),
                  "observed_max_threads": collected_status.get("observed_max_threads")}
        digest = hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        statuses.append(status)
        merged_records.append({**status, "data": data, "data_sha256": digest})
        summary.extend(summarize(data, {k: status[k] for k in
                                        ("key", "id", "instance", "backend", "api", "profile_origin")}))

    counts = collections.Counter(row["status"] for row in statuses)
    coverage = {"candidates": len({row["id"] for row in statuses}),
                "profiles": len(statuses), "pass": counts["pass"],
                "excluded": counts["excluded"], "restricted": counts["restricted"],
                "gaps": len(gaps)}
    report = {"coverage": coverage, "gaps": gaps,
              "collection_origins_sha256": origins,
              "build_reports_sha256": {str(p): sha(p) for p in args.build_reports},
              "environment": environment}
    args.output.mkdir(parents=True)
    write(args.output / "merge-report.json", report)
    if gaps or counts["pass"] != 580 or coverage["candidates"] != 119:
        print(json.dumps(coverage, indent=2))
        print("GAPS:", json.dumps(gaps[:20], indent=2))
        raise SystemExit("incomplete coverage; merge-report.json written, dataset not published")
    document = {"schema": 1,
                "evidence": {"environment": environment,
                             "status_counts": dict(counts),
                             "ngcc_candidates": coverage["candidates"],
                             "ngcc_modules": len(statuses),
                             "expected_profiles": 589,
                             "expected_measured_profiles": sum(r["status"] != "excluded" for r in statuses),
                             "sample_count": sum(r["samples"] for r in statuses),
                             "validation_scope": "API warmup and per-sample correctness; complete KAT tracked separately",
                             "collection_origins_sha256": origins,
                             "build_reports_sha256": report["build_reports_sha256"],
                             "source_commit": json.loads((ROOT / "vendor/ngcc/upstream.json").read_text())["source_commit"]},
                "statuses": statuses, "records": merged_records, "summary": summary}
    write(args.output / "performance.json", document)
    print(json.dumps(coverage, indent=2))
    print("Merged dataset:", args.output / "performance.json")


if __name__ == "__main__":
    main()