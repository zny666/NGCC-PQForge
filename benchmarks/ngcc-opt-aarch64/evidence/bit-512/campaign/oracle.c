#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
void bit512_forward_block(int32_t *, int32_t *, int, int);
void bit512_inverse_block(int32_t *, int32_t *, int, int);
static uint32_t rng = 0x512b17;
static uint32_t next(void) {
    rng ^= rng << 13; rng ^= rng >> 17; rng ^= rng << 5;
    return rng;
}
static int mod(int64_t x) {
    int r = (int)(x % 25601);
    return r < 0 ? r + 25601 : r;
}
/* Ordinary modular division model, independently derived R^-1 mod q. */
static int multiply(int a, int b) { return mod((int64_t)a * b * 2494); }
static uint64_t cases;
static void check(int inverse, int count, int root, int bound, int pattern) {
    _Alignas(16) unsigned char storage[2 * 512 * 4 + 64];
    memset(storage, 0xa5, sizeof storage);
    int32_t *u = (int32_t *)(storage + 20), *v = u + count;
    int32_t want_u[512], want_v[512];
    for (int i = 0; i < count; ++i) {
        int a = pattern == 0 ? 0 : pattern == 1 ? bound - 1 : next() % bound;
        int b = pattern == 0 ? bound - 1 : pattern == 1 ? 0 : next() % bound;
        u[i] = a; v[i] = b;
        if (inverse) {
            want_u[i] = a + b; want_v[i] = multiply(a - b, root);
        } else {
            int z = multiply(b, root);
            want_u[i] = a + z; want_v[i] = a - z + 25601;
        }
    }
    (inverse ? bit512_inverse_block : bit512_forward_block)(u, v, root, count);
    assert(!memcmp(u, want_u, count * sizeof *u));
    assert(!memcmp(v, want_v, count * sizeof *v));
    for (int i = 0; i < 20; ++i) assert(storage[i] == 0xa5);
    for (unsigned i = 20 + 8 * count; i < sizeof storage; ++i) assert(storage[i] == 0xa5);
    cases += count;
}
int main(void) {
    assert(mod(INT64_C(4294967296) * 2494) == 1);
    for (int inverse = 0; inverse < 2; ++inverse)
        for (int layer = 0; layer < 9; ++layer) {
            int bound = inverse ? (1 << layer) * 25601 : (layer + 1) * 25601;
            for (int root = 0; root < 25601; ++root)
                for (int pattern = 0; pattern < 3; ++pattern)
                    check(inverse, 8, root, bound, pattern);
            for (int count = 16; count <= 512; count *= 2)
                for (int sample = 0; sample < 256; ++sample)
                    check(inverse, count, next() % 25601, bound, 2);
        }
    printf("PASS independent radix2^32 q25601 signed butterfly: %llu lanes; all roots and 9 layer bounds; guards and 4-byte offsets\n",
           (unsigned long long)cases);
}
