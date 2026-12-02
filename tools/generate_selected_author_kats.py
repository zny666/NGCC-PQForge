#!/usr/bin/env python3
"""Run pinned BiT and GreatWall author drivers with their own build recipes."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import zipfile

from refresh_ngcc_author_kats import canonical


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authors", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True,
                   help="Current source for read-only manifest comparisons")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--only", nargs="+", choices=("sign-02", "sign-13"), required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh independent generation directory")
    a.output.mkdir(parents=True)
    records = []

    def run(command, directory, log):
        with log.open("w") as out:
            return subprocess.run(command, cwd=directory, stdout=out,
                                  stderr=subprocess.STDOUT).returncode

    for identity in a.only:
        work = a.output / identity
        if identity == "sign-02":
            archive = a.authors / identity / "release.zip"
            work.mkdir()
            with zipfile.ZipFile(archive) as z:
                for entry in z.infolist():
                    path = (work / entry.filename).resolve()
                    if (not path.is_relative_to(work.resolve()) or
                            (entry.external_attr >> 16) & 0o170000 == 0o120000):
                        raise ValueError("archive contains an escaping path or link")
                z.extractall(work)
            roots = list(work.glob("*/BiT/ref"))
            if len(roots) != 1:
                raise ValueError("expected one BiT reference tree")
            reference = roots[0]
            profiles = [f"BiT-{level}" for level in (128, 256, 512)]
            provenance = {"source_archive_sha256": sha(archive)}
        else:
            author = a.authors / identity / "repository"
            commit = subprocess.check_output(
                ["git", "-C", str(author), "rev-parse", "HEAD"], text=True).strip()
            if commit != "4732e167cb219eeba9d8852a6a67840f28f3a28e":
                raise ValueError("GreatWall author commit differs from pinned revision")
            reference = work / "Reference_Implementation"
            shutil.copytree(author / "Implementation/Reference_Implementation", reference,
                            ignore=shutil.ignore_patterns("output", "*.o", "*.d", "KAT_SIG"))
            profiles = [f"GreatWall{level}{variant}" for level in (128, 192, 256, 512)
                        for variant in ("f", "s")]
            provenance = {"source_commit": commit, "hash_backend": "author-default-sm3"}
        for profile in profiles:
            directory = reference / profile
            build_log = a.output / f"{identity}.{profile}.build.log"
            run_log = a.output / f"{identity}.{profile}.run.log"
            build_exit = run(["make", "KAT_SIG", "-j1", "CC=clang",
                              "CFLAGS=-O2 -std=c11 -Wno-implicit-function-declaration",
                              "LDFLAGS=-L/opt/homebrew/opt/openssl@3/lib",
                              "LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -lcrypto"],
                             directory, build_log)
            row = {"id": identity, "instance": profile, **provenance,
                   "kind": "independent-author-driver-generated",
                   "build_exit": build_exit, "build_log": str(build_log),
                   "run_log": str(run_log)}
            if not build_exit:
                row["exit"] = run([str((directory / "KAT_SIG").resolve())],
                                  directory, run_log)
                if not row["exit"]:
                    vectors = list((directory / "output").glob("KAT_*.txt"))
                    if len(vectors) != 1:
                        raise ValueError("author driver must generate exactly one vector")
                    vector = vectors[0]
                    text = vector.read_text()
                    entries = [line.split(maxsplit=2) for line in
                               (a.source / identity / "kat.sha256").read_text().splitlines()
                               if Path(line.split(maxsplit=2)[2]).name == vector.name]
                    if len(entries) != 1:
                        raise ValueError("author vector lacks a unique current manifest entry")
                    expected, mode, key = entries[0]
                    row.update(path=str(vector), sha256=sha(vector),
                               canonical_sha256=canonical(text, mode),
                               manifest_sha256=expected,
                               matches_current_manifest=canonical(text, mode) == expected)
            records.append(row)
            (a.output / f"{identity}.{profile}.json").write_text(
                json.dumps(row, indent=2) + "\n")
            print(f"{identity} {profile}: build={build_exit} run={row.get('exit', 'not-run')}",
                  flush=True)
    (a.output / "receipt.json").write_text(json.dumps(records, indent=2) + "\n")
    if any(row["build_exit"] or row.get("exit", 1) for row in records):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
