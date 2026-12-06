#!/usr/bin/env python3
"""Require current three-mode evidence for every supported integrated module."""
import argparse
import hashlib
import json
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(package, verification, integration):
    manifest = json.loads((package / "modules.json").read_text())
    if (integration["manifest_sha256"] != sha(package / "modules.json") or
            integration["hash_checks"] != 589 or integration["framework_load_checks"] != 589 or
            integration["complete_three_mode_repair_count"] != 123 or
            manifest["official_module_count"] != 585 or manifest["experimental_module_count"] != 4):
        raise ValueError("final package lacks the complete expected integration evidence")
    modules = {(row["id"], Path(row["path"]).stem): row for row in manifest["modules"]}
    if len(modules) != 589 or len({key[0] for key in modules}) != 119:
        raise ValueError("package must contain all 119 candidates and 589 unique modules")
    guarded = {("sign-19", f"libPhoenix-SM3-{level}")
               for level in ("384f", "384s", "512f", "512s")}
    if {key for key, row in modules.items() if row.get("status") == "unsupported"} != guarded:
        raise ValueError("only the four explicitly guarded official profiles may be unsupported")
    for row in modules.values():
        if sha(package / row["path"]) != row["sha256"]:
            raise ValueError("packaged bytes differ from the manifest")
    modes = {}
    for field in ("native_parameter_results", "control_parameter_results",
                  "current_kat_parameter_results"):
        records = {}
        for candidate in verification["candidates"]:
            for row in candidate[field]:
                key = candidate["id"], row["instance"]
                if key in records or key not in modules:
                    raise ValueError(f"{field}: duplicate or unknown module result")
                expected = modules[key]
                if (row["architecture"] != manifest["architecture"] or
                        row.get("module_sha256") != expected["sha256"] or
                        not row.get("module_hash_verified")):
                    raise ValueError(f"{field}: stale or unbound module evidence")
                if key in guarded:
                    if expected.get("api_guard_status") != "PASS":
                        raise ValueError("original unsupported API guard lacks verification")
                    if row["status"] != ("CRYPTOFAIL" if field == "current_kat_parameter_results" else "FAIL"):
                        raise ValueError("guarded profile has an unexpected test status")
                elif row["status"] != "PASS":
                    raise ValueError(f"{field}: supported module has not passed: {key}")
                records[key] = row
        if records.keys() != modules.keys():
            raise ValueError(f"{field}: incomplete parameter coverage")
        modes[field] = {"supported_pass": len(records) - len(guarded),
                        "official_guarded": len(guarded)}
    return {"status": "PASS", "candidate_count": 119, "module_count": 589,
            "supported_modules": 585, "guarded_official_modules": 4,
            "complete_three_mode_repair_count": 123, "modes": modes,
            "scope": "All supported instances pass; four original unsupported APIs remain guarded"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--verification", type=Path, required=True)
    p.add_argument("--integration", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    result = check(a.package, json.loads(a.verification.read_text()),
                   json.loads(a.integration.read_text()))
    result.update(manifest_sha256=sha(a.package / "modules.json"),
                  verification_sha256=sha(a.verification),
                  integration_sha256=sha(a.integration))
    a.output.write_text(json.dumps(result, indent=2) + "\n")
    print("Completion PASS: all 585 supported instances pass all three modes; four official guards verified")


if __name__ == "__main__":
    main()
