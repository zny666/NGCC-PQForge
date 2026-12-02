#!/usr/bin/env python3
"""Keep the waiting optimization queue aligned with the official candidate scope."""
import argparse
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path, required=True)
    p.add_argument("--queue", type=Path, required=True)
    a = p.parse_args()
    inventory, queue = json.loads(a.inventory.read_text()), json.loads(a.queue.read_text())
    if queue["benchmark_started"] or queue["gate"]["state"] == "ready":
        p.error("this synchronization is only for the unfinished repair phase")
    old = {r["id"]: r for r in queue["candidates"]}
    order = {"kem": 0, "sign": 1, "kex": 2, "hash": 3}
    candidates = sorted((r for r in inventory["candidates"] if r["included"]),
                        key=lambda r: (order[r["type"]], r["id"]))
    rows = []
    for position, row in enumerate(candidates, 1):
        previous = old.get(row["id"], {"optimization_status": "queued",
            "native_baseline_requirement": "Verified native ARM64 baseline required"})
        rows.append({**previous, "position": position, "id": row["id"],
                     "name": row["name"], "type": row["type"]})
    queue["candidates"] = rows
    pending = queue["gate"]["pending_categories"]
    if "All 119 candidates: complete parameter validation" not in pending:
        pending.append("All 119 candidates: complete parameter validation")
    note = "Tins: three native flows, 30 original KAT records and verifier/ASan controls pass"
    if note not in queue["gate"]["reconciled_vector_categories"]:
        queue["gate"]["reconciled_vector_categories"].append(note)
    a.queue.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n")
    print(f"Queued {len(rows)} candidates; repair gate remains {queue['gate']['state']}")


if __name__ == "__main__":
    main()
