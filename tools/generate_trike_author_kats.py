#!/usr/bin/env python3
"""Generate TRIKE v1.6 controls with the unchanged author's CMake recipes."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from refresh_ngcc_author_kats import canonical


ARCHIVE_SHA256 = "18145a3ce255dd5052e53cd6df6796cae91db4e851e857cf7b0defa07eb43420"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--cmake", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh author generation directory")
    if sha(a.archive) != ARCHIVE_SHA256:
        p.error("TRIKE archive differs from the pinned v1.6 author release")
    manifest = {}
    for line in (a.source / "kem-36/kat.sha256").read_text().splitlines():
        digest, mode, key = line.split(maxsplit=2)
        name = Path(key).name
        if name in manifest:
            raise ValueError("ambiguous TRIKE vector filename")
        manifest[name] = (digest, mode)
    work = a.output / "author"
    with zipfile.ZipFile(a.archive) as archive:
        for entry in archive.infolist():
            path = (work / entry.filename).resolve()
            if (not path.is_relative_to(work.resolve()) or
                    (entry.external_attr >> 16) & 0o170000 == 0o120000):
                raise ValueError("author archive contains an escaping path or link")
        archive.extractall(work)
    records = []

    def run(command, directory, log):
        with log.open("w") as stream:
            return subprocess.run(command, cwd=directory, stdout=stream,
                                  stderr=subprocess.STDOUT).returncode

    for level in (5, 7, 9):
        instance = f"TRIKE-{level}"
        reference = work / "Reference_Implementation" / instance
        sources = {str(path.relative_to(reference)): sha(path)
                   for path in reference.rglob("*") if path.is_file()}
        build = (a.output / f"build-{instance}").resolve()
        configure_log = a.output / f"{instance}.configure.log"
        build_log = a.output / f"{instance}.build.log"
        run_log = a.output / f"{instance}.run.log"
        row = {"id": "kem-36", "instance": instance,
               "kind": "independent-author-driver-generated",
               "source_archive_sha256": ARCHIVE_SHA256, "source_files": sources,
               "configure_log": str(configure_log), "build_log": str(build_log),
               "run_log": str(run_log)}
        row["configure_exit"] = run(
            [str(a.cmake), "-S", str(reference.resolve()), "-B", str(build),
             "-DCMAKE_C_COMPILER=clang", "-DCMAKE_BUILD_TYPE=Release",
             "-DCMAKE_C_FLAGS_RELEASE=-O2"], a.output, configure_log)
        if not row["configure_exit"]:
            row["build_exit"] = run(
                [str(a.cmake), "--build", str(build), "--parallel", "1"],
                a.output, build_log)
            if not row["build_exit"]:
                row["exit"] = run([str(build / "kat_kem")], build, run_log)
                if not row["exit"]:
                    vectors = list((build / "output").glob("KAT_*.txt"))
                    if len(vectors) != 1 or vectors[0].name not in manifest:
                        raise ValueError("author driver must produce one known TRIKE vector")
                    vector = vectors[0]
                    expected, mode = manifest[vector.name]
                    digest = canonical(vector.read_text(), mode)
                    row.update(path=str(vector), sha256=sha(vector),
                               canonical_sha256=digest, manifest_sha256=expected,
                               matches_current_manifest=digest == expected)
        current = {str(path.relative_to(reference)): sha(path)
                   for path in reference.rglob("*") if path.is_file()}
        if current != sources:
            raise RuntimeError("unmodified author source files changed during generation")
        row["author_source_unchanged"] = True
        records.append(row)
        (a.output / f"{instance}.json").write_text(json.dumps(row, indent=2) + "\n")
        print(f"{instance}: configure={row['configure_exit']} "
              f"build={row.get('build_exit', 'not-run')} "
              f"run={row.get('exit', 'not-run')}", flush=True)
    (a.output / "receipt.json").write_text(json.dumps(records, indent=2) + "\n")
    if any(row.get("exit", 1) for row in records):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
