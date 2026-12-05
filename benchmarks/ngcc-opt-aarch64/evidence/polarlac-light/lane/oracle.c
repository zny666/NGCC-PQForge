#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "ntt.h"

extern void pqf_butterfly(int16_t *, int16_t *, unsigned, int16_t, unsigned);

static int16_t wrap(int32_t x)
{
    uint32_t lo = (uint32_t)x & 65535;
    return (int16_t)(lo < 32768 ? (int32_t)lo : (int32_t)lo - 65536);
}

/* Integer quotient oracle, no Montgomery bit shifts or vector operations. */
static int16_t product(int16_t a, int16_t b)
{
    int64_t p = (int32_t)a * (int32_t)b;
    int64_t u = wrap((int32_t)(p * -255));
    int64_t n = p - 257 * u;
    assert(n % 65536 == 0);
    return wrap((int32_t)(n / 65536));
}

static int16_t root(unsigned k)
{
    unsigned exponent = 0, value = 1;
    for (unsigned i = 0; i < 7; ++i) {
        exponent = 2 * exponent + (k & 1);
        k >>= 1;
    }
    for (unsigned i = 0; i < exponent; ++i)
        value = value * 3 % 257;
    return (int16_t)value;
}

static void transform(int16_t *a, unsigned inverse)
{
    unsigned k = inverse ? 0 : 1;
    for (unsigned stage = 0; stage < 7; ++stage) {
        unsigned len = inverse ? 2U << stage : 128U >> stage;
        for (unsigned start = 0; start < 256; start += 2 * len) {
            int16_t z = inverse ? 257 - root(127 - k++) : root(k++);
            for (unsigned j = start; j < start + len; ++j) {
                int16_t lo = a[j], hi = a[j + len];
                if (inverse) {
                    a[j] = wrap((int32_t)lo + hi);
                    a[j + len] = product(z, wrap((int32_t)lo - hi));
                } else {
                    int16_t t = product(z, hi);
                    a[j] = wrap((int32_t)lo + t);
                    a[j + len] = wrap((int32_t)lo - t);
                }
            }
        }
    }
    if (inverse)
        for (unsigned j = 0; j < 256; ++j)
            a[j] = product(a[j], 255);
}

int main(void)
{
    uint32_t state = 0x756ab431;
    unsigned cases = 0, butterflies = 0;
    int16_t storage[280], expected[256];
    const int16_t edges[] = {-32768, -32767, -257, -256, -1, 0, 1, 256, 257, 32766, 32767};
    for (unsigned inv = 0; inv < 2; ++inv) {
        for (unsigned offset = 0; offset < 8; ++offset) {
            for (unsigned c = 0; c < 512; ++c) {
                for (unsigned i = 0; i < 280; ++i) storage[i] = 12345;
                int16_t *a = storage + 8 + offset;
                for (unsigned j = 0; j < 256; ++j) {
                    state ^= state << 13; state ^= state >> 17; state ^= state << 5;
                    a[j] = c < 11 ? edges[c] : wrap((int32_t)(state & 65535));
                }
                memcpy(expected, a, sizeof(expected));
                transform(expected, inv);
                if (inv) mq_poly_intt(a); else mq_poly_ntt(a);
                assert(!memcmp(a, expected, sizeof(expected)));
                for (unsigned j = 0; j < 8 + offset; ++j) assert(storage[j] == 12345);
                for (unsigned j = 264 + offset; j < 280; ++j) assert(storage[j] == 12345);
                ++cases;
            }
        }
        for (unsigned n = 0; n <= 17; ++n) {
            for (unsigned c = 0; c < 65536; c += 8) {
                int16_t lo[21], hi[21], elo[21], ehi[21];
                int16_t z = root((c / 8) % 128);
                for (unsigned j = 0; j < 21; ++j) {
                    lo[j] = edges[(c + j) % 11];
                    hi[j] = wrap((int32_t)(c + j));
                }
                memcpy(elo, lo, sizeof(lo)); memcpy(ehi, hi, sizeof(hi));
                for (unsigned j = 0; j < n; ++j) {
                    if (inv) {
                        elo[j + 1] = wrap((int32_t)lo[j + 1] + hi[j + 1]);
                        ehi[j + 1] = product(z, wrap((int32_t)lo[j + 1] - hi[j + 1]));
                    } else {
                        int16_t t = product(z, hi[j + 1]);
                        elo[j + 1] = wrap((int32_t)lo[j + 1] + t);
                        ehi[j + 1] = wrap((int32_t)lo[j + 1] - t);
                    }
                }
                pqf_butterfly(lo + 1, hi + 1, n, z, inv);
                assert(!memcmp(lo, elo, sizeof(lo)) && !memcmp(hi, ehi, sizeof(hi)));
                ++butterflies;
            }
        }
    }
    printf("PASS polynomial_cases=%u butterfly_cases=%u main_completed=1\n", cases, butterflies);
    return 0;
}
