#!/usr/bin/env python3
"""Generate Facto goldens with the untouched official source and author Makefile."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from check_ngcc_signature_vectors import records
from refresh_ngcc_author_kats import canonical


PIN = "b3de38fcc2d92ce83290d17cb250dde61f95d3326a49ada36fad3c578f2fc509"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if sha(a.archive) != PIN or a.output.exists():
        p.error("provide the pinned archive and a fresh output directory")
    a.output.mkdir(parents=True)
    rows = []
    with zipfile.ZipFile(a.archive) as z:
        for level in (128, 256, 512):
            instance = f"Facto-DSA-{level}"
            root = ("Implementations and Test_Vectors/Implementations/"
                    f"Reference_Implementation/{instance}/")
            directory = a.output / instance
            directory.mkdir()
            files = [entry for entry in z.infolist()
                     if entry.filename.startswith(root) and not entry.is_dir()]
            for entry in files:
                name = entry.filename.removeprefix(root)
                target = directory / name
                if (Path(name).name != name or
                        (entry.external_attr >> 16) & 0o170000 == 0o120000):
                    raise ValueError("unexpected nested source file or link")
                target.write_bytes(z.read(entry))
                if name.endswith((".c", ".h")):
                    current = a.source / "sign-10" / root / name
                    if current.read_bytes() != target.read_bytes():
                        raise ValueError(f"current source differs from official reference: {name}")
            before = {str(f.relative_to(directory)): sha(f)
                      for f in directory.iterdir() if f.is_file()}
            build_log = a.output / f"{instance}.build.log"
            with build_log.open("w") as out:
                build_exit = subprocess.run(
                    ["make", "kat_sig", "-j1", "CC=clang"], cwd=directory,
                    stdout=out, stderr=subprocess.STDOUT).returncode
            row = {"id": "sign-10", "instance": instance,
                   "kind": "independent-author-driver-generated",
                   "source_archive_sha256": PIN, "source_files": before,
                   "source_directory": str(directory.resolve()),
                   "build_exit": build_exit, "build_log": str(build_log.resolve())}
            if not build_exit:
                run_log = a.output / f"{instance}.run.log"
                with run_log.open("w") as out:
                    row["exit"] = subprocess.run(
                        [str((directory / "kat_sig").resolve())], cwd=directory,
                        stdout=out, stderr=subprocess.STDOUT).returncode
                row["run_log"] = str(run_log.resolve())
                if not row["exit"]:
                    vector = directory / "output" / f"KAT_SIG_{instance}.txt"
                    if len(records(vector)) != 10:
                        raise ValueError("author generation must include ten records")
                    digest = canonical(vector.read_text(), "strict")
                    row.update(path=str(vector.resolve()), sha256=sha(vector),
                               canonical_sha256=digest, record_count=10)
                    entries = [line.split(maxsplit=2) for line in
                               (a.source / "sign-10/kat.sha256").read_text().splitlines()
                               if Path(line.split(maxsplit=2)[2]).name == vector.name]
                    row["published_vector_available"] = bool(entries)
                    if entries:
                        if len(entries) != 1 or digest != entries[0][0]:
                            raise ValueError("author generation differs from published vector")
                        row["matches_published_vector"] = True
            row["source_unchanged"] = all(sha(directory / name) == digest
                                          for name, digest in before.items())
            rows.append(row)
            (a.output / f"{instance}.json").write_text(json.dumps(row, indent=2) + "\n")
            print(f"{instance}: author build={build_exit} run={row.get('exit', 'not-run')}",
                  flush=True)
    (a.output / "receipt.json").write_text(json.dumps(rows, indent=2) + "\n")
    if any(row["build_exit"] or row.get("exit", 1) or not row["source_unchanged"] for row in rows):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
