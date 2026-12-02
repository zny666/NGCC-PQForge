#!/usr/bin/env python3
"""Compare harness outputs with vectors produced by independent author drivers."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from refresh_ngcc_author_kats import canonical


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--receipt", type=Path, required=True)
    p.add_argument("--kat-dir", type=Path, action="append", required=True,
                   help="Completed KAT result directory; later directories take precedence")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--refresh-manifests", type=Path,
                   help="Record and install manifest hashes only when every comparison passes")
    a = p.parse_args()
    results = []
    for record in json.loads(a.receipt.read_text()):
        identity, level = record["id"], record["level"]
        if identity == "kem-01":
            instance = "Aigis-enc" + str({128: 1, 256: 2, 512: 3}[level])
        elif identity == "sign-01":
            instance = "Aigis-sig" + str({128: 1, 256: 2, 512: 3}[level])
        else:
            instance = f"SHUTTLE-{level}"
        vector = Path(record["path"])
        data = vector.read_bytes()
        if hashlib.sha256(data).hexdigest() != record["sha256"]:
            raise ValueError("author-driver vector hash changed")
        manifest_lines = (a.source / identity / "kat.sha256").read_text().splitlines()
        entries = [line.split(maxsplit=2) for line in manifest_lines
                   if Path(line.split(maxsplit=2)[2]).stem.endswith(instance)]
        if len(entries) != 1:
            raise ValueError(f"ambiguous manifest entry: {instance}")
        old, mode, key = entries[0]
        expected = canonical(data.decode(), mode)
        run_path = next((directory / f"{identity}.kat.json" for directory in reversed(a.kat_dir)
                         if (directory / f"{identity}.kat.json").is_file()), None)
        if run_path is None:
            raise ValueError(f"missing KAT result: {identity}")
        run = json.loads(run_path.read_text())
        lines = [line for line in run["results"] if line.split()[2] == instance]
        if len(lines) != 1:
            raise ValueError(f"missing generated harness output: {instance}")
        line = lines[0]
        if " MISMATCH " in line:
            got = re.search(r": sha256 ([0-9a-f]{64}) !=", line)[1]
        elif " PASS " in line:
            got = old
        else:
            raise ValueError(f"no completed KAT generation: {instance}")
        passed = got == expected
        results.append({"id": identity, "instance": instance,
                        "kind": record["kind"], "pass": passed,
                        "author_vector_sha256": record["sha256"],
                        "canonical_author_sha256": expected,
                        "canonical_harness_sha256": got,
                        "original_manifest_sha256": old,
                        "source_commit": record.get("source_commit"),
                        "source_archive_sha256": record.get("source_archive_sha256")})
        print(f"{identity} {instance}: independent author-driver {'PASS' if passed else 'FAIL'}")
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"results": results}, indent=2) + "\n")
    if not all(row["pass"] for row in results):
        raise SystemExit(1)
    if a.refresh_manifests:
        changes = []
        for identity in sorted({row["id"] for row in results}):
            path = a.source / identity / "kat.sha256"
            before = path.read_bytes()
            expected = {row["instance"]: row["canonical_author_sha256"]
                        for row in results if row["id"] == identity}
            lines = []
            for line in before.decode().splitlines():
                old, mode, key = line.split(maxsplit=2)
                instance = key.split("/", 1)[0]
                lines.append(f"{expected.get(instance, old)} {mode} {key}")
            after = ("\n".join(lines) + "\n").encode()
            path.write_bytes(after)
            changes.append({"path": f"{identity}/kat.sha256",
                            "reason": "Independent pinned author-driver vectors match harness generation",
                            "before_sha256": hashlib.sha256(before).hexdigest(),
                            "after_sha256": hashlib.sha256(after).hexdigest()})
        a.refresh_manifests.parent.mkdir(parents=True, exist_ok=True)
        a.refresh_manifests.write_text(json.dumps({"changes": changes,
            "vector_kind": "independent-author-driver-generated",
            "comparisons": results}, indent=2) + "\n")


if __name__ == "__main__":
    main()
