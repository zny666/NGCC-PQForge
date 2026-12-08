#!/usr/bin/env python3
"""Update adopted optimization CSVs and platform documentation."""
import csv
from decimal import Decimal
import json
from pathlib import Path
from check_evidence_size import check as check_evidence_size
from generate_benchmark_overview import generate as generate_overview
from estimated_cycles import estimated_cycles

ROOT = Path(__file__).resolve().parents[1]


def render(directory):
    with (directory / "comparison.csv").open(newline="") as handle:
        reader = csv.DictReader(handle)
        fields = list(reader.fieldnames or ())
        rows = list(reader)
    if not rows:
        raise ValueError(f"Empty performance table: {directory}")
    identities = [(r["candidate_id"], r["parameter"], r["backend"], r["api"],
                   r["operation"]) for r in rows]
    if len(set(identities)) != len(identities):
        raise ValueError(f"Duplicate performance entries: {directory}")
    candidates = {r["candidate_id"] for r in rows}
    parameters = {(r["candidate_id"], r["parameter"]) for r in rows}
    platform = "aarch64" if directory.name.endswith("aarch64") else "rva23"
    cycles_enabled = platform == "aarch64"
    if cycles_enabled:
        config = json.loads((directory.parent / "overview-frequencies.json").read_text())
        value = config[platform]["frequency_ghz"]
        frequency = Decimal(value) if value is not None else None
        if frequency is not None and (not frequency.is_finite() or frequency <= 0):
            raise ValueError(f"Invalid estimation frequency: {platform}")
        for metric in ("mean", "median"):
            field = f"{metric}_cycles_estimated"
            if field not in fields:
                fields.append(field)
            for row in rows:
                measured = row.get("status", "pass") == "pass" and int(row["samples"]) > 0
                row[field] = estimated_cycles(row[f"{metric}_us"], frequency) if measured else ""
        with (directory / "comparison.csv").open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"{directory / 'comparison.csv'}: {len(candidates)} candidates, "
              f"{len(parameters)} parameters, {len(rows)} rows")
        return
    # Optimized results use one CSV; the platform README retains environment
    # and validation notes. Do not recreate obsolete Markdown table wrappers.
    print(f"{directory / 'comparison.csv'}: {len(candidates)} candidates, "
          f"{len(parameters)} parameters, {len(rows)} rows")


if __name__ == "__main__":
    check_evidence_size(ROOT)
    for target in ("aarch64", "rva23"):
        render(ROOT / f"benchmarks/ngcc-opt-{target}")
    generate_overview(ROOT)
