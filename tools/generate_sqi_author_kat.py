#!/usr/bin/env python3
"""Generate level-3 SQIsign2D goldens with the untouched official CMake driver."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from check_ngcc_signature_vectors import records
from refresh_ngcc_author_kats import canonical


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if sha(a.archive) != "98b7e4ffddfe31b5fb0f448345b49228c8d8a7c87078688ba1656b28631448c5":
        p.error("official source archive pin differs")
    if a.output.exists():
        p.error("use a fresh independent generation directory")
    reference = a.output / "reference"
    reference.mkdir(parents=True)
    prefix = "Implementations/sqisign2d_lvl3/"
    with zipfile.ZipFile(a.archive) as z:
        for entry in z.infolist():
            if not entry.filename.startswith(prefix) or entry.is_dir():
                continue
            destination = reference / entry.filename[len(prefix):]
            if (not destination.resolve().is_relative_to(reference.resolve()) or
                    (entry.external_attr >> 16) & 0o170000 == 0o120000):
                raise ValueError("archive path or link escapes reference directory")
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(z.read(entry))
    inputs = {str(path.relative_to(reference)): sha(path)
              for path in reference.rglob("*") if path.is_file()}
    cmake = Path("/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/bin/cmake")
    build = a.output / "build"
    flags = "-fwrapv -fno-strict-aliasing -Wno-error=implicit-function-declaration"
    def run(command, log, cwd=None):
        with log.open("w") as out:
            result = subprocess.run(command, cwd=cwd, stdout=out, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(f"author command failed: {log}")
    run([str(cmake), "-S", str(reference), "-B", str(build),
         "-DCMAKE_POLICY_VERSION_MINIMUM=3.5", "-DCMAKE_BUILD_TYPE=Release",
         "-DSQISIGN_BUILD_TYPE=ref", "-DENABLE_TESTS=OFF", "-DENABLE_ICCS_KAT=ON",
         "-DENABLE_GMP_BUILD=OFF", "-DCMAKE_PREFIX_PATH=/opt/homebrew/opt/gmp",
         f"-DCMAKE_C_FLAGS={flags}"], a.output / "configure.log")
    run([str(cmake), "--build", str(build), "--target", "kat_sig_sqisign2d_lvl3",
         "--parallel", "1"], a.output / "build.log")
    directory = build / "iccs/lvl3"
    run([str((directory / "kat_sig_sqisign2d_lvl3").resolve())],
        a.output / "run.log", directory)
    if any(sha(reference / path) != digest for path, digest in inputs.items()):
        raise ValueError("author inputs changed during generation")
    vectors = list((directory / "output").glob("KAT_SIG_*.txt"))
    if len(vectors) != 1 or len(records(vectors[0])) != 10:
        raise ValueError("author driver must generate all ten records")
    entries = [line.split(maxsplit=2) for line in
               (a.source / "sign-26/kat.sha256").read_text().splitlines()
               if Path(line.split(maxsplit=2)[2]).name == vectors[0].name]
    if len(entries) != 1:
        raise ValueError("expected one current manifest entry")
    expected, mode, key = entries[0]
    row = {"id": "sign-26", "instance": "SQIsign2D-lvl3",
           "kind": "independent-author-driver-generated", "published_vector": False,
           "source_archive_sha256": sha(a.archive), "source_files": inputs,
           "source_unchanged": True, "build_exit": 0, "exit": 0,
           "path": str(vectors[0]), "sha256": sha(vectors[0]),
           "canonical_sha256": canonical(vectors[0].read_text(), mode),
           "manifest_sha256": expected, "key": key, "records": 10}
    (a.output / "receipt.json").write_text(json.dumps(row, indent=2) + "\n")
    print("SQIsign2D-lvl3: untouched author CMake driver generated ten records", flush=True)


if __name__ == "__main__":
    main()
