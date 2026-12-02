#!/usr/bin/env python3
"""Restore Sigurd-512's global Reed-Solomon code from a pinned author commit."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


AUTHOR_COMMIT = "302eeeb566e8f653cc8ad2c7c675024e409b7c28"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--author-repository", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    root = a.source.resolve()
    author = a.author_repository.resolve()
    actual = subprocess.check_output(
        ["git", "-C", str(author), "rev-parse", "HEAD"], text=True).strip()
    if actual != AUTHOR_COMMIT:
        p.error("author repository must match the pinned revision")
    changes = []
    prefix = Path("Implementations/Reference_Implementation/Sigurd-512")
    for filename in ("sig_core.c", "rsencode.c", "rsencode.h", "SIG_AlgorithmInstance.c"):
        relative = prefix / filename
        after = subprocess.check_output(
            ["git", "-C", str(author), "show", f"{AUTHOR_COMMIT}:{relative}"])
        target = root / "sign-24" / relative
        before = target.read_bytes()
        backup = a.output / "before" / target.relative_to(root)
        if backup.exists() or before == after:
            p.error(f"fresh changed repair required: {target}")
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        target.write_bytes(after)
        changes.append({
            "path": str(target.relative_to(root)),
            "reason": "Restore the author's global RS evaluation and complete minimum-signature length check",
            "before_sha256": hashlib.sha256(before).hexdigest(),
            "after_sha256": hashlib.sha256(after).hexdigest(),
            "author_path": str(relative),
            "author_commit": AUTHOR_COMMIT,
        })
    (a.output / "ledger.json").write_text(json.dumps({
        "author_commit": AUTHOR_COMMIT, "changes": changes,
        "kat_expectations_modified": False,
    }, indent=2) + "\n")
    print(f"Restored {len(changes)} pinned Sigurd author files")


if __name__ == "__main__":
    main()
