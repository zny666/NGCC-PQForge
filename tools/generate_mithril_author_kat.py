#!/usr/bin/env python3
"""Run the untouched pinned Mithril-256 author driver independently."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from refresh_ngcc_author_kats import canonical


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    pinned = "5e0760538bb4e0d3f9bdcb271f8c3b407f3d465696785e7f6fbcc1ee35f97fcb"
    if sha(a.archive) != pinned:
        p.error("archive differs from the pinned author revision")
    if a.output.exists():
        p.error("use a fresh author driver directory")
    a.output.mkdir(parents=True)
    with zipfile.ZipFile(a.archive) as z:
        names = [e for e in z.infolist()
                 if "/Reference_Implementation/Mithril-256/" in e.filename]
        for entry in names:
            path = (a.output / entry.filename).resolve()
            if (not path.is_relative_to(a.output.resolve()) or
                    (entry.external_attr >> 16) & 0o170000 == 0o120000):
                raise ValueError("archive contains an escaping path or link")
            z.extract(entry, a.output)
    directories = list(a.output.glob("*/Reference_Implementation/Mithril-256"))
    if len(directories) != 1:
        raise ValueError("expected one author reference implementation")
    directory = directories[0]
    source_hashes = {str(path.relative_to(directory)): sha(path)
                     for path in directory.rglob("*") if path.is_file()}

    def run(command, log):
        with log.open("w") as out:
            return subprocess.run(command, cwd=directory, stdout=out,
                                  stderr=subprocess.STDOUT).returncode

    build = run(["make", "KAT", "-j1", "CC=clang",
                 "CFLAGS=-O2 -std=gnu11 -fwrapv -fno-strict-aliasing"],
                a.output / "build.log")
    result = {"id": "kem-22", "instance": "Mithril-256",
              "kind": "independent-author-driver-generated",
              "source_archive_sha256": pinned, "build_exit": build,
              "source_files": source_hashes}
    if not build:
        result["exit"] = run([str((directory / "KAT/KAT_KEM256").resolve())],
                             a.output / "run.log")
        if not result["exit"]:
            vector = directory / "output/KAT_KEM_KEM_RRLWR256.txt"
            entries = [line.split(maxsplit=2) for line in
                       (a.source / "kem-22/kat.sha256").read_text().splitlines()
                       if Path(line.split(maxsplit=2)[2]).name == "KAT_KEM_Mithril-256.txt"]
            if len(entries) != 1:
                raise ValueError("expected one current manifest entry")
            expected, mode, _ = entries[0]
            generated = canonical(vector.read_text(), mode)
            result.update(path=str(vector), sha256=sha(vector),
                          canonical_sha256=generated, manifest_sha256=expected,
                          matches_current_manifest=generated == expected)
    result["source_unchanged"] = all(sha(directory / path) == value
                                     for path, value in source_hashes.items())
    (a.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n")
    print(f"Mithril-256 author driver: build={build} run={result.get('exit', 'not-run')}")
    if build or result.get("exit", 1) or not result["source_unchanged"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
