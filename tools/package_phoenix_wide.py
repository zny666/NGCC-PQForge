#!/usr/bin/env python3
"""Append four independently validated experimental instances to a core package."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(trial, runner):
    build = json.loads((trial / "build.json").read_text())
    if not build.get("experimental") or len(build["candidates"]) != 1:
        raise ValueError("expected independent experimental build")
    candidate = build["candidates"][0]
    if candidate["id"] != "sign-19" or candidate["build_exit"]:
        raise ValueError("experimental build failed or identity differs")
    modules = {Path(path).name: Path(path).resolve() for path in candidate["libraries"]}
    expected = {f"libPhoenix-SM3-{level}-PQForge-Wide-v1.so"
                for level in ("384f", "384s", "512f", "512s")}
    if set(modules) != expected or len(candidate["libraries"]) != 4:
        raise ValueError("four unique independent instances required")
    hashes = {name: sha(path) for name, path in modules.items()}
    evidence = {}
    for mode in ("native", "controls"):
        file = trial / mode / f"{mode}.json"
        document = json.loads(file.read_text())
        if any(document.get(k) != build.get(k) for k in ("source_commit", "architecture")):
            raise ValueError("mode provenance mismatch")
        rows = document["results"]
        if document["mode"] != mode or len(rows) != 4:
            raise ValueError("mode must cover four parameters")
        names = [Path(row["module"]).name for row in rows]
        if set(names) != expected or len(names) != len(set(names)):
            raise ValueError("mode parameter identity mismatch")
        for row in rows:
            name = Path(row["module"]).name
            label = name.removeprefix("lib").removesuffix(".so")
            if (Path(row["module"]).resolve() != modules[name] or row["exit"] or
                    row.get("evidence_error") or row["module_sha256"] != hashes[name] or
                    not row["results"] or any(
                        line.split()[:4] != ["RESULT", "sign-19", label, "PASS"]
                        for line in row["results"])):
                raise ValueError(f"{mode}: incomplete or stale parameter evidence")
        evidence[mode] = sha(file)
    primitives = json.loads((trial / "primitives.json").read_text())
    if primitives["status"] != "PASS" or len(primitives["modules"]) != 4:
        raise ValueError("primitive oracle evidence incomplete")
    if {row["module"] for row in primitives["modules"]} != expected:
        raise ValueError("primitive oracle instances differ")
    for row in primitives["modules"]:
        if (row["sha256"] != hashes[row["module"]] or row["status"] != "PASS" or
                row["output_canaries"] != "PASS" or row["oracle_matches"] !=
                {"expand": 3, "mgf": 104, "prf": 1, "thash": 4,
                 "thash_fin": 4, "hmac": 13}):
            raise ValueError("primitive oracle checks are incomplete")
    evidence["primitives"] = sha(trial / "primitives.json")
    for level in ("384f", "384s", "512f", "512s"):
        file = trial / f"memory-{level}/memory.json"
        memory = json.loads(file.read_text())
        name = f"libPhoenix-SM3-{level}-PQForge-Wide-v1.so"
        if (memory["status"] != "PASS" or memory["deterministic_cross_check"] != "PASS" or
                memory["module_sha256"] != hashes[name] or len(memory["records"]) != 2 or
                {row["mode"] for row in memory["records"]} != {"asan", "openssl"} or
                any(row["exit"] for row in memory["records"]) or
                len({row["golden"] for row in memory["records"]}) != 1):
            raise ValueError("memory and independent deterministic evidence incomplete")
        for row in memory["records"]:
            if any(sha(Path(path)) != digest for path, digest in row["source_sha256"].items()):
                raise ValueError("memory check source inputs changed")
        evidence[f"memory-{level}"] = sha(file)
        info = subprocess.check_output([str(runner), "info", str(modules[name])], text=True).split()
        if info[:3] != ["INFO", "sign-19", name.removeprefix("lib").removesuffix(".so")]:
            raise ValueError("experimental module API identity mismatch")
    return build, modules, hashes, evidence


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--base-package", type=Path, required=True)
    p.add_argument("--runner", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh package path")
    build, modules, hashes, evidence = validate(a.trial.resolve(), a.runner.resolve())
    base = json.loads((a.base_package / "modules.json").read_text())
    if any(base.get(k) != build.get(k) for k in ("source_commit", "architecture")):
        raise ValueError("core package provenance differs")
    if any("PQForge-Wide" in row["path"] for row in base["modules"]):
        raise ValueError("base package already contains experimental instances")
    for row in base["modules"]:
        if sha(a.base_package / row["path"]) != row["sha256"]:
            raise ValueError("base package hash mismatch")
    guarded = {f"libPhoenix-SM3-{level}.so" for level in ("384f", "384s", "512f", "512s")}
    found = set()
    for row in base["modules"]:
        name = Path(row["path"]).name
        if row["id"] == "sign-19" and name in guarded:
            library = ctypes.CDLL(str((a.base_package / row["path"]).resolve()))
            library.sig_keygen.argtypes = [ctypes.c_void_p] * 4
            library.sig_sign.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong,
                                         ctypes.c_void_p, ctypes.c_ulonglong,
                                         ctypes.c_void_p, ctypes.c_void_p]
            library.sig_verify.argtypes = [ctypes.c_void_p, ctypes.c_ulonglong,
                                           ctypes.c_void_p, ctypes.c_ulonglong,
                                           ctypes.c_void_p, ctypes.c_ulonglong]
            if (library.sig_keygen(None, None, None, None) != -4 or
                    library.sig_sign(None, 0, None, 0, None, None) != -4 or
                    library.sig_verify(None, 0, None, 0, None, 0) != -4):
                raise ValueError("official wide APIs must retain their explicit guard")
            row.update(status="unsupported", api_guard_status="PASS",
                       reason="official SM3 wide-output instantiation remains unspecified")
            found.add(name)
    if found != guarded:
        raise ValueError("base must retain all four guarded official instances")
    shutil.copytree(a.base_package, a.output)
    for name, path in modules.items():
        relative = Path("sign-19/lib") / name
        shutil.copy2(path, a.output / relative)
        if sha(a.output / relative) != hashes[name]:
            raise ValueError("module bytes changed during packaging")
        base["modules"].append({"id": "sign-19", "path": str(relative), "sha256": hashes[name],
                                "status": "experimental", "security_level": None,
                                "original_kat_status": "not-applicable-independent-instance",
                                "experimental_validation": evidence})
    base.update(official_module_count=len(base["modules"]) - 4, experimental_module_count=4,
                unsupported_official_module_count=4)
    (a.output / "modules.json").write_text(json.dumps(base, indent=2) + "\n")
    (a.output / "phoenix-wide-validation.json").write_text(json.dumps({
        "status": "PASS", "experimental": True, "security_claim": build["security_claim"],
        "build_sha256": sha(a.trial / "build.json"), "evidence": evidence,
        "modules": hashes}, indent=2) + "\n")
    print(f"Packaged {base['official_module_count']} official and four experimental modules")


if __name__ == "__main__":
    main()
