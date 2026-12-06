#!/usr/bin/env python3
"""Verify a bundled source snapshot or read the pin of an external checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def integrated_source_paths(root):
    """Inputs covering candidate adapters, arithmetic, and architecture kernels."""
    root = Path(root)
    paths = []
    for snapshot in ("ngcc", "ngcc-opt-x86_64", "ngcc-opt-aarch64", "ngcc-opt-rva23"):
        directory = root / "vendor" / snapshot
        receipt = directory / "upstream.json"
        if receipt.is_file():
            paths.append(receipt)
        candidates = [directory / identity for identity in ("kem-20", "kem-35")] if snapshot == "ngcc" else [directory]
        for candidate in candidates:
            paths.extend(p for p in candidate.rglob("*")
                         if p.is_file() and p.suffix in (".c", ".h", ".S", ".s", ".inc"))
    return sorted(set(paths))


def source_commit(source, expected=None):
    source = Path(source).resolve()
    receipt = source / "upstream.json"
    if receipt.is_file():
        document = json.loads(receipt.read_text())
        commit = document["source_commit"]
        files = document.get("files")
        if not isinstance(files, dict) or not files:
            raise ValueError("source snapshot has no file integrity manifest")
        for relative, digest in files.items():
            path = source / relative
            if (Path(relative).is_absolute() or ".." in Path(relative).parts or
                    not path.resolve().is_relative_to(source) or not path.is_file() or
                    hashlib.sha256(path.read_bytes()).hexdigest() != digest):
                raise ValueError("bundled source changed or is missing: " + relative)
    else:
        commit = subprocess.check_output(
            ["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip()
    if expected and commit != expected:
        raise ValueError("source commit differs from expected upstream pin")
    return commit


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--expected-commit", required=True)
    a = p.parse_args()
    print(source_commit(a.source, a.expected_commit))


if __name__ == "__main__":
    main()
