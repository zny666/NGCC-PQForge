#!/usr/bin/env python3
"""Cross-check deterministic full flows under ASan and an OpenSSL expansion."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

ORACLE = r'''#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <openssl/evp.h>
#include "params.h"
void pqforge_sm3wide_expand(unsigned char *out, const unsigned char hashed[32],
                           const char *domain)
{
    static const char prefix[] = "PQForge/Phoenix/SM3Wide/v1/";
    unsigned char input[128], digest[32], counter[4];
    size_t used = sizeof(prefix) - 1, remaining = SPX_N;
    memcpy(input, prefix, used);
    memcpy(input + used, domain, strlen(domain)); used += strlen(domain);
    input[used++] = SPX_N >> 8; input[used++] = SPX_N & 255;
    memcpy(input + used, hashed, 32); used += 32;
    for (uint32_t i = 0; remaining; ++i) {
        unsigned int size = 0;
        counter[0] = i >> 24; counter[1] = i >> 16;
        counter[2] = i >> 8; counter[3] = i;
        EVP_MD_CTX *ctx = EVP_MD_CTX_new();
        assert(ctx && EVP_DigestInit_ex(ctx, EVP_sm3(), NULL));
        assert(EVP_DigestUpdate(ctx, input, used));
        assert(EVP_DigestUpdate(ctx, counter, 4));
        assert(EVP_DigestFinal_ex(ctx, digest, &size) && size == 32);
        EVP_MD_CTX_free(ctx);
        size_t take = remaining < 32 ? remaining : 32;
        memcpy(out, digest, take); out += take; remaining -= take;
    }
}
'''


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--level", choices=("384f", "384s", "512f", "512s"), required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh check directory")
    a.output.mkdir(parents=True)
    tools = Path(__file__).resolve().parent
    report = json.loads((a.trial / "build.json").read_text())
    name = f"Phoenix-SM3-{a.level}-PQForge-Wide-v1"
    directory = a.trial / ("source/sign-19/Implementations and Test_Vectors/"
                           "Implementations/Reference_Implementation") / name
    files = ("address.c counter.c merkle.c octopus.c randombytes.c sign.c tfors.c "
             "utils.c utilsx1.c gwots.c gwotsx1.c SIG_AlgorithmInstance.c drng.c "
             "auxfunc.c hash_sm3.c sm3_drng.c thash_sm3_simple.c").split()
    oracle = a.output / "openssl-expansion.c"
    oracle.write_text(ORACLE)
    records, goldens = [], []
    for mode in ("asan", "openssl"):
        expansion = directory / "pqforge_sm3wide.c" if mode == "asan" else oracle
        executable = a.output / mode
        inputs = [tools / "checks/phoenix_wide_memory.c",
                  *[directory / f for f in files], expansion]
        command = ["clang", "-O1", "-g", "-fno-omit-frame-pointer", "-fwrapv",
                   "-fno-strict-aliasing", "-std=gnu11",
                   "-I" + str(directory), "-I/opt/homebrew/opt/openssl@3/include",
                   "-I" + str(tools / "compat/arm"),
                   "-I" + str(tools / "compat/macos"),
                   "-include", str(tools / "compat/macos/zero.h"),
                   f"-DPARAMS=phoenix-sm3-{a.level}", "-DALLOW_DEEP_TREES",
                   "-DSUBMISSION_DRNG", f'-DPARAMNAME="{name}"',
                   *map(str, inputs), "-L/opt/homebrew/opt/openssl@3/lib", "-lcrypto",
                   "-lm", "-o", str(executable)]
        if mode == "asan":
            command.insert(1, "-fsanitize=address")
        build_log, run_log = a.output / f"{mode}.build.log", a.output / f"{mode}.run.log"
        with build_log.open("w") as out:
            code = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT).returncode
        if code:
            raise RuntimeError(f"build failed: {build_log}")
        with run_log.open("w") as out:
            code = subprocess.run([str(executable)], stdout=out, stderr=subprocess.STDOUT,
                                  env={**os.environ, "ASAN_OPTIONS": "detect_leaks=0"}).returncode
        if code:
            raise RuntimeError(f"check failed: {run_log}")
        golden = [line for line in run_log.read_text().splitlines() if line.startswith("GOLDEN ")]
        if len(golden) != 1:
            raise RuntimeError("one deterministic digest is required")
        goldens.append(golden[0])
        records.append({"mode": mode, "exit": code, "golden": golden[0],
                        "source_sha256": {str(f): hashlib.sha256(f.read_bytes()).hexdigest() for f in inputs},
                        "run_log_sha256": hashlib.sha256(run_log.read_bytes()).hexdigest()})
        print(f"{name} {mode}: PASS", flush=True)
    if goldens[0] != goldens[1]:
        raise RuntimeError("independent OpenSSL expansion full flow differs")
    module = next(Path(m) for m in report["candidates"][0]["libraries"] if Path(m).stem == "lib" + name)
    (a.output / "memory.json").write_text(json.dumps({
        "status": "PASS", "experimental": True, "instance": name,
        "module_sha256": hashlib.sha256(module.read_bytes()).hexdigest(),
        "scope": "ASan access checks, leak detection disabled; independent expansion full-flow comparison",
        "deterministic_cross_check": "PASS", "records": records}, indent=2) + "\n")


if __name__ == "__main__":
    main()
