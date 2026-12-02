#!/usr/bin/env python3
"""Compare author key roots with isolated checksum-chain-width trials."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

from check_ngcc_signature_vectors import records
from repair_sqi_cleanup import replace_once
from test_ngcc_forum import PTR, U8, ULL, array


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--vectors", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh diagnostic output directory")
    tools = Path(__file__).resolve().parent
    trials = []
    for width in (16, 32, 64, 128):
        trial = a.output / str(width)
        stage = trial / "source"
        shutil.copytree(a.source / "api", stage / "api")
        shutil.copytree(a.source / "sign-19", stage / "sign-19",
                        ignore=shutil.ignore_patterns("src", "build", "lib", "kat", "results"))
        edits = []
        for level in ("192s", "256s"):
            path = stage / ("sign-19/Implementations and Test_Vectors/Implementations/"
                            f"Reference_Implementation/Phoenix-SM3-{level}/params/"
                            f"params-phoenix-sm3-{level}.h")
            before = path.read_bytes()
            after = replace_once(before.decode(), "#define SPX_GWOTS_CHECKSUM_W 32",
                                 f"#define SPX_GWOTS_CHECKSUM_W {width}").encode()
            path.write_bytes(after)
            edits.append({"path": str(path.relative_to(stage)),
                          "before_sha256": hashlib.sha256(before).hexdigest(),
                          "after_sha256": hashlib.sha256(after).hexdigest()})
        build = json.loads(a.build_report.read_text())
        command = ["make", "libs", "-j2", "CC=clang", "CXX=clang++",
                   "LIBS=lib/libPhoenix-SM3-192s.so lib/libPhoenix-SM3-256s.so",
                   f"NGCC_CFLAGS={build['cflags']}", f"NGCC_CXXFLAGS={build['cxxflags']}",
                   "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
                   "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"]
        with (trial / "build.log").open("w") as log:
            subprocess.run(command, cwd=stage / "sign-19", stdout=log,
                           stderr=subprocess.STDOUT, check=True)
        for level, n in (("192s", 24), ("256s", 32)):
            path = stage / f"sign-19/lib/libPhoenix-SM3-{level}.so"
            lib = C.CDLL(str(path))
            lib.ngcc_seed.argtypes = [PTR, ULL]
            lib.sig_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
            vector = a.vectors / f"KAT_SIG_Phoenix-SM3-{level}.txt"
            rows = []
            for record in records(vector):
                seed, expected_pk, expected_sk = [bytes.fromhex(record[name])
                                                  for name in ("Seed", "PK", "SK")]
                pk, sk, pn, sn = (U8 * (2 * n))(), (U8 * (4 * n))(), ULL(), ULL()
                assert lib.ngcc_seed(array(seed), len(seed)) == 0
                assert lib.sig_keygen(pk, C.byref(pn), sk, C.byref(sn)) == 0
                assert (pn.value, sn.value) == (2 * n, 4 * n)
                rows.append({"count": record["Count"], "pk_matches": bytes(pk) == expected_pk,
                             "sk_matches": bytes(sk) == expected_sk,
                             "seed_components_match": bytes(sk)[:3 * n] == expected_sk[:3 * n]})
            trials.append({"instance": f"Phoenix-SM3-{level}", "checksum_chain_width": width,
                           "module_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                           "vector_sha256": hashlib.sha256(vector.read_bytes()).hexdigest(),
                           "source_edits": edits, "records": rows})
            print(f"{level} checksum width {width}: key matches "
                  f"{sum(r['pk_matches'] and r['sk_matches'] for r in rows)}/{len(rows)}",
                  flush=True)
    (a.output / "roots.json").write_text(json.dumps({
        "scope": "Isolated diagnostic parameter trials; publication requires "
                 "separate specification attribution and complete validation",
        "results": trials}, indent=2) + "\n")


if __name__ == "__main__":
    main()
