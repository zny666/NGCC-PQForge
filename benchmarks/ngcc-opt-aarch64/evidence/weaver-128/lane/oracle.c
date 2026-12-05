#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "ntt.h"

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "FAIL line %d case %u\n", __LINE__, cases); exit(1); } } while (0)
static unsigned int cases;
static uint32_t state = 0x31415926;
static uint32_t next(void) { state ^= state << 13; state ^= state >> 17; state ^= state << 5; return state; }
static int16_t wrap(int64_t x)
{
    uint16_t u = (uint16_t)x;
    return u < 32768 ? (int16_t)u : (int16_t)((int32_t)u - 65536);
}
/* Solve the divisible-by-65536 quotient independently of QINV. */
static int16_t product(int16_t a, int16_t b)
{
    int64_t p = (int64_t)a * b;
    int64_t t = ((p % 65536 + 65536) % 65536 * 62209) % 65536;
    if (t >= 32768) t -= 65536;
    CHECK((p - t * 3329) % 65536 == 0);
    int16_t out = wrap((p - t * 3329) / 65536);
    CHECK(((int64_t)out * 65536 - p) % 3329 == 0);
    return out;
}
static unsigned int reverse7(unsigned int x)
{
    unsigned int out = 0;
    for (unsigned int i = 0; i < 7; ++i) { out = out * 2 + (x & 1); x >>= 1; }
    return out;
}
static int16_t roots[128];
static void oracle(int16_t *r)
{
    unsigned int k = 1;
    for (unsigned int len = 64; len; len /= 2)
        for (unsigned int s = 0; s < 128; s += 2 * len) {
            int16_t z = roots[k++];
            for (unsigned int j = s; j < s + len; ++j) {
                int16_t a = r[j], t = product(z, r[j + len]);
                r[j] = wrap((int32_t)a + t);
                r[j + len] = wrap((int32_t)a - t);
            }
        }
}
int main(void)
{
    for (unsigned int i = 0; i < 128; ++i) {
        int32_t x = 2285;
        for (unsigned int j = 0; j < reverse7(i); ++j) x = x * 17 % 3329;
        roots[i] = x > 1664 ? x - 3329 : x;
        CHECK(roots[i] == zetas[i]);
    }
    const int16_t edges[] = {-32768, -32767, -26632, -6658, -3330, -3329, -1665,
        -1, 0, 1, 1664, 3328, 3329, 3330, 4095, 6658, 26632, 32767};
    for (unsigned int off = 0; off < 16; off += 2)
        for (unsigned int kind = 0; kind < 1074; ++kind) {
            _Alignas(16) unsigned char buf[320], expected[320];
            memset(buf, 0xa5, sizeof(buf));
            int16_t *r = (int16_t *)(buf + 16 + off);
            for (unsigned int j = 0; j < 128; ++j)
                r[j] = kind < 18 ? edges[kind] :
                    kind < 36 ? edges[(j + kind) % 18] :
                    kind < 50 ? (int16_t)((int32_t)(next() % 8191) - 4095) : wrap(next());
            memcpy(expected, buf, sizeof(buf));
            oracle((int16_t *)(expected + 16 + off));
            ntt(r);
            ++cases;
            CHECK(memcmp(buf, expected, sizeof(buf)) == 0);
        }
    /* Basis-vector evaluations directly check the mathematical transform. */
    for (unsigned int pos = 0; pos < 128; ++pos) {
        int16_t r[128] = {0};
        r[pos] = 1;
        ntt(r);
        for (unsigned int j = 0; j < 128; ++j) {
            int32_t root = 1, power = 1;
            for (unsigned int k = 0; k < 2 * reverse7(j) + 1; ++k) root = root * 17 % 3329;
            for (unsigned int k = 0; k < pos; ++k) power = power * root % 3329;
            CHECK((r[j] % 3329 + 3329) % 3329 == power);
        }
        ++cases;
    }
    printf("PASS %u exact arithmetic cases; independent generated roots, quotient oracle, full int16/noncanonical, 2-byte alignments, in-place alias and guards; 128 basis DFT checks\n", cases);
    return 0;
}
