#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

void bit256_forward_block(int16_t *, int16_t *, int, int, int);
void bit256_inverse_block(int16_t *, int16_t *, int, int, int);

static uint32_t rng = 0x72a541;
static unsigned next(void) {
    rng ^= rng << 13; rng ^= rng >> 17; rng ^= rng << 5;
    return rng;
}
/* Independent modular oracle: R inverse is 900 mod q. */
static int mod(int64_t x) {
    int r = (int)(x % 7681);
    return r < 0 ? r + 7681 : r;
}
static int multiply(int a, int b) {
    return mod((int64_t)a * b * 900);
}
static unsigned long cases;
static void check(int inverse, int reduce, int count, int twiddle, int layer, int pattern) {
    unsigned char storage[2 * 256 * 2 + 64];
    memset(storage, 0xa5, sizeof storage);
    int16_t *u = (int16_t *)(storage + 18);
    int16_t *v = u + count;
    int16_t want_u[256], want_v[256];
    for (int i = 0; i < count; ++i) {
        int maxu = inverse ? (layer == 1 ? 7681 : 15362) : layer * 7681;
        int maxv = inverse ? 7681 : layer * 7681;
        int a = pattern == 0 ? 0 : pattern == 1 ? maxu - 1 : next() % maxu;
        int b = pattern == 0 ? maxv - 1 : pattern == 1 ? 0 : next() % maxv;
        u[i] = a; v[i] = b;
        if (inverse) {
            want_u[i] = reduce ? mod(a + b) : a + b;
            want_v[i] = multiply(a - b + 15362, twiddle);
        } else {
            int z = multiply(b, twiddle);
            want_u[i] = reduce ? mod(a + z) : a + z;
            want_v[i] = reduce ? mod(a - z + 7681) : a - z + 7681;
        }
    }
    (inverse ? bit256_inverse_block : bit256_forward_block)(u, v, twiddle, count, reduce);
    assert(!memcmp(u, want_u, count * 2));
    assert(!memcmp(v, want_v, count * 2));
    for (int i = 0; i < 18; ++i) assert(storage[i] == 0xa5);
    for (unsigned i = 18 + 4 * count; i < sizeof storage; ++i) assert(storage[i] == 0xa5);
    cases += count;
}
int main(void) {
    /* Verify the inverse used by the mathematical oracle. */
    assert(mod(INT64_C(65536) * 900) == 1);
    for (int inverse = 0; inverse < 2; ++inverse)
        for (int reduce = 0; reduce < 2; ++reduce)
            for (int layer = 1; layer <= (inverse ? 2 : 3); ++layer)
                for (int count = 8; count <= 256; count *= 2)
                    for (int s = 0; s < 7681; ++s)
                        for (int pattern = 0; pattern < 3; ++pattern)
                            check(inverse, reduce, count, s, layer, pattern);
    printf("PASS independent modular butterfly oracle: %lu lanes; all 7681 twiddles; guards, 2-byte alignment; main completed\n", cases);
    return 0;
}
