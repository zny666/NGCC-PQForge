#!/usr/bin/env python3
"""Prepare separately named experimental SM3-wide instances; retain official guards."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

from repair_phoenix_mgf1 import OLD, NEW
from repair_sqi_cleanup import replace_once


EXPANSION = r'''#include <stdint.h>
#include <string.h>
#include "params.h"
#include "context.h"
#include "hash_sm3.h"

/* Fixed labels and BE16 output length bind this independent v1 instance. */
void pqforge_sm3wide_expand(unsigned char *out, const unsigned char digest[32],
                           const char *domain)
{
    static const char prefix[] = "PQForge/Phoenix/SM3Wide/v1/";
    unsigned char input[sizeof(prefix) - 1 + 16 + 2 + 32];
    size_t used = sizeof(prefix) - 1;
    size_t label_len = strlen(domain);
    memcpy(input, prefix, used);
    memcpy(input + used, domain, label_len);
    used += label_len;
    input[used++] = (unsigned char)(SPX_N >> 8);
    input[used++] = (unsigned char)SPX_N;
    memcpy(input + used, digest, 32);
    mgf1_sm3(out, SPX_N, input, used + 32);
}
'''
DECLARATION = '\nvoid pqforge_sm3wide_expand(unsigned char *, const unsigned char[32], const char *);\n'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh trial directory")
    source = a.output / "source"
    shutil.copytree(a.source / "api", source / "api")
    shutil.copytree(a.source / "sign-19", source / "sign-19",
                    ignore=shutil.ignore_patterns("build", "lib", "kat", "results", "src"),
                    symlinks=True)
    base = source / "sign-19/Implementations and Test_Vectors/Implementations/Reference_Implementation"
    ledger, instances = [], []
    for level in ("384f", "384s", "512f", "512s"):
        original = base / f"Phoenix-SM3-{level}"
        name = f"Phoenix-SM3-{level}-PQForge-Wide-v1"
        directory = base / name
        shutil.copytree(original, directory)
        instances.append(name)
        def change(filename, transform):
            path = directory / filename
            before = path.read_bytes()
            after = transform(before.decode()).encode()
            path.write_bytes(after)
            ledger.append({"path": str(path.relative_to(source)),
                           "before_sha256": hashlib.sha256(before).hexdigest(),
                           "after_sha256": hashlib.sha256(after).hexdigest()})
        change("sm3_drng.c", lambda t: replace_once(t, OLD, NEW))
        def api(t):
            guard = """#if SPX_N > SPX_SM3_OUTPUT_BYTES
    /* This reference hash cannot produce a full node; await a specified expansion. */
    return SIG_CRYPTO_FAILED;
#endif"""
            if t.count(guard) != 3:
                raise ValueError("expected three original API guards")
            return t.replace(guard, "/* Independent SM3Wide v1 output expansion is defined. */")
        change("SIG_AlgorithmInstance.c", api)
        def hash_code(t):
            t = replace_once(t, '#include "hash_sm3.h"', '#include "hash_sm3.h"' + DECLARATION)
            t = replace_once(t, "memcpy(out, outbuf, SPX_N);",
                             'pqforge_sm3wide_expand(out, outbuf, "PRF");')
            return replace_once(t, "memcpy(R, buf, SPX_N);",
                                'pqforge_sm3wide_expand(R, buf, "R");')
        change("hash_sm3.c", hash_code)
        def thash(t):
            t = replace_once(t, '#include "hash_sm3.h"', '#include "hash_sm3.h"' + DECLARATION)
            if t.count("memcpy(out, outbuf, SPX_N);") != 2:
                raise ValueError("expected both tree hash output copies")
            return t.replace("memcpy(out, outbuf, SPX_N);",
                             'pqforge_sm3wide_expand(out, outbuf, "THASH");')
        change("thash_sm3_simple.c", thash)
        (directory / "pqforge_sm3wide.c").write_text(EXPANSION)
    makefile = source / "sign-19/Makefile"
    text = makefile.read_text()
    addition = """
# Independent experimental outputs; no inherited 384/512-bit security claim.
define PHX_WIDE
SRCS_Phoenix-SM3-$(1)-PQForge-Wide-v1 := $(PHX_SRCS_SM3) pqforge_sm3wide.c
DEFS_Phoenix-SM3-$(1)-PQForge-Wide-v1 := -DPARAMS=phoenix-sm3-$(1) -DALLOW_DEEP_TREES -DSUBMISSION_DRNG -DPARAMNAME='"Phoenix-SM3-$(1)-PQForge-Wide-v1"'
CFLAGS_Phoenix-SM3-$(1)-PQForge-Wide-v1 := -std=c99
$$(eval $$(call ngcc_instance,Phoenix-SM3-$(1)-PQForge-Wide-v1,$(REF)/Phoenix-SM3-$(1)-PQForge-Wide-v1))
endef
$(foreach l,384f 384s 512f 512s,$(eval $(call PHX_WIDE,$(l))))

"""
    makefile.write_text(replace_once(text, "include ../api/link_finish.mk",
                                    addition + "include ../api/link_finish.mk"))
    report = json.loads(a.build_report.read_text())
    log = a.output / "build.log"
    command = ["make", "libs", "-j1", "CC=clang", "CXX=clang++",
               "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
               "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib",
               f"NGCC_CFLAGS={report['cflags']}", f"NGCC_CXXFLAGS={report['cxxflags']}",
               "LIBS=" + " ".join("lib/lib" + name + ".so" for name in instances)]
    with log.open("w") as out:
        code = subprocess.run(command, cwd=source / "sign-19",
                              stdout=out, stderr=subprocess.STDOUT).returncode
    modules = sorted((source / "sign-19/lib").glob("*.so"))
    (a.output / "build.json").write_text(json.dumps({
        **report, "source_origin": str(a.source.resolve()), "experimental": True,
        "security_claim": "unassessed; SM3 security strength is not increased",
        "candidates": [{"id": "sign-19", "build_exit": code,
                        "libraries": [str(path.resolve()) for path in modules],
                        "log": str(log.resolve())}]}, indent=2) + "\n")
    (a.output / "repair-ledger.json").write_text(json.dumps({"changes": ledger}, indent=2) + "\n")
    print(f"Experimental Phoenix build: exit={code}, modules={len(modules)}", flush=True)
    if code or len(modules) != 4:
        raise SystemExit(code or 1)


if __name__ == "__main__":
    main()
