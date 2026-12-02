#!/usr/bin/env python3
"""Overlay the pinned SHUTTLE scalar release and its generated header inputs."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--repository", type=Path, required=True)
    p.add_argument("--commit", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if (a.output / "ledger.json").exists():
        p.error("use a new output directory to preserve the prior source ledger")
    commit = subprocess.check_output(["git", "-C", str(a.repository), "rev-parse", "HEAD"], text=True).strip()
    if commit != a.commit:
        p.error("author repository pin mismatch")
    base = a.source / "sign-23/Implementation codes and test vectors/Shuttle 算法实现源代码及测试向量/Implementations/Reference_Implementation"
    ref = a.repository / "ref"
    changes, pending = [], []
    for level in (128, 256, 512):
        directory = base / f"SHUTTLE-{level}"
        if not directory.is_dir():
            p.error("missing SHUTTLE parameter directory")
        inputs = [(path, path.relative_to(ref)) for path in ref.rglob("*")
                  if path.is_file() and path.suffix in (".c", ".h")
                  and "test" not in path.relative_to(ref).parts]
        inputs += [(path, Path(path.name)) for path in (a.repository / "tools").glob("*.h")]
        for src, relative in inputs:
            dest = directory / relative
            before = dest.read_bytes() if dest.exists() else b""
            after = src.read_bytes()
            if before == after:
                continue
            name = dest.relative_to(a.source)
            backup = a.output / "before" / name
            if backup.exists():
                p.error("use a new output directory")
            pending.append((dest, backup, before, after))
            changes.append({"path": str(name), "reason": "Pinned scalar author release",
                            "source_commit": commit,
                            "before_sha256": hashlib.sha256(before).hexdigest(),
                            "after_sha256": hashlib.sha256(after).hexdigest()})
    for dest, backup, before, after in pending:
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(after)
    a.output.mkdir(parents=True, exist_ok=True)
    (a.output / "ledger.json").write_text(json.dumps({"schema": 1, "source_commit": commit,
                                                     "changes": changes}, indent=2) + "\n")
    print(f"Updated {len(changes)} SHUTTLE scalar source/header files")


if __name__ == "__main__":
    main()
