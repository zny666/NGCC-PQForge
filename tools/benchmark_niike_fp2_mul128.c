/* Isolated NIIKE-lv128 component benchmark: always twelve paired batches.
 * SPDX-License-Identifier: Apache-2.0
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#include <time.h>

typedef struct { uint64_t re[5], im[5]; } fp2;
typedef void (*mul_fn)(fp2 *, const fp2 *, const fp2 *);
enum { CASES = 1024, SAMPLES = 12 };
static fp2 a[CASES], b[CASES], out[2][CASES];
static uint64_t state = UINT64_C(0x6e69696b653132);
static volatile uint64_t checksum;
static uint64_t rng(void)
{
    state ^= state << 13;
    state ^= state >> 7;
    state ^= state << 17;
    return state;
}
static uint64_t now(clockid_t clock)
{
    struct timespec t;
    if (clock_gettime(clock, &t)) abort();
    return (uint64_t)t.tv_sec*UINT64_C(1000000000)+t.tv_nsec;
}
static void fill(uint64_t x[5])
{
    for (unsigned j = 0; j < 4; j++) x[j] = rng()&UINT64_C(0xfffffffffffff);
    x[4] = rng()%UINT64_C(0x53d1c0debdc0);
}
int main(int argc, char **argv)
{
    if (argc != 4) {
        fprintf(stderr, "usage: %s reference.so component.dylib output.json\n", argv[0]);
        return 2;
    }
    void *handles[2] = {dlopen(argv[1], RTLD_NOW|RTLD_LOCAL),
                       dlopen(argv[2], RTLD_NOW|RTLD_LOCAL)};
    if (!handles[0] || !handles[1]) {
        fprintf(stderr, "%s\n", dlerror());
        return 2;
    }
    mul_fn fn[2] = {(mul_fn)dlsym(handles[0], "fp2_mul"),
                   (mul_fn)dlsym(handles[1], "pqf_niike_fp2_mul128")};
    if (!fn[0] || !fn[1]) return 2;
    for (unsigned k = 0; k < CASES; k++) {
        fill(a[k].re); fill(a[k].im); fill(b[k].re); fill(b[k].im);
    }
    memset(&a[0], 0, sizeof(fp2)); memset(&b[0], 0, sizeof(fp2));
    memset(&a[1], 0, sizeof(fp2)); a[1].re[0] = 1;
    const uint64_t p[5] = {UINT64_C(0xc4d86fc6efff7), UINT64_C(0x42a9f26f65995),
        UINT64_C(0x8d21a078008f6), UINT64_C(0xc1ba3edd76014), UINT64_C(0x53d1c0debdc0)};
    memcpy(a[2].re, p, sizeof p); memcpy(a[2].im, p, sizeof p);
    a[2].re[0]--; a[2].im[0]--;
    for (unsigned j = 0; j < 5; j++) a[3].re[j] = a[3].im[j] = 2*p[j];
    a[3].re[0]--; a[3].im[0]--;
    for (unsigned j = 0; j < 4; j++) {
        a[3].re[j+1] += a[3].re[j]>>52; a[3].re[j]&=UINT64_C(0xfffffffffffff);
        a[3].im[j+1] += a[3].im[j]>>52; a[3].im[j]&=UINT64_C(0xfffffffffffff);
    }
    /* Output and exact-alias checks belong to this component benchmark. */
    for (unsigned k = 0; k < CASES; k++) {
        fn[0](&out[0][k], &a[k], &b[k]);
        fn[1](&out[1][k], &a[k], &b[k]);
        if (memcmp(&out[0][k], &out[1][k], sizeof(fp2))) return 3;
        for (unsigned mode = 0; mode < 3; mode++) {
            fp2 x[2] = {a[k], a[k]}, y[2] = {b[k], b[k]};
            for (unsigned s = 0; s < 2; s++) {
                if (mode == 0) fn[s](&x[s], &x[s], &y[s]);
                if (mode == 1) fn[s](&y[s], &x[s], &y[s]);
                if (mode == 2) fn[s](&x[s], &x[s], &x[s]);
            }
            if (memcmp(x, x+1, sizeof(fp2)) || memcmp(y, y+1, sizeof(fp2))) return 3;
        }
    }
    uint64_t wall[2][SAMPLES], cpu[2][SAMPLES];
    for (unsigned sample = 0; sample < SAMPLES; sample++) {
        for (unsigned order = 0; order < 2; order++) {
            unsigned s = (sample+order)&1;
            uint64_t c = now(CLOCK_PROCESS_CPUTIME_ID), w = now(CLOCK_MONOTONIC_RAW);
            for (unsigned k = 0; k < CASES; k++) fn[s](&out[s][k], &a[k], &b[k]);
            wall[s][sample] = now(CLOCK_MONOTONIC_RAW)-w;
            cpu[s][sample] = now(CLOCK_PROCESS_CPUTIME_ID)-c;
            checksum ^= out[s][sample].re[0];
        }
        if (memcmp(out[0], out[1], sizeof out[0])) return 3;
    }
    FILE *f = fopen(argv[3], "w");
    if (!f) return 4;
    fprintf(f, "{\"parameter\":\"NIIKE-lv128\",\"component\":\"fp2_mul\","
        "\"validation\":\"pass\",\"cases\":1024,\"samples_per_side\":12,"
        "\"calls_per_sample\":1024,\"seed\":\"0x6e69696b653132\","
        "\"exact_alias_checks\":3072,\"wall_batch_ns\":[");
    for (unsigned s = 0; s < 2; s++) {
        fprintf(f, "%s[", s?",":"");
        for (unsigned j = 0; j < SAMPLES; j++)
            fprintf(f, "%s%llu", j?",":"", (unsigned long long)wall[s][j]);
        fprintf(f, "]");
    }
    fprintf(f, "],\"cpu_batch_ns\":[");
    for (unsigned s = 0; s < 2; s++) {
        fprintf(f, "%s[", s?",":"");
        for (unsigned j = 0; j < SAMPLES; j++)
            fprintf(f, "%s%llu", j?",":"", (unsigned long long)cpu[s][j]);
        fprintf(f, "]");
    }
    fprintf(f, "]}\n");
    if (fclose(f)) return 4;
    dlclose(handles[0]); dlclose(handles[1]);
    return 0;
}
