#!/usr/bin/env python3
"""Restore eight high-profile CEDRUS files from the pinned author revision."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


AUTHOR_COMMIT = "81e737ebee3985c19ea052a6f958d536fd6d44ca"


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
    for profile in ("384f", "384s", "512f", "512s"):
        prefix = Path(f"Reference_Implementation/CEDRUSC-{profile}")
        for filename in ("hash_sm3.c", f"params/params-cedrusc-sm3-{profile}.h"):
            relative = prefix / filename
            # Read committed bytes, rather than trusting the working tree.
            after = subprocess.check_output(
                ["git", "-C", str(author), "show", f"{AUTHOR_COMMIT}:{relative}"])
            target = root / "sign-03/Implementations" / relative
            before = target.read_bytes()
            backup = a.output / "before" / target.relative_to(root)
            if backup.exists() or before == after:
                p.error(f"fresh changed repair required: {target}")
            backup.parent.mkdir(parents=True, exist_ok=True)
            backup.write_bytes(before)
            target.write_bytes(after)
            changes.append({
                "path": str(target.relative_to(root)),
                "reason": "Use the author's corrected tree-index width and parenthesized bottom height",
                "before_sha256": hashlib.sha256(before).hexdigest(),
                "after_sha256": hashlib.sha256(after).hexdigest(),
                "author_path": str(relative),
                "author_commit": AUTHOR_COMMIT,
            })
    (a.output / "ledger.json").write_text(json.dumps({
        "author_commit": AUTHOR_COMMIT, "changes": changes,
        "kat_expectations_modified": False,
    }, indent=2) + "\n")
    print(f"Restored {len(changes)} pinned CEDRUS author files")


if __name__ == "__main__":
    main()
