#!/usr/bin/env python3
"""Record forum coverage, applied source receipts and exact module verification."""
import argparse
import collections
import hashlib
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--forum", type=Path, required=True)
    p.add_argument("--build-reports", nargs="+", type=Path, required=True)
    p.add_argument("--native-dirs", nargs="+", type=Path, required=True)
    p.add_argument("--kat-dirs", nargs="+", type=Path, required=True)
    p.add_argument("--ledgers", nargs="+", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--source-receipt", type=Path, help="Final source hash inventory to preserve with the report")
    a = p.parse_args()
    forum = json.loads(a.forum.read_text())
    builds, native, kat = {}, {}, collections.defaultdict(list)
    for path in a.build_reports:
        report = json.loads(path.read_text())
        for row in report["candidates"]:
            builds[row["id"]] = row
    for directory in a.native_dirs:
        for path in sorted(directory.glob("*.native.json")):
            row = json.loads(path.read_text())
            native[(row["id"], Path(row["module"]).name)] = row
    for directory in a.kat_dirs:
        for path in sorted(directory.glob("*.kat.json")):
            row = json.loads(path.read_text())
            kat[row["id"]].append(row)
    latest_kats = {}
    for identity, runs in kat.items():
        for run in runs:
            for line in run.get("results", []):
                words = line.split()
                if len(words) >= 4 and words[0] == "RESULT":
                    latest_kats[(identity, words[2])] = words[3]
    receipts, changes = [], collections.defaultdict(list)
    for path in a.ledgers:
        data = path.read_bytes()
        ledger = json.loads(data)
        receipts.append({"path": str(path), "sha256": hashlib.sha256(data).hexdigest()})
        rows = ledger if isinstance(ledger, list) else ledger.get("changes", [])
        for row in rows:
            if "path" in row:
                changes[row["path"].split("/")[0]].append(row)
    candidates = []
    for thread in forum["candidates"]:
        identity = thread["id"]
        modules = []
        for module in builds.get(identity, {}).get("libraries", []):
            path = Path(module)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            result = native.get((identity, path.name))
            valid = result and result.get("module_sha256") == digest
            modules.append({"path": module, "sha256": digest,
                            "native_status": "PASS" if valid and result["exit"] == 0 else
                                             "FAIL" if valid else "UNTESTED",
                            "native_log": result["log"] if valid else None})
        candidates.append({
            "id": identity, "name": thread["name"], "url": thread["url"],
            "complete_thread_capture": thread["complete"], "html_sha256": thread["sha256"],
            "messages": [{"id": m["id"], "url": m["url"]}
                         for m in thread["messages"]],
            "handling": "source_revision_or_local_patch" if changes[identity] else "no_patch_selected",
            "changed_file_records": len(changes[identity]),
            "modules": modules, "kat_runs": kat[identity]})
    statuses = collections.Counter(m["native_status"] for r in candidates for m in r["modules"])
    data = {"schema": 1, "as_of": "2026-12-02",
            "scope": "Complete public-thread capture and implementation remediation; no claim of exhaustive security audit",
            "summary": {"complete_threads": sum(r["complete_thread_capture"] for r in candidates),
                        "captured_messages": sum(len(r["messages"]) for r in candidates),
                        "rebuilt_candidates": sum(bool(r["modules"]) for r in candidates),
                        "rebuilt_modules": sum(len(r["modules"]) for r in candidates),
                        "native_statuses": dict(statuses),
                        "latest_kat_statuses": dict(collections.Counter(latest_kats.values()))},
            "receipts": receipts, "candidates": candidates}
    a.output.parent.mkdir(parents=True, exist_ok=True)
    if a.source_receipt:
        receipt = a.source_receipt.read_bytes()
        dest = a.output.with_name("forum-source-receipt.json")
        dest.write_bytes(receipt)
        data["final_source_receipt"] = {"file": dest.name, "sha256": hashlib.sha256(receipt).hexdigest()}
    a.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(data["summary"]))


if __name__ == "__main__":
    main()
