#!/usr/bin/env python3
"""Enforce the per-algorithm size limit for published optimization evidence."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 100_000


def check(root=ROOT):
    directories = []
    errors = []
    for evidence in sorted((root / "benchmarks").glob("ngcc-opt-*/evidence")):
        if evidence.is_symlink() or not evidence.is_dir():
            errors.append(f"{evidence}: evidence root must be a directory")
            continue
        for algorithm in sorted(evidence.iterdir()):
            if algorithm.is_symlink() or not algorithm.is_dir():
                errors.append(f"{algorithm}: put evidence in an algorithm directory")
                continue
            total = 0
            for member in algorithm.rglob("*"):
                if member.is_symlink():
                    errors.append(f"{member}: evidence must not contain symbolic links")
                elif member.is_file():
                    total += member.stat().st_size
            directories.append((algorithm, total))
            if total > MAX_BYTES:
                errors.append(f"{algorithm}: {total} bytes exceeds {MAX_BYTES} bytes")
    if errors:
        raise ValueError("\n".join(errors))
    return directories


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        directories = check(args.root)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    print(f"Evidence size check passed: {len(directories)} algorithm directories, "
          f"limit {MAX_BYTES} bytes (100 KB) each")


if __name__ == "__main__":
    main()
