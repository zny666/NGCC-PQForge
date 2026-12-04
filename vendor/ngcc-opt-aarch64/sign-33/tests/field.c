#include "../binary_field_asm.h"
#include "../../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/gf16.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

extern size_t pqf_vdoo_test_abi(void *, size_t, size_t, size_t, size_t, size_t, size_t);
typedef void (*leaf)(uint8_t *, const uint8_t *, const uint8_t *, size_t);
static uint32_t state = 0x73513491;
static uint8_t random_byte(void)
{
    state ^= state << 13;
    state ^= state >> 17;
    state ^= state << 5;
    return state;
}
static uint8_t product(unsigned mode, uint8_t a, uint8_t b)
{
    if (mode == 0) return gf16_mul(a & 15, b) | (gf16_mul(a >> 4, b) << 4);
    if (mode == 1) return gf256_mul(a, b);
    return gf16_mul(a & 15, b);
}

static void fields(void)
{
    uint8_t table[32], a[256], d[256];
    for (unsigned i = 0; i < 256; ++i) a[i] = i;
    for (unsigned mode = 0; mode < 3; ++mode) {
        unsigned q = mode == 1 ? 256 : 16;
        leaf scale = mode == 2 ? pqf_vdoo_scale_unpacked16 : pqf_vdoo_scale;
        for (unsigned b = 0; b < q; ++b) {
            if (mode == 1) pqf_vdoo_table256(table, b);
            else pqf_vdoo_table16(table, b);
            for (unsigned i = 0; i < 16; ++i) {
                assert(table[i] == product(mode == 2 ? 0 : mode, i, b));
                assert(table[16 + i] == product(mode == 1 ? 1 : 0, i << 4, b));
            }
            scale(d, a, table, 256);
            for (unsigned i = 0; i < 256; ++i) assert(d[i] == product(mode, a[i], b));
        }
    }
    /* Square and inverse identities evaluated through the native assembly maps. */
    for (unsigned q = 16; q <= 256; q *= 16) {
        for (unsigned a0 = 0; a0 < q; ++a0) {
            uint8_t a1 = a0, d1;
            if (q == 16) pqf_vdoo_table16(table, a0);
            else pqf_vdoo_table256(table, a0);
            pqf_vdoo_scale(&d1, &a1, table, 1);
            assert(d1 == (q == 16 ? gf16_squ(a0) : gf256_squ(a0)));
            unsigned inv = q == 16 ? gf16_inv(a0) : gf256_inv(a0);
            if (q == 16) pqf_vdoo_table16(table, inv);
            else pqf_vdoo_table256(table, inv);
            pqf_vdoo_scale(&d1, &a1, table, 1);
            assert(d1 == !!a0);
        }
    }
}

static void boundaries(void)
{
    size_t page = (size_t)sysconf(_SC_PAGESIZE);
    uint8_t *srcmap = mmap(NULL, page * 3, PROT_NONE, MAP_PRIVATE | MAP_ANON, -1, 0);
    uint8_t *dstmap = mmap(NULL, page * 3, PROT_NONE, MAP_PRIVATE | MAP_ANON, -1, 0);
    assert(srcmap != MAP_FAILED && dstmap != MAP_FAILED);
    assert(!mprotect(srcmap + page, page, PROT_READ | PROT_WRITE));
    assert(!mprotect(dstmap + page, page, PROT_READ | PROT_WRITE));
    size_t lengths[88];
    for (size_t i = 0; i <= 80; ++i) lengths[i] = i;
    size_t extra[] = {95, 195, 300, 455, 64, 128, 256};
    memcpy(lengths + 81, extra, sizeof(extra));
    for (unsigned mode = 0; mode < 3; ++mode)
        for (size_t li = 0; li < 88; ++li)
            for (unsigned side = 0; side < 2; ++side)
                for (unsigned alias = 0; alias < 2; ++alias)
                    for (unsigned add = 0; add < 2; ++add) {
                        size_t n = lengths[li];
                        uint8_t *src = srcmap + page + (side ? page - n : 0);
                        uint8_t *dst = alias ? src : dstmap + page + (side ? page - n : 0);
                        uint8_t expected[455], table[32];
                        unsigned b = mode == 1 ? random_byte() : random_byte() & 15;
                        for (size_t k = 0; k < n; ++k) src[k] = random_byte();
                        if (!alias)
                            for (size_t k = 0; k < n; ++k) dst[k] = random_byte();
                        for (size_t k = 0; k < n; ++k)
                            expected[k] = product(mode, src[k], b) ^ (add ? dst[k] : 0);
                        if (mode == 1) pqf_vdoo_table256(table, b);
                        else pqf_vdoo_table16(table, b);
                        leaf f = mode == 2 ?
                            (add ? pqf_vdoo_madd_unpacked16 : pqf_vdoo_scale_unpacked16) :
                            (add ? pqf_vdoo_madd : pqf_vdoo_scale);
                        uint8_t before = 0, after = 0;
                        if (side) before = dst[-1] = 0xa7;
                        else after = dst[n] = 0x6d;
                        assert(!pqf_vdoo_test_abi((void *)f, (size_t)dst, (size_t)src,
                                                  (size_t)table, n, 0, 0));
                        assert(!memcmp(dst, expected, n));
                        if (side) assert(dst[-1] == before);
                        else assert(dst[n] == after);
                    }
    for (unsigned mode = 0; mode < 2; ++mode)
        for (size_t li = 0; li < 88; ++li)
            for (unsigned side = 0; side < 2; ++side) {
                size_t n = lengths[li], bulk = n & ~(size_t)63;
                uint8_t *src = srcmap + page + (side ? page - n : 0);
                uint8_t *dst = dstmap + page + (side ? page - n : 0);
                uint8_t table[32], expected[455];
                unsigned b = mode ? random_byte() : random_byte() & 15;
                if (mode) pqf_vdoo_table256(table, b);
                else pqf_vdoo_table16(table, b);
                for (size_t k = 0; k < n; ++k) {
                    src[k] = random_byte();
                    dst[k] = random_byte();
                    expected[k] = dst[k] ^ product(mode, src[k], b);
                }
                const uint8_t *ptrs[] = {src};
                if (side) dst[-1] = 0xa7;
                else dst[n] = 0x6d;
                pqf_vdoo_reduce(dst, ptrs, table, 1, n);
                assert(!memcmp(dst, expected, n));
                for (size_t k = 0; k < n; ++k)
                    dst[k] ^= product(mode, src[k], b);
                pqf_vdoo_reduce64(dst, src, n, table, 1, bulk);
                ptrs[0] = src + bulk;
                pqf_vdoo_reduce(dst + bulk, ptrs, table, 1, n - bulk);
                assert(!memcmp(dst, expected, n));
                for (size_t k = 0; k < n; ++k) expected[k] = dst[k] ^ src[k];
                pqf_vdoo_xor(dst, src, n);
                assert(!memcmp(dst, expected, n));
                pqf_vdoo_xor(dst, dst, n);
                for (size_t k = 0; k < n; ++k) assert(!dst[k]);
                if (side) assert(dst[-1] == 0xa7);
                else assert(dst[n] == 0x6d);
            }
    /* Empty calls must permit null data/table pointers. */
    pqf_vdoo_madd(NULL, NULL, NULL, 0);
    pqf_vdoo_scale(NULL, NULL, NULL, 0);
    pqf_vdoo_madd_unpacked16(NULL, NULL, NULL, 0);
    pqf_vdoo_scale_unpacked16(NULL, NULL, NULL, 0);
    pqf_vdoo_xor(NULL, NULL, 0);
    pqf_vdoo_reduce(NULL, NULL, NULL, 0, 195);
    pqf_vdoo_reduce(NULL, NULL, NULL, 1, 0);
    pqf_vdoo_reduce64(NULL, NULL, 0, NULL, 0, 195);
    pqf_vdoo_reduce64(NULL, NULL, 0, NULL, 1, 0);
    assert(!munmap(srcmap, page * 3));
    assert(!munmap(dstmap, page * 3));
}

static void reductions(void)
{
    uint8_t a[9][208], tables[9 * 32], c[208], expected[208];
    const uint8_t *ptrs[9];
    for (unsigned mode = 0; mode < 2; ++mode)
        for (size_t n = 0; n <= 195; ++n)
            for (size_t count = 0; count <= 9; ++count) {
                for (size_t j = 0; j < sizeof(c); ++j) c[j] = expected[j] = random_byte();
                for (size_t k = 0; k < count; ++k) {
                    uint8_t b = mode ? random_byte() : random_byte() & 15;
                    if (mode) pqf_vdoo_table256(tables + k * 32, b);
                    else pqf_vdoo_table16(tables + k * 32, b);
                    ptrs[k] = a[k];
                    for (size_t j = 0; j < n; ++j) {
                        a[k][j] = random_byte();
                        expected[j] ^= product(mode, a[k][j], b);
                    }
                }
                assert(!pqf_vdoo_test_abi((void *)pqf_vdoo_reduce, (size_t)c,
                                          (size_t)ptrs, (size_t)tables, count, n, 0));
                assert(!memcmp(c, expected, sizeof(c)));
                /* reduce64 owns the full tiles only; pointer kernel owns tail. */
                for (size_t j = 0; j < n; ++j)
                    for (size_t k = 0; k < count; ++k) {
                        uint8_t *t = tables + k * 32;
                        c[j] ^= t[a[k][j] & 15] ^ t[16 + (a[k][j] >> 4)];
                    }
                size_t bulk = n & ~(size_t)63;
                assert(!pqf_vdoo_test_abi((void *)pqf_vdoo_reduce64, (size_t)c,
                                          (size_t)a, sizeof(a[0]), (size_t)tables, count, bulk));
                for (size_t k = 0; k < count; ++k) ptrs[k] = a[k] + bulk;
                pqf_vdoo_reduce(c + bulk, ptrs, tables, count, n - bulk);
                assert(!memcmp(c, expected, sizeof(c)));
            }
    uint8_t t[32];
    assert(!pqf_vdoo_test_abi((void *)pqf_vdoo_table16, (size_t)t, 15, 0, 0, 0, 0));
    assert(!pqf_vdoo_test_abi((void *)pqf_vdoo_table256, (size_t)t, 255, 0, 0, 0, 0));
    memset(c, 0x57, sizeof(c));
    memset(a[0], 0x9a, sizeof(a[0]));
    assert(!pqf_vdoo_test_abi((void *)pqf_vdoo_xor, (size_t)c, (size_t)a[0], 195, 0, 0, 0));
    for (size_t j = 0; j < 195; ++j) assert(c[j] == (0x57 ^ 0x9a));
    for (size_t j = 195; j < sizeof(c); ++j) assert(c[j] == 0x57);
}

int main(void)
{
    fields();
    boundaries();
    reductions();
    puts("PASS native tower products/squares/inverses, aliases/tails/guards, reductions and ABI");
    return 0;
}
