#!/usr/bin/env python3
"""Copy required clean upstream inputs into a hash-verified source snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--commit", required=True)
    p.add_argument("--repository", required=True)
    p.add_argument("--include", nargs="+", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh snapshot directory")
    commit = subprocess.check_output(
        ["git", "-C", str(a.source), "rev-parse", "HEAD"], text=True).strip()
    if commit != a.commit:
        raise ValueError("upstream source pin differs")
    subprocess.run(["git", "-C", str(a.source), "diff", "--exit-code", "HEAD", "--",
                    *a.include], check=True, stdout=subprocess.DEVNULL)
    a.output.mkdir(parents=True)
    for relative in a.include:
        if Path(relative).is_absolute() or ".." in Path(relative).parts:
            raise ValueError("invalid source include path")
        source, target = a.source / relative, a.output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_dir():
            shutil.copytree(source, target, ignore=shutil.ignore_patterns(
                ".git", "__pycache__", "*.o", "*.so", "*.dylib", "*.exe", "*.pyc"))
        else:
            shutil.copy2(source, target)
    files = {str(path.relative_to(a.output)): hashlib.sha256(path.read_bytes()).hexdigest()
             for path in sorted(a.output.rglob("*")) if path.is_file()}
    (a.output / "upstream.json").write_text(json.dumps({
        "schema": 1, "repository": a.repository, "source_commit": commit,
        "kind": "pinned-upstream-source-snapshot", "files": files,
    }, indent=2) + "\n")
    print(f"Bundled {len(files)} source inputs into {a.output}")


if __name__ == "__main__":
    main()
