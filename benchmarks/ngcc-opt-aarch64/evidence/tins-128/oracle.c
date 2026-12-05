#include "ff_arith.h"
#include <assert.h>
#include <string.h>

static uint32_t rng = 0x31415926;
static uint16_t random16(void) {
    rng ^= rng << 13; rng ^= rng >> 17; rng ^= rng << 5;
    return (uint16_t)rng;
}

/* Build output one bit plane at a time, including bits outside GF12. */
static void oracle(uint16_t *out, const uint16_t *in, const unsigned char *b, int n, uint16_t c) {
    for (int k = 0; k < n; ++k) {
        uint16_t value = 0;
        unsigned selected = (b[k / 8] / (1u << (7 - k % 8))) % 2;
        for (unsigned plane = 0; plane < 16; ++plane) {
            unsigned bit = (in[k] >> plane) & 1;
            bit = (bit + selected * ((c >> plane) & 1)) % 2;
            value |= bit << plane;
        }
        out[k] = value;
    }
}

int main(int argc, char **argv) {
    const int dims[] = {-1, 0, 1, 7, 8, 9, 15, 16, 17, 137, 138, 139, 276};
    const uint16_t cs[] = {0, 1, 2, 0x800, 0xfff, 0xffff};
    unsigned cases = 0, aliases = 0;
    ff12b_cond_add(NULL, NULL, -1, 1);
    ff12b_cond_add(NULL, NULL, 0, 1);
    for (unsigned d = 0; d < sizeof(dims)/sizeof(*dims); ++d)
    for (unsigned pattern = 0; pattern < 256; ++pattern)
    for (unsigned ci = 0; ci < sizeof(cs)/sizeof(*cs); ++ci) {
        int n = dims[d], size = n > 0 ? n : 0;
        uint16_t *a = malloc((size + 2) * sizeof(*a));
        uint16_t *expected = malloc((size + 2) * sizeof(*a));
        unsigned char *b = malloc((size + 7) / 8 + 2);
        assert(a && expected && b);
        for (int i = 0; i < size + 2; ++i) a[i] = random16();
        memset(b, pattern, (size + 7) / 8 + 2);
        memcpy(expected, a, (size + 2) * sizeof(*a));
        oracle(expected + 1, a + 1, b + 1, n, cs[ci]);
        ff12b_cond_add(a + 1, b + 1, n, cs[ci]);
        assert(!memcmp(a, expected, (size + 2) * sizeof(*a)));
        for (int i = 0; i < (size + 7) / 8 + 2; ++i) assert(b[i] == pattern);
        free(a); free(expected); free(b); ++cases;
    }
    for (int n = 1; n <= 139; ++n)
    for (int offset = -20; offset <= 280; ++offset) {
        uint16_t storage[384], expected[384];
        unsigned char *raw = (unsigned char *)storage, *eraw = (unsigned char *)expected;
        for (unsigned i = 0; i < sizeof(storage)/sizeof(*storage); ++i) storage[i] = random16();
        memcpy(expected, storage, sizeof(storage));
        uint16_t *a = storage + 32, *e = expected + 32;
        unsigned char *b = raw + 64 + offset, *eb = eraw + 64 + offset;
        uint16_t c = random16();
        for (int i = 0; i < n; ++i)
            if ((eb[i / 8] >> (7 - i % 8)) & 1) e[i] ^= c;
        ff12b_cond_add(a, b, n, c);
        assert(!memcmp(storage, expected, sizeof(storage)));
        ++aliases;
    }
    printf("PASS independent bit-plane cases=%u sequential overlap/boundary cases=%u null nonpositive=2 canaries=PASS\n", cases, aliases);
    if (argc > 1) {
        FILE *marker = fopen(argv[1], "w");
        assert(marker);
        fprintf(marker, "PASS cases=%u aliases=%u\n", cases, aliases);
        assert(!fclose(marker));
    }
    return 0;
}
