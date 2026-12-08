#!/usr/bin/env python3
"""Check or refresh Markdown fingerprints without changing source provenance."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def update(root=ROOT, write=False):
    root = Path(root).resolve()
    pending = []
    for manifest in sorted((root / "vendor").glob("*/upstream.json")):
        text = manifest.read_text(encoding="utf-8")
        data = json.loads(text)
        changed = False
        for relative, digest in data["files"].items():
            path = manifest.parent / relative
            if (Path(relative).is_absolute() or ".." in Path(relative).parts
                    or not path.resolve().is_relative_to(manifest.parent.resolve())
                    or not path.is_file()):
                raise ValueError(f"missing or unsafe snapshot input: {path}")
            actual = sha(path)
            if actual != digest:
                if path.suffix != ".md":
                    raise ValueError(f"non-Markdown source changed; use the source promotion flow: {path}")
                data["files"][relative] = actual
                changed = True
        if changed:
            pending.append((manifest, data))

    layout = root / "vendor/source-layout.json"
    if layout.is_file():
        data = json.loads(layout.read_text(encoding="utf-8"))
        changed = False
        for row in data["relocations"] + data["deduplicated_inputs"]:
            path = root / row["to"]
            if not path.resolve().is_relative_to(root) or not path.is_file():
                raise ValueError(f"missing or unsafe relocated input: {path}")
            actual = sha(path)
            if path.suffix != ".md":
                if actual != row["sha256"]:
                    raise ValueError(f"non-Markdown relocated input changed: {path}")
                continue
            english = path.with_name(path.stem + "-en.md")
            if not english.is_file():
                raise ValueError(f"missing English documentation: {english}")
            if row.get("english") != str(english.relative_to(root)):
                raise ValueError(f"English layout path changed: {english}")
            if actual != row["sha256"] or sha(english) != row["english_sha256"]:
                row["sha256"], row["english_sha256"] = actual, sha(english)
                changed = True
        if changed:
            pending.append((layout, data))

    # Validate every manifest before writing any. Source commit identifiers,
    # original document fingerprints and relocation origins stay unchanged.
    if write:
        for path, data in pending:
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8")
    return [str(path.relative_to(root)) for path, _ in pending]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write", action="store_true", help="Refresh only current Markdown hashes")
    args = parser.parse_args()
    try:
        changed = update(args.root, args.write)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    if changed:
        print("\n".join(changed))
        if not args.write:
            parser.exit(1, "Markdown fingerprints need updating; run with --write after reviewing the docs\n")
    print(f"Documentation fingerprints {'updated' if args.write else 'verified'}: {len(changed)} manifests")


if __name__ == "__main__":
    main()
