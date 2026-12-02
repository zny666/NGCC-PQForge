#!/usr/bin/env python3
"""Prepare the authorized local optimization queue without starting benchmarks."""
import argparse
import json
from pathlib import Path
import platform
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    inventory = json.loads(a.inventory.read_text())
    order = {"kem": 0, "sign": 1, "kex": 2, "hash": 3}
    rows = sorted((row for row in inventory["candidates"] if row["included"]),
                  key=lambda row: (order[row["type"]], int(row["id"].split("-")[1])))
    cpu = platform.processor()
    if platform.system() == "Darwin":
        cpu = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
    data = {
        "schema": 1, "authorization": "Finish remediation, then optimize candidates one by one locally",
        "phase": "remediation", "benchmark_started": False,
        "environment": {"cpu": cpu, "architecture": platform.machine(),
                        "native_performance_only": True},
        "gate": {"state": "waiting_for_remediation",
                 "requires": ["Known implementation defects resolved",
                              "Parameter normal and negative flows verified",
                              "Available independent vectors reconciled",
                              "Restricted parameters resolved before claiming complete repair"],
                 "pending_categories": ["UVW validation", "Phoenix restricted parameters",
                                        "Galas full KAT", "CTL native binary128 portability"],
                 "reconciled_vector_categories": ["LWR detached signature prefix",
                                                   "SQIsign2D Level 3 mixed-parameter records"]},
        "candidates": [{"position": i + 1, "id": row["id"], "name": row["name"],
                        "type": row["type"], "optimization_status": "queued",
                        "native_baseline_requirement": "ARM64 port required" if row["id"] == "kem-12"
                        else "Verified native ARM64 baseline required"}
                       for i, row in enumerate(rows)],
    }
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"Queued {len(rows)} retained candidates; performance execution awaits completed remediation")


if __name__ == "__main__":
    main()
