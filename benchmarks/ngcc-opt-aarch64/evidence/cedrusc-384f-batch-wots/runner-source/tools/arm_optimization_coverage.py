#!/usr/bin/env python3
"""Retain every candidate/parameter and distinguish implementation from qualification."""
import argparse
import csv
import json
from pathlib import Path

from arm_optimization import OPT, write


def coverage(catalog, evidence):
    measured = {}
    for folder in evidence:
        plan = json.loads((folder / "plan.json").read_text())
        results = json.loads((folder / "results.json").read_text())
        if results["status"] != "complete":
            raise ValueError("coverage input run is incomplete")
        message_bytes = plan.get("message_bytes")
        if message_bytes is None:
            lengths = {json.loads((folder / record["raw"]).read_text())["message_bytes"]
                       for row in results["results"] for record in row["records"]}
            if len(lengths) != 1:
                raise ValueError("older run does not have one verified message size")
            message_bytes = lengths.pop()
        if message_bytes != 56:
            continue
        for result in results["results"]:
            result = {**result, "hash_repetitions": result.get("hash_repetitions",
                      plan.get("hash_repetitions", 1) if result["id"].startswith("hash-") else 1)}
            key = (result["id"], result["parameter"])
            # Keep formal qualification if a later exploration also exists.
            if key in measured and measured[key].get("qualified") and not result.get("qualified"):
                continue
            measured[key] = result
    rows = []
    for candidate in catalog["candidates"]:
        config_path = OPT / candidate["id"] / "implementation.json"
        implemented = set(json.loads(config_path.read_text())["parameters"]) if config_path.exists() else set()
        for parameter in candidate["parameters"]:
            label = parameter["parameter"]
            result = measured.get((candidate["id"], label))
            state = ("implemented_unmeasured" if label in implemented else "queued")
            if parameter["baseline_status"] != "pass":
                state = "baseline_" + parameter["baseline_status"]
            summary = {}
            if result:
                state = result["status"]
                summary = next((s for s in result["summary"] if s["operation"] == "end_to_end"), {})
            rows.append({"id": candidate["id"], "name": candidate["name"], "parameter": label,
                         "baseline_status": parameter["baseline_status"], "status": state,
                         "assembly_implemented": label in implemented,
                         "qualified": bool(result and result.get("qualified")),
                         "hash_repetitions": result.get("hash_repetitions", 1) if result else None,
                         "wall_speedup": summary.get("wall_speedup"),
                         "cpu_speedup": summary.get("cpu_speedup"),
                         "kat_status": result.get("kat", {}).get("status") if result else None})
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog", type=Path, required=True)
    p.add_argument("--evidence", type=Path, action="append", default=[])
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    rows = coverage(json.loads(args.catalog.read_text()), args.evidence)
    args.output.mkdir(parents=True, exist_ok=True)
    write(args.output / "coverage.json", {
        "schema": 1, "candidates": len({r["id"] for r in rows}), "parameters": len(rows),
        "implemented": sum(r["assembly_implemented"] for r in rows),
        "qualified": sum(r["qualified"] for r in rows), "results": rows})
    with (args.output / "coverage.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
