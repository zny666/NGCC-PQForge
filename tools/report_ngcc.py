#!/usr/bin/env python3
"""Summarize build, native-flow and upstream-KAT evidence separately."""
import argparse
import collections
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path, default=Path(__file__).resolve().parents[1] / "metadata/ngcc/candidates.json")
    p.add_argument("--build-reports", nargs="+", type=Path, required=True)
    p.add_argument("--native-dirs", nargs="*", type=Path, default=[])
    p.add_argument("--kat-dirs", nargs="*", type=Path, default=[])
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    inventory = json.loads(a.inventory.read_text())
    builds = {}
    architectures = set()
    for path in a.build_reports:
        report = json.loads(path.read_text())
        if report["source_commit"] != inventory["harness_commit"]:
            p.error("build report source pin differs from inventory")
        architectures.add(report["architecture"])
        for row in report["candidates"]:
            builds[(report["architecture"], row["id"])] = row

    def evidence(dirs):
        rows = {}
        for directory in dirs:
            for path in ([directory] if directory.is_file() else sorted(directory.glob("*.log"))):
                for line in path.read_text(errors="replace").splitlines():
                    if not line.startswith("RESULT "):
                        continue
                    words = line.split()
                    if len(words) >= 4:
                        rows[(words[1], words[2])] = {"instance": words[2], "status": words[3],
                                                      "detail": line, "log": str(path)}
            if directory.is_dir():
                for path in sorted(directory.glob("*.native.json")):
                    record = json.loads(path.read_text())
                    if record.get("results") and any(s.startswith("RESULT ") for s in record["results"]):
                        continue
                    instance = Path(record["module"]).stem
                    status = "LOADFAIL" if any(s.startswith("LOAD_FAIL") for s in record.get("results", [])) else "PROCESSFAIL"
                    rows[(record["id"], instance)] = {
                        "instance": instance, "status": status, "log": record["log"],
                        "detail": f"RESULT {record['id']} {instance} {status} exit={record['exit']}",
                    }
        grouped = collections.defaultdict(list)
        for (identity, _), row in rows.items():
            grouped[identity].append(row)
        return grouped

    native, kat = evidence(a.native_dirs), evidence(a.kat_dirs)
    candidates = []
    for row in inventory["candidates"]:
        identity = row["id"]
        platform_builds = {arch: builds[(arch, identity)] for arch in architectures
                           if (arch, identity) in builds}
        module_count = sum(len(b["libraries"]) for b in platform_builds.values())
        nr, kr = native[identity], kat[identity]
        candidates.append({"id": identity, "name": row["name"], "type": row["type"],
                           "included": row["included"], "compiled_modules": module_count,
                           "builds_by_architecture": {
                               arch: {"compiled_modules": len(b["libraries"]), "build_exit": b["build_exit"]}
                               for arch, b in sorted(platform_builds.items())},
                           "native_candidate_pass": any(r["status"] == "PASS" for r in nr),
                           "native_parameter_results": nr, "kat_parameter_results": kr})
    included = [r for r in candidates if r["included"]]
    summary = {"included_candidates": len(included),
               "candidates_with_modules": sum(r["compiled_modules"] > 0 for r in included),
               "candidates_with_native_pass": sum(r["native_candidate_pass"] for r in included),
               "native_parameter_statuses": dict(collections.Counter(r["status"] for rows in native.values() for r in rows)),
               "kat_parameter_statuses": dict(collections.Counter(r["status"] for rows in kat.values() for r in rows))}
    document = {"schema": 1, "as_of": inventory["as_of"], "architectures": sorted(architectures),
                "source_commit": inventory["harness_commit"],
                "scope": "one passing parameter establishes candidate execution; all parameter outcomes remain listed",
                "summary": summary, "candidates": candidates}
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.with_suffix(".json").write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n")
    lines = ["id\ttype\tname\tincluded\tcompiled_modules\tnative_pass_parameters\tnative_other_parameters\tkat_pass_parameters\tkat_other_parameters"]
    for r in candidates:
        nr, kr = r["native_parameter_results"], r["kat_parameter_results"]
        fields = [r["id"], r["type"], r["name"], str(r["included"]), str(r["compiled_modules"]),
                  str(sum(x["status"] == "PASS" for x in nr)), str(sum(x["status"] != "PASS" for x in nr)),
                  str(sum(x["status"] == "PASS" for x in kr)), str(sum(x["status"] != "PASS" for x in kr))]
        lines.append("\t".join(fields))
    a.output.with_suffix(".tsv").write_text("\n".join(lines) + "\n")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
