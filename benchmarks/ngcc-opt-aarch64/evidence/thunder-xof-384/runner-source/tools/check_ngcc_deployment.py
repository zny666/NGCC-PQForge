#!/usr/bin/env python3
"""Exercise the installed CLI and link a C consumer against the installed API."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from record_stage4_integration import verify_enumeration


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--prefix", type=Path, required=True)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh deployment evidence directory")
    a.output.mkdir(parents=True)
    package = a.package.resolve()
    manifest = json.loads((package / "modules.json").read_text())
    for row in manifest["modules"]:
        if sha(package / row["path"]) != row["sha256"]:
            raise ValueError("packaged module changed")
    executable = a.prefix.resolve() / "bin/pqforge"
    records = []

    def run(name, command):
        log = a.output / f"{name}.log"
        with log.open("w") as output:
            result = subprocess.run(list(map(str, command)), stdout=output, stderr=subprocess.STDOUT)
        records.append({"name": name, "command": list(map(str, command)),
                        "exit": result.returncode, "log": str(log.resolve()),
                        "log_sha256": sha(log)})
        if result.returncode:
            raise ValueError(f"deployment check failed: {log}")
        return log.read_text()

    text = run("enumeration", [executable, "ngcc", "list", package])
    verify_enumeration(text, package, manifest["modules"])
    selected = {}
    for identity in ("kem-01", "sign-29", "kex-01", "hash-11", "hash-19", "hash-31"):
        row = next(row for row in manifest["modules"] if row["id"] == identity)
        text = run(identity, [executable, "ngcc", "test", package / row["path"]])
        lines = [line.split() for line in text.splitlines() if line.startswith("RESULT ")]
        if len(lines) != 1 or lines[0][1] != identity or lines[0][3] != "PASS":
            raise ValueError("deployment test lacks a unique passing result")
        selected[identity] = {key: row[key] for key in ("path", "sha256")}
    source = Path(__file__).resolve().parents[1] / "tests/test_ngcc_api.c"
    consumer = a.output / "installed-c-consumer"
    prefix = a.prefix.resolve()
    run("compile-consumer", ["cc", source, f"-I{prefix / 'include'}",
                            f"-L{prefix / 'lib'}", "-lpqforge", "-pthread",
                            f"-Wl,-rpath,{prefix / 'lib'}", "-o", consumer])
    run("c-api-consumer", [consumer, package / selected["kem-01"]["path"]])
    (a.output / "deployment.json").write_text(json.dumps({
        "status": "PASS", "package": str(package),
        "manifest_sha256": sha(package / "modules.json"),
        "framework_load_checks": len(manifest["modules"]),
        "installed_cli_sha256": sha(executable),
        "installed_library_sha256": sha(prefix / "lib/libpqforge.dylib"),
        "consumer_source_sha256": sha(source),
        "selected_parameters": selected, "records": records,
    }, indent=2) + "\n")
    print(f"Installed CLI: {len(manifest['modules'])} loads and six flows PASS; installed C API PASS")


if __name__ == "__main__":
    main()
