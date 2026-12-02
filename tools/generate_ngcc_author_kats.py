#!/usr/bin/env python3
"""Generate comparison vectors directly from separately pinned author code."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tarfile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authors", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    authors, output = a.authors.resolve(), a.output.resolve()
    if output.exists() and any(output.iterdir()):
        p.error("use a new output directory for independent author generation")
    output.mkdir(parents=True, exist_ok=True)
    records = []

    def run(command, cwd, logfile):
        with logfile.open("w") as log:
            subprocess.run(command, cwd=cwd, stdout=log, stderr=subprocess.STDOUT, check=True)

    for identity, prefix, target in [
        ("kem-01", "Aigis-Enc+", "PQCgenKAT_kem"),
        ("sign-01", "Aigis-Sig+", "PQCgenKAT_sign"),
    ]:
        archive = authors / identity / "release.tar.gz"
        work = output / identity
        work.mkdir(exist_ok=True)
        with tarfile.open(archive) as tar:
            members = tar.getmembers()
            for member in members:
                if not (member.isfile() or member.isdir()):
                    raise ValueError("author archive contains a link or special file")
                if not (work / member.name).resolve().is_relative_to(work):
                    raise ValueError("author archive member escapes output directory")
            tar.extractall(work, members=members)
        for suffix, level in [("I", 128), ("II", 256), ("III", 512)]:
            directory = work / "Reference_Implementation" / f"{prefix}-{suffix}"
            binary = f"{target}{level}_iccs"
            run(["make", binary], directory, output / f"{identity}-{level}.build.log")
            run([str(directory / binary)], directory, output / f"{identity}-{level}.run.log")
            vectors = sorted((directory / "output").glob("KAT_*.txt"))
            if len(vectors) != 1:
                raise ValueError(f"expected one vector file: {directory}")
            vector = vectors[0]
            records.append({"id": identity, "level": level, "path": str(vector),
                            "source_archive_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
                            "sha256": hashlib.sha256(vector.read_bytes()).hexdigest(),
                            "kind": "independent-author-driver-generated"})
            print(f"{identity}-{level}: author driver completed", flush=True)
    repository = authors / "sign-23/repository"
    work = output / "sign-23/repository"
    shutil.copytree(repository, work, ignore=shutil.ignore_patterns(".git", "out"))
    commit = subprocess.check_output(["git", "-C", str(repository), "rev-parse", "HEAD"], text=True).strip()
    run(["bash", "gen_kat.sh", "--out", str(output / "sign-23/vectors")],
        work, output / "sign-23.generate.log")
    for vector in sorted((output / "sign-23/vectors").glob("KAT_*.txt")):
        records.append({"id": "sign-23", "level": int(vector.stem.split("-")[-1]),
                        "path": str(vector), "source_commit": commit,
                        "sha256": hashlib.sha256(vector.read_bytes()).hexdigest(),
                        "kind": "independent-author-driver-generated"})
    (output / "receipt.json").write_text(json.dumps(records, indent=2) + "\n")
    print(f"Generated {len(records)} independent author-driver vector files")


if __name__ == "__main__":
    main()
