#!/usr/bin/env python3
"""Package locally built retained candidate modules without distributing sources."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path


def repair_validations(report):
    """Bind completed repair receipts to the exact bytes selected for packaging."""
    expected = {(row["id"], Path(path).name): Path(path)
                for row in report["candidates"] for path in row["libraries"]}
    validated = {}
    if report.get("repair_evidence") and len(expected) != sum(
            len(row["libraries"]) for row in report["candidates"]):
        raise ValueError("repair overlay parameters must be unique")
    for evidence in report.get("repair_evidence", []):
        trial = Path(evidence["trial"])
        for name, field in (("build.json", "build_sha256"),
                            ("validation-complete.json", "receipt_sha256")):
            data = (trial / name).read_bytes()
            if hashlib.sha256(data).hexdigest() != evidence[field]:
                raise ValueError(f"repair evidence changed: {trial / name}")
            if name == "validation-complete.json":
                if json.loads(data) != evidence["validation"]:
                    raise ValueError("repair receipt content differs from overlay")
            else:
                build = json.loads(data)
                if any(build.get(key) != report.get(key) for key in
                       ("source_commit", "architecture", "cflags", "cxxflags")):
                    raise ValueError("repair trial provenance differs from overlay")
        receipt = evidence["validation"]
        count = receipt["expected_parameters"]
        built = {(row["id"], Path(path).name): Path(path).resolve()
                 for row in build["candidates"] for path in row["libraries"]}
        receipt_keys = [(module["id"], module["file"])
                        for module in receipt["modules"]]
        if (receipt["status"] != "PASS" or count < 1 or
                not receipt.get("module_evidence_verified") or
                receipt["mode_counts"] != dict.fromkeys(("native", "controls", "kat"), count) or
                len(receipt["modules"]) != count or
                len(built) != sum(len(row["libraries"]) for row in build["candidates"]) or
                len(receipt_keys) != len(set(receipt_keys)) or
                set(receipt_keys) != set(built) or
                any(row.get("build_exit", 0) for row in build["candidates"])):
            raise ValueError("repair receipt must cover all parameters in all three modes")
        for module in receipt["modules"]:
            key = (module["id"], module["file"])
            if key not in expected or key in validated:
                raise ValueError("unexpected or duplicate repaired parameter")
            if expected[key].resolve() != built[key]:
                raise ValueError("repair overlay module path differs from trial build")
            digest = hashlib.sha256(expected[key].read_bytes()).hexdigest()
            if digest != module["sha256"]:
                raise ValueError("repaired module differs from validated bytes")
            validated[key] = {
                "module_sha256": digest,
                "receipt_sha256": evidence["receipt_sha256"],
                "build_sha256": evidence["build_sha256"],
                "mode_counts": receipt["mode_counts"],
                "expected_parameters": count,
            }
    if report.get("repair_evidence") and set(validated) != set(expected):
        raise ValueError("repair overlay contains parameters without validated receipts")
    return validated


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-reports", nargs="+", type=Path, required=True)
    p.add_argument("--parameter-reports", nargs="*", type=Path, default=[],
                   help="Merge verified parameter subsets while retaining other candidate modules")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--base-package", type=Path, help="Merge replacements into an existing architecture package")
    p.add_argument("--review", type=Path, help="Include source-revision and exact native-test evidence")
    p.add_argument("--inventory", type=Path, default=Path(__file__).resolve().parents[1] / "metadata/ngcc/candidates.json")
    a = p.parse_args()
    inventory = json.loads(a.inventory.read_text())
    included = {r["id"] for r in inventory["candidates"] if r["included"]}
    rows = {}
    architectures = set()
    validations = {}
    if a.base_package:
        base = json.loads((a.base_package / "modules.json").read_text())
        if base["source_commit"] != inventory["harness_commit"]:
            p.error("base package source pin mismatch")
        architectures.add(base["architecture"])
        for module in base["modules"]:
            path = a.base_package / module["path"]
            if hashlib.sha256(path.read_bytes()).hexdigest() != module["sha256"]:
                p.error(f"base module hash mismatch: {path}")
            rows.setdefault(module["id"], {"libraries": []})["libraries"].append(str(path))
            if "repair_validation" in module:
                if module["repair_validation"]["module_sha256"] != module["sha256"]:
                    p.error("base repair validation hash mismatch")
                validations[(module["id"], path.name)] = module["repair_validation"]
    for path in a.build_reports:
        report = json.loads(path.read_text())
        if report["source_commit"] != inventory["harness_commit"]:
            p.error("source pin mismatch")
        architectures.add(report["architecture"])
        current_validations = repair_validations(report)
        for row in report["candidates"]:
            validations = {key: value for key, value in validations.items()
                           if key[0] != row["id"]}
            rows[row["id"]] = row
        validations.update(current_validations)
    for path in a.parameter_reports:
        report = json.loads(path.read_text())
        if report["source_commit"] != inventory["harness_commit"]:
            p.error("parameter repair source pin mismatch")
        if not report.get("repair_evidence"):
            p.error("parameter subsets require completed repair receipts")
        architectures.add(report["architecture"])
        current_validations = repair_validations(report)
        for row in report["candidates"]:
            identity = row["id"]
            if identity not in rows:
                p.error("parameter replacement requires an existing candidate")
            previous = {Path(module).name: module for module in rows[identity]["libraries"]}
            names = [Path(module).name for module in row["libraries"]]
            if len(names) != len(set(names)) or not set(names) <= previous.keys():
                p.error("parameter replacement must select unique existing modules")
            previous.update((Path(module).name, module) for module in row["libraries"])
            rows[identity] = {**rows[identity], "libraries": [previous[name] for name in sorted(previous)]}
            for name in names:
                validations.pop((identity, name), None)
        validations.update(current_validations)
    if len(architectures) != 1:
        p.error("one package must contain one architecture")
    modules = []
    reviewed = {}
    if a.review:
        review = json.loads(a.review.read_text())
        reviewed = {m["sha256"]: m for r in review["candidates"] for m in r["modules"]}
    for identity, row in sorted(rows.items()):
        if identity not in included:
            continue
        for source in row["libraries"]:
            source = Path(source)
            dest = a.output / identity / "lib" / source.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, dest)
            digest = hashlib.sha256(dest.read_bytes()).hexdigest()
            entry = {"id": identity, "path": str(dest.relative_to(a.output)), "sha256": digest}
            validation = validations.get((identity, source.name))
            if validation:
                if digest != validation["module_sha256"]:
                    raise ValueError("module bytes changed during packaging")
                entry["repair_validation"] = validation
            if digest in reviewed:
                entry["forum_native_status"] = reviewed[digest]["native_status"]
            modules.append(entry)
    a.output.mkdir(parents=True, exist_ok=True)
    manifest = {"schema": 1, "architecture": next(iter(architectures)),
                "source_commit": inventory["harness_commit"], "as_of": inventory["as_of"],
                "modules": modules}
    if a.review:
        shutil.copy2(a.review, a.output / "forum-review.json")
        manifest["forum_review_sha256"] = hashlib.sha256(a.review.read_bytes()).hexdigest()
    (a.output / "modules.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Packaged {len(modules)} modules from {len({r['id'] for r in modules})} candidates into {a.output}")


if __name__ == "__main__":
    main()
