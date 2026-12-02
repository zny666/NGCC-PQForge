#!/usr/bin/env python3
"""Align GreatWall reference builds and vectors with the pinned SM3 release."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from check_ngcc_signature_vectors import records
from refresh_ngcc_author_kats import canonical


COMMIT = "4732e167cb219eeba9d8852a6a67840f28f3a28e"
PROFILES = {f"GreatWall{n}{v}" for n in (128, 192, 256, 512) for v in ("f", "s")}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--author-repository", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh repair receipt directory")
    author = a.author_repository.resolve()
    if subprocess.check_output(
            ["git", "-C", str(author), "rev-parse", "HEAD"], text=True).strip() != COMMIT:
        p.error("author repository differs from the pinned release")

    def committed(path):
        return subprocess.check_output(
            ["git", "-C", str(author), "show", f"{COMMIT}:{path}"])

    root = a.source.resolve()
    candidate = root / "sign-13"
    pending = {}
    author_paths = {}
    paths = subprocess.check_output(
        ["git", "-C", str(author), "ls-tree", "-r", "--name-only", COMMIT],
        text=True).splitlines()
    for name in paths:
        path = Path(name)
        if (len(path.parts) < 4 or path.parts[:2] !=
                ("Implementation", "Reference_Implementation") or
                path.parts[2] not in PROFILES or path.suffix not in (".c", ".h")):
            continue
        target = candidate / "Implementations" / Path(*path.parts[1:])
        data = committed(name)
        if not target.exists() or target.read_bytes() != data:
            pending[target] = data
            author_paths[target] = name

    makefile = candidate / "Makefile"
    text = makefile.read_text()
    old = "           randomness_randombytes.c small_vole.c"
    if text.count(old) != 1 or text.count("SRCS_$(1) := $(GW_SRCS) greatwall-$(2)-matrix.c") != 1:
        raise ValueError("unexpected uniform GreatWall recipe")
    text = text.replace(old, "           randomness_kat_fixed.c auxfunc.c small_vole.c")
    text = text.replace("SRCS_$(1) := $(GW_SRCS) greatwall-$(2)-matrix.c",
                        "SRCS_$(1) := $(GW_SRCS) greatwall-$(2)-matrix.c\n"
                        "DEFS_$(1) := -DGREATWALL_HASH_BACKEND_SM3")
    pending[makefile] = text.encode()

    manifest = candidate / "kat.sha256"
    entries = [line.split(maxsplit=2) for line in manifest.read_text().splitlines()]
    if {Path(row[2]).parts[0] for row in entries} != PROFILES or len(entries) != 8:
        raise ValueError("expected exactly eight GreatWall manifest parameters")
    vectors = []
    for entry in entries:
        profile = Path(entry[2]).parts[0]
        name = f"Test_Vectors/KAT_SIG_{profile}.txt"
        data = committed(name)
        # Parse only to check completeness; keep all vector material out of stdout.
        temporary = a.output.parent / f".{a.output.name}.{profile}.vector"
        try:
            temporary.write_bytes(data)
            if len(records(temporary)) != 10:
                raise ValueError("published vector must contain ten complete records")
        finally:
            temporary.unlink(missing_ok=True)
        old_hash = entry[0]
        entry[0] = canonical(data.decode(), entry[1])
        target = candidate / name
        pending[target] = data
        author_paths[target] = name
        vectors.append({"instance": profile, "old": old_hash, "new": entry[0],
                        "author_vector_sha256": digest(data), "author_path": name})
    pending[manifest] = ("\n".join(" ".join(row) for row in entries) + "\n").encode()
    changes = []
    a.output.mkdir(parents=True)
    for target, data in pending.items():
        relative = target.relative_to(root)
        before = target.read_bytes() if target.exists() else None
        if before is not None:
            backup = a.output / "before" / relative
            backup.parent.mkdir(parents=True, exist_ok=True)
            backup.write_bytes(before)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        changes.append({"path": str(relative),
                        "before_sha256": digest(before) if before is not None else None,
                        "after_sha256": digest(data),
                        "author_path": author_paths.get(target)})
    (a.output / "ledger.json").write_text(json.dumps({
        "author_commit": COMMIT, "hash_backend": "author-default-sm3",
        "published_vectors": True, "vectors": vectors, "changes": changes,
    }, indent=2) + "\n")
    print(f"Aligned eight GreatWall SM3 profiles; recorded {len(changes)} file changes")


if __name__ == "__main__":
    main()
