#!/usr/bin/env python3
"""Parent-only validation: compile isolated reference/overlay kernels, then compare."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess


def function(text, name):
    match = re.search(r"\n" + re.escape(name) + r"\s*\(", text)
    if match is None:
        raise ValueError(f"function missing: {name}")
    start = text.rfind("\nstatic", 0, match.start())
    brace = text.index("{", match.end())
    depth = 1
    end = brace + 1
    while depth:
        depth += (text[end] == "{") - (text[end] == "}")
        end += 1
    return text[start:end]


HARNESS = r"""
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
extern void pqf_ctl_row_i64(int64_t *, const int64_t *, int64_t, size_t);
extern void pqf_ctl_row_i32(int64_t *, const int32_t *, int32_t, size_t);
extern void pqf_ctl_mul_ones_i64(int64_t *, const int64_t *, size_t);
static int allocation_fails;
static void *test_calloc(size_t n, size_t s) {
    return allocation_fails ? NULL : calloc(n, s);
}
#define calloc test_calloc
"""

MAIN = r"""
static uint64_t state = 0x6e74727512345678ULL;
static uint64_t rnd(void) {
    state ^= state << 13; state ^= state >> 7; state ^= state << 17;
    return state;
}
static void equal(const void *a, const void *b, size_t bytes,
                  const char *what, size_t n) {
    if (memcmp(a, b, bytes)) {
        fprintf(stderr, "FAIL %s n=%zu\n", what, n); exit(1);
    }
}
static void check(size_t n, unsigned mode) {
    size_t bytes = (n + 2) * sizeof(int64_t);
    int64_t *aa = malloc(bytes), *bb = malloc(bytes);
    int64_t *rr = malloc(bytes), *oo = malloc(bytes);
    int32_t *a32 = malloc((n + 2) * sizeof(int32_t));
    int32_t *b32 = malloc((n + 2) * sizeof(int32_t));
    int32_t *r32 = malloc((n + 2) * sizeof(int32_t));
    int32_t *o32 = malloc((n + 2) * sizeof(int32_t));
    if (!aa || !bb || !rr || !oo || !a32 || !b32 || !r32 || !o32) exit(2);
    int64_t *a = aa + 1, *b = bb + 1, *r = rr + 1, *o = oo + 1;
    for (size_t i = 0; i < n; ++i) {
        a[i] = mode == 0 ? (int64_t)(rnd() % 65537) - 32768
             : mode == 1 ? (int64_t)rnd() : (i == n / 2 ? -1 : 0);
        b[i] = mode == 0 ? (int64_t)(rnd() % 4294967296ULL) - 2147483648LL
             : mode == 1 ? (int64_t)rnd() : 1;
        a32[i + 1] = mode == 2 ? (i == n / 2 ? 3328 : 0) : rnd() % 3329;
        b32[i + 1] = rnd() % 3329;
    }
    if (mode == 1 && n) { a[0] = INT64_MIN; b[0] = INT64_MAX; }
    rr[0] = oo[0] = rr[n + 1] = oo[n + 1] = 0x1122334455667788LL;
    ref_poly_mul_negacyclic_i64(r, a, b, n);
    opt_poly_mul_negacyclic_i64(o, a, b, n);
    equal(rr, oo, bytes, "i64 convolution and canaries", n);
    for (size_t i = 0; i < n; ++i) b[i] = 1;
    ref_poly_mul_negacyclic_i64(r, a, b, n);
    pqf_ctl_mul_ones_i64(o, a, n);
    equal(rr, oo, bytes, "ones convolution and canaries", n);
    memcpy(o, a, n * sizeof(*o));
    pqf_ctl_mul_ones_i64(o, o, n);
    equal(r, o, n * sizeof(*o), "ones in-place", n);
    for (size_t i = 0; i < n; ++i) r[i] = o[i] = (int64_t)rnd();
    pqf_ctl_row_i64(o, a, INT64_MIN, n);
    for (size_t i = 0; i < n; ++i) r[i] += a[i] * INT64_MIN;
    equal(rr, oo, bytes, "i64 row accumulator", n);
    for (size_t i = 0; i < n; ++i) a32[i + 1] = (int32_t)rnd();
    pqf_ctl_row_i32(o, a32 + 1, INT32_MIN, n);
    for (size_t i = 0; i < n; ++i) r[i] += (int64_t)a32[i + 1] * INT32_MIN;
    equal(rr, oo, bytes, "signed i32 row accumulator", n);
    for (size_t i = 0; i < n; ++i) a32[i + 1] = mode == 2
        ? (i == n / 2 ? 3328 : 0) : rnd() % 3329;
    r32[0] = o32[0] = r32[n + 1] = o32[n + 1] = 0x12345678;
    ref_poly_mul_negacyclic_mod3329(r32 + 1, a32 + 1, b32 + 1, n);
    opt_poly_mul_negacyclic_mod3329(o32 + 1, a32 + 1, b32 + 1, n);
    equal(r32, o32, (n + 2) * sizeof(int32_t), "mod3329 and canaries", n);
    memcpy(o32 + 1, a32 + 1, n * sizeof(int32_t));
    opt_poly_mul_negacyclic_mod3329(o32 + 1, o32 + 1, b32 + 1, n);
    equal(r32 + 1, o32 + 1, n * sizeof(int32_t), "mod3329 d==a", n);
    memcpy(o32 + 1, b32 + 1, n * sizeof(int32_t));
    opt_poly_mul_negacyclic_mod3329(o32 + 1, a32 + 1, o32 + 1, n);
    equal(r32 + 1, o32 + 1, n * sizeof(int32_t), "mod3329 d==b", n);
    ref_poly_mul_negacyclic_mod3329(r32 + 1, a32 + 1, a32 + 1, n);
    memcpy(o32 + 1, a32 + 1, n * sizeof(int32_t));
    opt_poly_mul_negacyclic_mod3329(o32 + 1, o32 + 1, o32 + 1, n);
    equal(r32 + 1, o32 + 1, n * sizeof(int32_t), "mod3329 all aliases", n);
    allocation_fails = 1;
    ref_poly_mul_negacyclic_mod3329(r32 + 1, a32 + 1, b32 + 1, n);
    opt_poly_mul_negacyclic_mod3329(o32 + 1, a32 + 1, b32 + 1, n);
    equal(r32, o32, (n + 2) * sizeof(int32_t), "allocation failure", n);
    allocation_fails = 0;
    free(aa); free(bb); free(rr); free(oo);
    free(a32); free(b32); free(r32); free(o32);
}
int main(void) {
    static const size_t sizes[] = {0,1,2,3,4,5,7,8,9,15,16,17,31,32,33,
                                   127,128,129,511,512,1024,2048};
    for (size_t i = 0; i < sizeof(sizes)/sizeof(sizes[0]); ++i)
        for (unsigned mode = 0; mode < 3; ++mode) check(sizes[i], mode);
    {
        int8_t f[2048], g[2048];
        int16_t F[2048], G[2048], c[2048];
        int32_t w[2048];
        uint8_t ref_bits[256], opt_bits[256];
        for (unsigned mode = 0; mode < 3; ++mode) {
            for (size_t i = 0; i < 2048; ++i) {
                f[i] = (int8_t)rnd(); g[i] = (int8_t)rnd();
                F[i] = (int16_t)rnd(); G[i] = (int16_t)rnd();
                c[i] = mode == 0 ? (int16_t)((int)(rnd() % 417) - 208)
                                : (int16_t)rnd();
                w[i] = (int32_t)rnd();
            }
            int a = ref_ctl_decrypt_3329_exact(ref_bits, c, f, g, F, G, w, 11);
            int b = opt_ctl_decrypt_3329_exact(opt_bits, c, f, g, F, G, w, 11);
            if (a != b || !a) exit(1);
            equal(ref_bits, opt_bits, sizeof(ref_bits), "exact decode bits", 2048);
        }
        allocation_fails = 0;
        if (ref_ctl_decrypt_3329_exact(ref_bits, c, f, g, F, G, w, 10) !=
            opt_ctl_decrypt_3329_exact(opt_bits, c, f, g, F, G, w, 10)) exit(1);
    }
    puts("PASS CTL independent reference/assembly/glue differential");
    return 0;
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("/Users/bytedance/dev/PQForge"))
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--execute", action="store_true",
                        help="explicit parent authorization to compile and run")
    parser.add_argument("--cc", default="clang")
    args = parser.parse_args()
    if not args.execute:
        parser.error("this script compiles/runs; parent must pass --execute")
    repo = args.repo.resolve()
    work = args.work.resolve()
    if work.is_relative_to(repo):
        parser.error("--work must be outside repository")
    reference = repo / ("vendor/ngcc/kem-12/Implementations and Test_Vectors/"
                        "KEM-CTL-x86-Reference_Implementation/crypto_kem/"
                        "Implementations/CTL-3329-2048/kem3329.c")
    overlay = repo / "vendor/ngcc-opt-aarch64/kem-12"
    if hashlib.sha256(reference.read_bytes()).hexdigest() != (
            "aff9c1a14b8ccac2eb3765a3e01197f36b1783085eca7c4caa7dc86aab7c8712"):
        raise ValueError("reference kem3329.c differs from the static review baseline")
    ref = reference.read_text()
    opt = (overlay / "glue/common/kem3329.inc").read_text()
    source = HARNESS + function(ref, "mod3329") + function(ref, "center_mod_i64")
    for prefix, text in (("ref_", ref), ("opt_", opt)):
        if prefix == "opt_" and re.search(r"\nctl_mul_linear_i64\s*\(", text):
            source += function(text, "ctl_mul_linear_i64")
        for name in ("poly_mul_negacyclic_i64", "poly_mul_negacyclic_mod3329"):
            source += re.sub(r"\b" + name + r"\b", prefix + name, function(text, name))
        decode = function(text, "ctl_decrypt_3329_exact")
        for name in ("ctl_decrypt_3329_exact", "poly_mul_negacyclic_i64"):
            decode = re.sub(r"\b" + name + r"\b", prefix + name, decode)
        source += decode
    work.mkdir(parents=True, exist_ok=True)
    (work / "differential.c").write_text(source + MAIN)
    binary = work / "differential"
    command = [args.cc, "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
               str(work / "differential.c"), str(overlay / "asm/poly.S"),
               "-o", str(binary)]
    subprocess.run(command, check=True)
    subprocess.run([str(binary)], check=True)


if __name__ == "__main__":
    main()
