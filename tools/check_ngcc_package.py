#!/usr/bin/env python3
"""Check every packaged hash and load selected replacement modules in isolation."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--runner", type=Path, required=True)
    p.add_argument("--only", nargs="+", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    manifest = json.loads((a.package / "modules.json").read_text())
    selected = []
    a.output.mkdir(parents=True, exist_ok=True)
    for row in manifest["modules"]:
        path = a.package / row["path"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"package hash mismatch: {row['path']}")
        if row["id"] not in a.only:
            continue
        log = a.output / f"{row['id']}.{path.stem}.log"
        with log.open("w") as f:
            result = subprocess.run([str(a.runner), "info", str(path)],
                                    stdout=f, stderr=subprocess.STDOUT)
        selected.append({"path": row["path"], "sha256": row["sha256"],
                         "load_exit": result.returncode,
                         "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest()})
    if not selected:
        raise ValueError("no replacement modules selected")
    report = {"verified_hashes": len(manifest["modules"]),
              "selected_load_checks": selected}
    (a.output / "package-check.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Package hashes: {len(manifest['modules'])} PASS; "
          f"replacement loads: {sum(r['load_exit'] == 0 for r in selected)}/{len(selected)} PASS")
    if any(row["load_exit"] != 0 for row in selected):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
