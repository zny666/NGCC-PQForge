#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "../prime_field_asm.h"

static void products(uint32_t q) {
    uint16_t src[8], dst[8];
    for (uint32_t a = 0; a < q; a++) {
        for (uint32_t b = 0; b < q; b += 8) {
            for (int j = 0; j < 8; j++) src[j] = (b + j) % q;
            pqf_uvw_scale(dst, src, 8, a, q);
            for (int j = 0; j < 8; j++) assert(dst[j] == a * src[j] % q);
        }
    }
}

static void rows(uint32_t q) {
    uint16_t src[3415], dst[3415], copy[3415];
    uint32_t a32[3415];
    uint64_t a64[3415];
    for (size_t n = 0; n <= 3412; n++) {
        for (size_t j = 0; j < n + 2; j++) {
            src[j] = (j * 43 + n * 29) % q;
            copy[j] = dst[j] = (j * 79 + n * 11) % q;
            a32[j] = UINT32_MAX - j;
            a64[j] = UINT64_MAX - j;
        }
        uint32_t a = n % q, b = (n * 7) % q;
        pqf_uvw_combine(dst + 1, src + 1, n, a, b, q);
        for (size_t j = 1; j <= n; j++)
            assert(dst[j] == (a * copy[j] % q + q - b * src[j] % q) % q);
        assert(dst[0] == copy[0] && dst[n + 1] == copy[n + 1]);
        memcpy(dst, copy, sizeof(dst));
        pqf_uvw_submul(dst + 1, src + 1, n, b, q);
        for (size_t j = 1; j <= n; j++)
            assert(dst[j] == (copy[j] + q - b * src[j] % q) % q);
        pqf_uvw_addmul(dst + 1, src + 1, n, b, q);
        assert(!memcmp(dst, copy, (n + 2) * sizeof(*dst)));
        pqf_uvw_combine(dst + 1, dst + 1, n, a, b, q);
        for (size_t j = 1; j <= n; j++)
            assert(dst[j] == (a * copy[j] % q + q - b * copy[j] % q) % q);
        memcpy(dst, copy, sizeof(dst));
        pqf_uvw_scale(dst + 1, dst + 1, n, a, q);
        for (size_t j = 1; j <= n; j++) assert(dst[j] == a * copy[j] % q);
        uint64_t dot = 0;
        for (size_t j = 0; j < n; j++) dot += (uint32_t)src[j] * copy[j];
        assert(pqf_uvw_dot(src, copy, n, q) == dot % q);
        pqf_uvw_acc32(a32, src, n, a);
        pqf_uvw_acc64(a64, src, n, a);
        for (size_t j = 0; j < n; j++) {
            assert(a32[j] == (uint32_t)(UINT32_MAX - (uint32_t)j + a * src[j]));
            assert(a64[j] == UINT64_MAX - j + (uint64_t)a * src[j]);
        }
    }
}

static void boundaries(uint32_t q) {
    size_t page = (size_t)sysconf(_SC_PAGESIZE);
    uint8_t *p = mmap(NULL, page * 2, PROT_READ | PROT_WRITE,
                      MAP_PRIVATE | MAP_ANON, -1, 0);
    assert(p != MAP_FAILED);
    assert(!mprotect(p + page, page, PROT_NONE));
    for (size_t n = 0; n < 80; n++) {
        uint16_t *tail = (uint16_t *)(p + page) - n;
        for (size_t i = 0; i < n; i++) tail[i] = q - 1;
        pqf_uvw_scale(tail, tail, n, q - 1, q);
        pqf_uvw_combine(tail, tail, n, 0, 0, q);
        pqf_uvw_addmul(tail, tail, n, q - 1, q);
        pqf_uvw_submul(tail, tail, n, q - 1, q);
        assert(pqf_uvw_dot(tail, tail, n, q) == 0);
        uint16_t c[3] = {q - 1, 1, q - 1};
        pqf_uvw_horner(tail, tail, n, c, 3, q);
        for (size_t i = 0; i < n; i++) assert(tail[i] == q - 1);
    }
    assert(!munmap(p, page * 2));
}

static void evaluation(uint32_t q) {
    uint16_t points[41], coeff[37], out[41];
    for (size_t j = 0; j < 41; j++) points[j] = (j * 97) % q;
    for (size_t j = 0; j < 37; j++) coeff[j] = (j * 71) % q;
    for (size_t n = 0; n <= 41; n++)
        for (size_t degree = 0; degree <= 37; degree++) {
            pqf_uvw_horner(out, points, n, coeff, degree, q);
            for (size_t j = 0; j < n; j++) {
                uint32_t v = 0;
                for (size_t k = degree; k > 0; k--)
                    v = (v * points[j] + coeff[k - 1]) % q;
                assert(out[j] == v);
            }
        }
}

extern int pqf_uvw_test_abi(void (*callback)(void));
static void abi_callback(void) {
    uint16_t a[17] = {1}, b[17] = {2}, c[3] = {1, 2, 3};
    uint32_t s32[17] = {0};
    uint64_t s64[17] = {0};
    pqf_uvw_scale(a, b, 17, 7, 1709);
    pqf_uvw_submul(a, b, 17, 7, 1709);
    pqf_uvw_addmul(a, b, 17, 7, 1709);
    pqf_uvw_combine(a, b, 17, 9, 7, 1709);
    (void)pqf_uvw_dot(a, b, 17, 1709);
    pqf_uvw_acc32(s32, a, 17, 7);
    pqf_uvw_acc64(s64, a, 17, 7);
    pqf_uvw_horner(a, b, 17, c, 3, 1709);
}

int main(void) {
    assert(pqf_uvw_test_abi(abi_callback) == 0);
    const uint32_t primes[] = {433, 857, 1709};
    for (size_t j = 0; j < 3; j++) {
        products(primes[j]);
        rows(primes[j]);
        boundaries(primes[j]);
        evaluation(primes[j]);
    }
    puts("UVW prime leaves: products, rows, aliases, bounds, accumulators, Horner");
    return 0;
}
