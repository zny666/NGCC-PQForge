#!/usr/bin/env python3
"""Summarize build, native-flow and upstream-KAT evidence separately."""
import argparse
import collections
import hashlib
import json
import shlex
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inventory", type=Path, default=Path(__file__).resolve().parents[1] / "metadata/ngcc/candidates.json")
    p.add_argument("--build-reports", nargs="+", type=Path, required=True)
    p.add_argument("--native-dirs", nargs="*", type=Path, default=[])
    p.add_argument("--kat-dirs", nargs="*", type=Path, default=[])
    p.add_argument("--current-kat-dirs", nargs="*", type=Path, default=[])
    p.add_argument("--local-kat-receipts", nargs="*", type=Path, default=[],
                   help="Completed local KATs with independently frozen expected outputs")
    p.add_argument("--control-dirs", nargs="*", type=Path, default=[])
    p.add_argument("--info-runner", type=Path,
                   help="Read authoritative instance labels from current module APIs")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    inventory = json.loads(a.inventory.read_text())
    builds = {}
    build_api_evidence = {}
    architectures = set()
    for path in a.build_reports:
        report = json.loads(path.read_text())
        if report["source_commit"] != inventory["harness_commit"]:
            p.error("build report source pin differs from inventory")
        architectures.add(report["architecture"])
        for row in report["candidates"]:
            builds[(report["architecture"], row["id"])] = row
            build_api_evidence[(report["architecture"], row["id"])] = report.get("api_identity_evidence")

    expected = {}
    for (arch, identity), row in builds.items():
        for module in row["libraries"]:
            path = Path(module)
            expected[(arch, identity, path.stem)] = {
                "architecture": arch, "module": module,
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None}
            if build_api_evidence[(arch, identity)]:
                label = row.get("api_instances", {}).get(path.name)
                if not label:
                    p.error("composed build lacks a verified API label")
                expected[(arch, identity, path.stem)]["api_instance"] = label
    if a.info_runner:
        for (arch, identity, instance), row in expected.items():
            if row["sha256"] is None:
                continue
            output = subprocess.check_output(
                [str(a.info_runner), "info", row["module"]], text=True).split()
            if len(output) < 3 or output[:2] != ["INFO", identity]:
                p.error("current module API identity differs from build manifest")
            row["api_instance"] = output[2]

    def evidence(dirs, current=False, mode="native"):
        rows = {}
        for directory in dirs:
            if current:
                # A completed summary excludes logs still being written by a batch.
                summary = directory / f"{mode}.json" if directory.is_dir() else directory
                if not summary.is_file():
                    p.error(f"completed {mode} summary required: {summary}")
                document = json.loads(summary.read_text())
                if document.get("source_commit") != inventory["harness_commit"]:
                    p.error(f"{mode} source pin differs from inventory: {summary}")
                if document.get("mode") != mode:
                    p.error(f"summary mode differs from requested evidence: {summary}")
                for record in document["results"]:
                    instance = Path(record["module"]).stem
                    key = document.get("architecture"), record["id"], instance
                    target = expected.get(key)
                    valid = (target and target["sha256"] is not None
                             and record.get("module_sha256") == target["sha256"]
                             and document.get("architecture") == target["architecture"])
                    lines = [s for s in record.get("results", []) if s.startswith("RESULT ")]
                    status = lines[-1].split()[3] if lines and len(lines[-1].split()) >= 4 else "PROCESSFAIL"
                    if lines:
                        words = lines[-1].split()
                        expected_label = record.get("expected_result_label", instance.removeprefix("lib"))
                        if mode == "kat" and "expected_result_label" not in record:
                            # Older receipts predate the explicit label field.
                            # Their archived dry-run recipe retains the author
                            # label, which may differ from the module filename.
                            recipe = Path(record["log"]).with_name(
                                Path(record["log"]).name.replace(".kat.log", ".recipe.log"))
                            if recipe.is_file():
                                commands = [s for s in recipe.read_text().splitlines()
                                            if s.startswith("../bin/ngcc_kat ")]
                                if len(commands) == 1:
                                    args = shlex.split(commands[0].split(" > ", 1)[0])
                                    if "--label" in args:
                                        expected_label = args[args.index("--label") + 1]
                        labels = {expected_label.removeprefix("lib")}
                        if target and target.get("api_instance"):
                            api_label = target["api_instance"].removeprefix("lib")
                            labels = labels | {api_label} if mode == "kat" else {api_label}
                        if (len(lines) != 1 or len(words) < 4 or words[1] != record["id"]
                                or words[2].removeprefix("lib") not in labels):
                            status = "EVIDENCEFAIL"
                    if mode == "kat":
                        module_source = Path(record["module"]).resolve().parents[2]
                        harness = module_source / "bin/ngcc_kat"
                        manifest = module_source / record["id"] / "kat.sha256"
                        if (not record.get("evidence_intact") or
                                not harness.is_file() or not manifest.is_file() or
                                record.get("harness_sha256") != hashlib.sha256(harness.read_bytes()).hexdigest() or
                                record.get("manifest_sha256") != hashlib.sha256(manifest.read_bytes()).hexdigest()):
                            status = "EVIDENCEFAIL"
                    if status == "PASS" and record["exit"] != 0:
                        status = "PROCESSFAIL"
                    row = {"instance": instance, "status": status if valid else "STALE",
                           "architecture": document.get("architecture"),
                           "detail": lines[-1] if lines else f"exit={record['exit']}",
                           "log": record["log"], "module_sha256": record.get("module_sha256"),
                           "module_hash_verified": bool(valid)}
                    # A stale later batch must not replace matching evidence.
                    if valid or key not in rows or not rows[key].get("module_hash_verified"):
                        rows[key] = row
                continue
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
        for key, row in rows.items():
            identity = key[1] if current else key[0]
            grouped[identity].append(row)
        return grouped

    native, kat = evidence(a.native_dirs, current=True), evidence(a.kat_dirs)
    current_kat = evidence(a.current_kat_dirs, current=True, mode="kat")
    controls = evidence(a.control_dirs, current=True, mode="controls")
    for path in a.local_kat_receipts:
        local = json.loads(path.read_text())
        records = local.get("results", [])
        if (local.get("status") != "PASS" or local.get("published_vector") is not False or
                local.get("parameters") != 4 or len(records) != 4 or
                local.get("record_count_per_parameter") != 1 or
                len({row["instance"] for row in records}) != 4):
            p.error("local KAT receipt must cover four unique completed experimental profiles")
        package = Path(records[0]["module"]).parents[2]
        manifest_path = package / "modules.json"
        manifest = json.loads(manifest_path.read_text())
        if (hashlib.sha256(manifest_path.read_bytes()).hexdigest() != local["manifest_sha256"] or
                manifest["source_commit"] != inventory["harness_commit"]):
            p.error("local KAT package provenance changed")
        for record in records:
            module = Path(record["module"])
            oracle_path = Path(record["oracle_receipt"])
            oracle = json.loads(oracle_path.read_text())
            key = manifest["architecture"], record["id"], module.stem
            target = expected.get(key)
            if (record["kind"] != "pqforge-local-kat-independent-openssl-expansion" or
                    record["status"] != "PASS" or record["records"] != 1 or
                    record["instance"] != module.stem.removeprefix("lib") or
                    record["expected_pk_signature_sha256"] != record["actual_pk_signature_sha256"] or
                    hashlib.sha256(module.read_bytes()).hexdigest() != record["module_sha256"] or
                    hashlib.sha256(oracle_path.read_bytes()).hexdigest() != record["oracle_receipt_sha256"] or
                    oracle["status"] != "PASS" or oracle["deterministic_cross_check"] != "PASS" or
                    oracle["module_sha256"] != record["module_sha256"] or
                    {r["mode"] for r in oracle["records"]} != {"asan", "openssl"} or
                    any(r["exit"] or r["golden"].split()[1] != record["expected_pk_signature_sha256"]
                        for r in oracle["records"]) or
                    any(hashlib.sha256(Path(name).read_bytes()).hexdigest() != digest
                        for r in oracle["records"] for name, digest in r["source_sha256"].items()) or
                    not target or target["sha256"] != record["module_sha256"]):
                p.error("local KAT has stale module, oracle or expected-output evidence")
            current_kat[record["id"]] = [
                row for row in current_kat[record["id"]]
                if (row["architecture"], row["instance"]) != (key[0], key[2])]
            current_kat[record["id"]].append({
                "instance": module.stem, "status": "PASS", "architecture": key[0],
                "detail": f"RESULT {record['id']} {record['instance']} PASS local-kat records=1",
                "log": str(path), "module_sha256": record["module_sha256"],
                "module_hash_verified": True, "evidence_kind": record["kind"],
                "records": 1, "oracle_receipt": str(oracle_path)})
    for collection in (native, current_kat, controls):
        for (arch, identity, instance), module in expected.items():
            if not any(r["instance"] == instance and r["architecture"] == arch for r in collection[identity]):
                collection[identity].append({"instance": instance, "status": "UNTESTED",
                                             "architecture": arch,
                                             "module_hash_verified": False, "module": module["module"]})
    candidates = []
    for row in inventory["candidates"]:
        identity = row["id"]
        platform_builds = {arch: builds[(arch, identity)] for arch in architectures
                           if (arch, identity) in builds}
        module_count = sum(len(b["libraries"]) for b in platform_builds.values())
        nr, kr, ckr, cr = native[identity], kat[identity], current_kat[identity], controls[identity]
        def all_pass(results):
            return (bool(results) and len(results) == module_count
                    and all(r["status"] == "PASS" and r["module_hash_verified"] for r in results))
        candidates.append({"id": identity, "name": row["name"], "type": row["type"],
                           "included": row["included"], "compiled_modules": module_count,
                           "builds_by_architecture": {
                               arch: {"compiled_modules": len(b["libraries"]), "build_exit": b["build_exit"]}
                               for arch, b in sorted(platform_builds.items())},
                           "native_candidate_pass": any(r["status"] == "PASS" for r in nr),
                           "native_all_parameters_pass": all_pass(nr),
                           "current_kat_all_parameters_pass": all_pass(ckr),
                           "controls_all_parameters_pass": all_pass(cr),
                           "native_parameter_results": nr, "kat_parameter_results": kr,
                           "current_kat_parameter_results": ckr, "control_parameter_results": cr})
    included = [r for r in candidates if r["included"]]
    summary = {"included_candidates": len(included),
               "candidates_with_modules": sum(r["compiled_modules"] > 0 for r in included),
               "candidates_with_native_pass": sum(r["native_candidate_pass"] for r in included),
               "candidates_with_all_native_parameters_pass": sum(r["native_all_parameters_pass"] for r in included),
               "native_parameter_statuses": dict(collections.Counter(r["status"] for rows in native.values() for r in rows)),
               "current_kat_parameter_statuses": dict(collections.Counter(r["status"] for rows in current_kat.values() for r in rows)),
               "control_parameter_statuses": dict(collections.Counter(r["status"] for rows in controls.values() for r in rows)),
               "kat_parameter_statuses": dict(collections.Counter(r["status"] for rows in kat.values() for r in rows))}
    document = {"schema": 2, "as_of": inventory["as_of"], "architectures": sorted(architectures),
                "source_commit": inventory["harness_commit"],
                "scope": "Current native, KAT and control evidence requires matching module hashes and completed batches. Candidate completion requires all compiled parameters. Legacy KAT logs remain historical comparisons without binary-hash attribution.",
                "summary": summary, "candidates": candidates}
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.with_suffix(".json").write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n")
    lines = ["id\ttype\tname\tincluded\tcompiled_modules\tnative_pass_parameters\tnative_other_parameters\tkat_pass_parameters\tkat_other_parameters\tcurrent_kat_pass_parameters\tcurrent_kat_other_parameters\tcontrol_pass_parameters\tcontrol_other_parameters"]
    for r in candidates:
        nr, kr = r["native_parameter_results"], r["kat_parameter_results"]
        fields = [r["id"], r["type"], r["name"], str(r["included"]), str(r["compiled_modules"]),
                  str(sum(x["status"] == "PASS" for x in nr)), str(sum(x["status"] != "PASS" for x in nr)),
                  str(sum(x["status"] == "PASS" for x in kr)), str(sum(x["status"] != "PASS" for x in kr))]
        for collection in (r["current_kat_parameter_results"], r["control_parameter_results"]):
            fields.extend([str(sum(x["status"] == "PASS" for x in collection)),
                           str(sum(x["status"] != "PASS" for x in collection))])
        lines.append("\t".join(fields))
    a.output.with_suffix(".tsv").write_text("\n".join(lines) + "\n")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
