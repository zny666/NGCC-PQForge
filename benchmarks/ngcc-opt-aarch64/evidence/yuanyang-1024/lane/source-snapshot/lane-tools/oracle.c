#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <unistd.h>
#include "candidate/project/vendor/ngcc-opt-aarch64/kem-40/glue/ntt1024.c"

static uint64_t state = 0x1743389;
static unsigned long checks, kernels, forwards, aliases;
static uint32_t rnd(void) {
    state ^= state << 13; state ^= state >> 7; state ^= state << 17;
    return state % 2147352577u;
}
static uint32_t mul(uint32_t a, uint32_t b) {
    return (uint64_t)a * b % 2147352577u;
}
static uint32_t power(uint32_t a, uint32_t n) {
    uint32_t b = 1;
    for (; n; n >>= 1, a = mul(a, a)) if (n & 1) b = mul(b, a);
    return b;
}
static uint32_t root(unsigned x) {
    unsigned rev = 0;
    for (unsigned j = 0; j < 10; j++, x >>= 1) rev = (rev << 1) | (x & 1);
    return power(power(1543607367, 2), rev);
}
static void eq(uint32_t a, uint32_t b) { assert(a == b); checks++; }
static void scalar_forward(uint32_t *a, unsigned n) {
    for (unsigned m = 1; m < n; m *= 2) {
        unsigned ht = n / (2 * m);
        for (unsigned i = 0; i < m; i++) {
            uint32_t s = root(m + i);
            for (unsigned j = 2 * ht * i; j < 2 * ht * i + ht; j++) {
                uint32_t u = a[j], v = mul(a[j + ht], s);
                a[j] = ((uint64_t)u + v) % QNTT;
                a[j + ht] = ((uint64_t)u + QNTT - v) % QNTT;
            }
        }
    }
}
static void kernel_case(uint32_t *a, uint32_t *b, unsigned n, uint32_t s, unsigned pattern) {
    uint32_t ea[512], eb[512];
    const uint32_t edge[] = {0, 1, QNTT/2, QNTT/2+1, QNTT-2, QNTT-1};
    uint32_t ir = power((uint64_t)0x100000000ull % QNTT, QNTT-2);
    for (unsigned i = 0; i < n; i++) {
        a[i] = pattern < 36 ? edge[pattern/6] : rnd();
        b[i] = pattern < 36 ? edge[pattern%6] : rnd();
        uint32_t v = mul(mul(b[i], s), ir);
        ea[i] = ((uint64_t)a[i] + v) % QNTT;
        eb[i] = ((uint64_t)a[i] + QNTT - v) % QNTT;
    }
    yy1024_forward4(a, b, n, s);
    for (unsigned i = 0; i < n; i++) { eq(a[i], ea[i]); eq(b[i], eb[i]); }
    kernels++;
}
int main(void) {
    uint32_t r = (uint64_t)0x100000000ull % QNTT;
    eq(power(1543607367, 2), 1606082042);
    eq(power(1606082042, 1024), QNTT-1);
    for (unsigned i = 1; i < 1024; i++) eq(qntt_GMb[i], mul(root(i), r));
    unsigned char aa[2176], bb[2176];
    const uint32_t roots[] = {0, 1, QNTT/2, QNTT-2, QNTT-1};
    for (unsigned n = 4; n <= 512; n *= 2)
    for (unsigned off = 0; off < 16; off += 4)
    for (unsigned s = 0; s < 8; s++)
    for (unsigned p = 0; p < 44; p++) {
        memset(aa, 0xA5, sizeof aa); memset(bb, 0xA5, sizeof bb);
        uint32_t *a = (void *)(aa+32+off), *b = (void *)(bb+32+off);
        kernel_case(a, b, n, s < 5 ? roots[s] : rnd(), p);
        for (unsigned i = 0; i < sizeof aa; i++) if (i < 32+off || i >= 32+off+4*n) {
            eq(aa[i], 0xA5); eq(bb[i], 0xA5);
        }
    }
    long page = sysconf(_SC_PAGESIZE);
    void *map = mmap(NULL, 6*page, PROT_NONE, MAP_PRIVATE|MAP_ANON, -1, 0);
    assert(map != MAP_FAILED);
    assert(!mprotect((char *)map+page, page, PROT_READ|PROT_WRITE));
    assert(!mprotect((char *)map+4*page, page, PROT_READ|PROT_WRITE));
    for (unsigned n = 4; n <= 512; n *= 2)
    for (unsigned end = 0; end < 2; end++) {
        uint32_t *a = (void *)((char *)map+page+(end ? page-4*n : 0));
        uint32_t *b = (void *)((char *)map+4*page+(end ? page-4*n : 0));
        kernel_case(a, b, n, rnd(), 40);
    }
    assert(!munmap(map, 6*page));
    for (unsigned logn = 1; logn <= 10; logn++)
    for (unsigned p = 0; p < 64; p++) {
        uint32_t a[1026], b[1024], c[1024], d[1024], expected[1024];
        unsigned n = 1u << logn;
        a[0] = a[n+1] = 0xA5A5A5A5;
        for (unsigned i = 0; i < n; i++) b[i] = a[i+1] = p < 6 ? roots[p%5] : rnd();
        scalar_forward(b, n);
        qntt_forward_partial(a+1, logn);
        for (unsigned i = 0; i < n; i++) eq(a[i+1], b[i]);
        eq(a[0], 0xA5A5A5A5); eq(a[n+1], 0xA5A5A5A5); forwards++;
        for (unsigned i = 0; i < n; i++) {
            c[i] = rnd(); d[i] = rnd(); expected[i] = mul(c[i], d[i]);
        }
        qntt_pointwise_mul_to_partial(b, c, d, logn);
        for (unsigned i = 0; i < n; i++) eq(b[i], expected[i]);
        qntt_pointwise_mul_to_partial(c, c, d, logn);
        for (unsigned i = 0; i < n; i++) eq(c[i], expected[i]);
        for (unsigned i = 0; i < n; i++) { c[i] = rnd(); expected[i] = mul(c[i], d[i]); }
        qntt_pointwise_mul_to_partial(d, c, d, logn);
        for (unsigned i = 0; i < n; i++) eq(d[i], expected[i]);
        for (unsigned i = 0; i < n; i++) { c[i] = rnd(); expected[i] = mul(c[i], c[i]); }
        qntt_pointwise_mul_to_partial(c, c, c, logn);
        for (unsigned i = 0; i < n; i++) eq(c[i], expected[i]);
        aliases += 4;
        if (logn == 10) {
            for (unsigned i = 0; i < n; i++) c[i] = d[i] = rnd();
            qntt_forward(c); qntt_inverse_partial(c, 0, logn);
            for (unsigned i = 0; i < n; i++)
                eq(c[i], d[i] > QNTT_HALF ? d[i]-QNTT : d[i]);
        }
    }
    printf("{\"status\":\"PASS\",\"scalar_checks\":%lu,\"kernel_cases\":%lu,"
           "\"partial_forward_cases\":%lu,\"pointwise_alias_cases\":%lu,"
           "\"oracle\":\"uint64 modulo, Fermat inverseR, independently generated zeta^2 bitrev10 roots\","
           "\"sanitizer_scope\":\"ASAN+UBSAN C oracle and full glue; assembly uninstrumented; guards and protected pages\"}\n",
           checks, kernels, forwards, aliases);
}
