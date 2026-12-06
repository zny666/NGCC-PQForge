#!/usr/bin/env python3
"""Generate local Phoenix KATs with the author driver and independent OpenSSL MGF1."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from check_ngcc_signature_vectors import records
from refresh_ngcc_author_kats import canonical
from repair_phoenix_mgf1 import OLD

PIN = "ec801791976a10baffa852c479afd12362af3b5fb6420104254fb48814d99918"
ORACLE = """    /* Independent zero-based MGF1-SM3 oracle through OpenSSL EVP. */
    unsigned char digest[32], counter_bytes[4];
    unsigned int digest_len;
    uint32_t counter = 0;
    while (outlen) {
        EVP_MD_CTX *ctx = EVP_MD_CTX_new();
        counter_bytes[0] = (unsigned char)(counter >> 24);
        counter_bytes[1] = (unsigned char)(counter >> 16);
        counter_bytes[2] = (unsigned char)(counter >> 8);
        counter_bytes[3] = (unsigned char)counter;
        if (!ctx || EVP_DigestInit_ex(ctx, EVP_sm3(), NULL) != 1 ||
            EVP_DigestUpdate(ctx, in, inlen) != 1 ||
            EVP_DigestUpdate(ctx, counter_bytes, 4) != 1 ||
            EVP_DigestFinal_ex(ctx, digest, &digest_len) != 1 ||
            digest_len != sizeof(digest))
            abort();
        EVP_MD_CTX_free(ctx);
        unsigned long take = outlen < sizeof(digest) ? outlen : sizeof(digest);
        memcpy(out, digest, take);
        out += take;
        outlen -= take;
        ++counter;
    }"""


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True, help="Read-only existing expectation comparison")
    p.add_argument("--instance", choices=("Phoenix-SM3-128f", "Phoenix-SM3-192s",
                                         "Phoenix-SM3-256s"), required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or sha(a.archive) != PIN:
        p.error("provide the pinned official archive and a fresh oracle directory")
    a.output.mkdir(parents=True)
    directory = a.output / "reference"
    directory.mkdir()
    prefix = f"Implementations and Test_Vectors/Implementations/Reference_Implementation/{a.instance}/"
    with zipfile.ZipFile(a.archive) as archive:
        original = {}
        for name in archive.namelist():
            relative = Path(name.removeprefix(prefix))
            if not name.startswith(prefix) or relative.suffix not in (".c", ".h"):
                continue
            if relative.is_absolute() or ".." in relative.parts:
                raise ValueError("source archive path escapes the oracle")
            target = directory / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(name))
            original[str(relative)] = sha(target)
    path = directory / "sm3_drng.c"
    before = path.read_text()
    if before.count(OLD) != 1:
        raise ValueError("pinned MGF1 input differs")
    path.write_text("#include <openssl/evp.h>\n#include <stdlib.h>\n" + before.replace(OLD, ORACLE))
    sources = ("address.c auxfunc.c counter.c hash_sm3.c sm3_drng.c merkle.c octopus.c "
               "randombytes.c sign.c tfors.c thash_sm3_simple.c utils.c utilsx1.c "
               "gwots.c gwotsx1.c SIG_AlgorithmInstance.c drng.c KAT_SIG.c").split()
    parameter = a.instance.removeprefix("Phoenix-SM3-")
    executable = directory / "KAT_SIG"
    command = ["clang", "-O2", "-std=c99", "-I.",
               "-I/opt/homebrew/opt/openssl@3/include",
               "-L/opt/homebrew/opt/openssl@3/lib", "-lcrypto",
               f"-DPARAMS=phoenix-sm3-{parameter}", f'-DPARAMNAME="{a.instance}"',
               "-DALLOW_DEEP_TREES", "-DSUBMISSION_DRNG", *sources, "-o", str(executable.resolve())]
    inputs = {str(file.relative_to(directory)): sha(file)
              for file in directory.rglob("*") if file.suffix in (".c", ".h")}
    for name, digest in original.items():
        if name != "sm3_drng.c" and inputs[name] != digest:
            raise ValueError("oracle changes an unrelated author input")
    def run(command, name):
        with (a.output / f"{name}.log").open("w") as log:
            result = subprocess.run(command, cwd=directory, stdout=log, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(f"oracle {name} failed: {a.output / (name + '.log')}")
    run(command, "build")
    run([str(executable.resolve())], "generation")
    vector = directory / "output" / f"KAT_SIG_{a.instance}.txt"
    count = len(records(vector))
    if count != 10 or any(sha(directory / name) != digest for name, digest in inputs.items()):
        raise ValueError("oracle input changed or does not cover all ten records")
    entries = [line.split(maxsplit=2) for line in
               (a.source / "sign-19/kat.sha256").read_text().splitlines()
               if Path(line.split(maxsplit=2)[2]).name == vector.name]
    if len(entries) != 1:
        raise ValueError("profile has no unique original expectation")
    digest = canonical(vector.read_text(), entries[0][1])
    matches = digest == entries[0][0]
    if a.instance == "Phoenix-SM3-128f" and not matches:
        raise ValueError("OpenSSL driver fails the known matching published-profile cross-check")
    (a.output / "receipt.json").write_text(json.dumps({
        "id": "sign-19", "instance": a.instance,
        "kind": "pqforge-repaired-reference-openssl-author-driver",
        "source_archive_sha256": PIN, "published_vector": False,
        "author_parameters_unchanged": True, "record_count": count,
        "oracle": "OpenSSL EVP SM3 with zero-based BE32 MGF1 counter",
        "build_command": command, "build_exit": 0, "exit": 0,
        "source_directory": str(directory.resolve()), "source_files": inputs,
        "original_source_files": original, "source_unchanged_after_generation": True,
        "path": str(vector.resolve()), "sha256": sha(vector),
        "canonical_sha256": digest, "original_manifest_sha256": entries[0][0],
        "matches_original_manifest": matches,
    }, indent=2) + "\n")
    print(f"{a.instance}: 10 independent repaired KAT records generated; original_match={matches}")


if __name__ == "__main__":
    main()
