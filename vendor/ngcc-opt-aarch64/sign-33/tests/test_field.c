#include "../binary_field_asm.h"
#include "gf16.h"
#include "parallel_matrix_op.h"
#include "../field_bridge.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

typedef void (*leaf)(uint8_t *, const uint8_t *, const uint8_t *, size_t);
extern uint64_t pqf_vdoo_check_abi(void (*)(void), const uint64_t *);
#define CHECK(x) do { if (!(x)) { \
    fprintf(stderr, "failure line %d: %s\n", __LINE__, #x); exit(1); \
} } while (0)

static uint32_t rng = 1;
static uint8_t byte(void)
{
    rng ^= rng << 13; rng ^= rng >> 17; rng ^= rng << 5;
    return (uint8_t)rng;
}
static uint8_t product(unsigned a, unsigned b, int field)
{
    if (field == 256) return gf256_mul(a, b);
    uint8_t p = gf16_mul(a & 15, b);
    return field == 16 ? p ^ (gf16_mul(a >> 4, b) << 4) : p;
}
static void table(uint8_t *t, unsigned b, int field)
{
    if (field == 256) pqf_vdoo_table256(t, b);
    else pqf_vdoo_table16(t, b);
}

static void fields(void)
{
    uint8_t t[32], src[256], out[256];
    for (int f = 16; f <= 256; f += 240)
        for (unsigned b = 0; b < (unsigned)f; ++b) {
            table(t, b, f);
            for (unsigned a = 0; a < 256; ++a) src[a] = a;
            pqf_vdoo_scale(out, src, t, 256);
            for (unsigned a = 0; a < 256; ++a)
                CHECK(out[a] == product(a, b, f));
            unsigned inv = f == 16 ? gf16_inv(b) : gf256_inv(b);
            table(t, inv, f);
            src[0] = b;
            pqf_vdoo_scale(out, src, t, 1);
            CHECK((out[0] & (f - 1)) == (b != 0));
            table(t, b, f);
            pqf_vdoo_scale(out, src, t, 1);
            CHECK(out[0] == (f == 16 ? gf16_squ(b) : gf256_squ(b)));
        }
    for (int field = 0; field < 3; ++field) {
        int f = field == 0 ? 16 : field == 1 ? 256 : 0;
        leaf scale = f ? pqf_vdoo_scale : pqf_vdoo_scale_unpacked16;
        leaf madd = f ? pqf_vdoo_madd : pqf_vdoo_madd_unpacked16;
        scale(NULL, NULL, NULL, 0);
        madd(NULL, NULL, NULL, 0);
        for (unsigned b = 0; b < (f == 256 ? 256u : 16u); ++b)
            for (unsigned len = 0; len < 83; ++len) {
                size_t n = len < 81 ? len : len == 81 ? 95 : 195;
                table(t, b, f);
                for (unsigned offset = 0; offset < 16; ++offset) {
                    uint8_t input[240], actual[240], expected[240];
                    for (unsigned k = 0; k < 240; ++k) {
                        input[k] = byte() & (f ? 255 : 15);
                        actual[k] = expected[k] = byte();
                    }
                    for (size_t k = 0; k < n; ++k)
                        expected[offset + k] ^= product(input[offset + k], b, f);
                    madd(actual + offset, input + offset, t, n);
                    CHECK(!memcmp(actual, expected, sizeof(actual)));
                    memcpy(actual, input, sizeof(actual));
                    memcpy(expected, input, sizeof(input));
                    for (size_t k = 0; k < n; ++k)
                        expected[offset + k] = product(input[offset + k], b, f);
                    scale(actual + offset, actual + offset, t, n);
                    CHECK(!memcmp(actual, expected, sizeof(actual)));
                    memcpy(actual, input, sizeof(actual));
                    for (size_t k = 0; k < n; ++k)
                        expected[offset + k] ^= input[offset + k];
                    madd(actual + offset, actual + offset, t, n);
                    CHECK(!memcmp(actual, expected, sizeof(actual)));
                }
            }
    }
}

static void reductions(void)
{
    uint8_t a[7][256], t[7][32], out[256], expected[256];
    const uint8_t *ptr[7];
    pqf_vdoo_reduce(NULL, NULL, NULL, 0, 195);
    pqf_vdoo_reduce(NULL, NULL, NULL, 7, 0);
    pqf_vdoo_reduce64(NULL, NULL, 0, NULL, 0, 128);
    for (int f = 16; f <= 256; f += 240)
        for (unsigned count = 0; count <= 7; ++count)
            for (unsigned n = 0; n <= 195; ++n) {
                for (unsigned k = 0; k < 256; ++k)
                    out[k] = expected[k] = byte();
                for (unsigned j = 0; j < count; ++j) {
                    unsigned b = byte() & (f - 1);
                    table(t[j], b, f); ptr[j] = a[j];
                    for (unsigned k = 0; k < 256; ++k) a[j][k] = byte();
                    for (unsigned k = 0; k < n; ++k)
                        expected[k] ^= product(a[j][k], b, f);
                }
                pqf_vdoo_reduce(out, ptr, &t[0][0], count, n);
                CHECK(!memcmp(out, expected, 256));
                for (unsigned k = 0; k < 256; ++k) out[k] = expected[k] = byte();
                for (unsigned j = 0; j < count; ++j)
                    for (unsigned k = 0; k < (n & ~63u); ++k)
                        expected[k] ^= t[j][a[j][k] & 15] ^ t[j][16 + (a[j][k] >> 4)];
                pqf_vdoo_reduce64(out, &a[0][0], 256, &t[0][0], count, n);
                CHECK(!memcmp(out, expected, 256));
            }
}

static void guards_and_abi(void)
{
    size_t page = (size_t)sysconf(_SC_PAGESIZE);
    uint8_t *maps[3];
    for (unsigned i = 0; i < 3; ++i) {
        maps[i] = mmap(NULL, page * 3, PROT_NONE, MAP_PRIVATE | MAP_ANON, -1, 0);
        CHECK(maps[i] != MAP_FAILED);
        CHECK(!mprotect(maps[i] + page, page, PROT_READ | PROT_WRITE));
    }
    uint8_t *t = maps[2] + page * 2 - 32;
    table(t, 11, 16);
    for (unsigned side = 0; side < 2; ++side)
        for (unsigned n = 0; n <= 195; ++n) {
            uint8_t *d = maps[0] + (side ? page : page * 2 - n);
            uint8_t *s = maps[1] + (side ? page : page * 2 - n);
            memset(d, 0, n); memset(s, 3, n);
            leaf leaves[] = {pqf_vdoo_madd, pqf_vdoo_scale,
                pqf_vdoo_madd_unpacked16, pqf_vdoo_scale_unpacked16};
            uint64_t args[6] = {(uintptr_t)d, (uintptr_t)s, (uintptr_t)t, n, 0, 0};
            for (unsigned i = 0; i < 4; ++i)
                CHECK(!pqf_vdoo_check_abi((void (*)(void))leaves[i], args));
            pqf_vdoo_xor(d, s, n);
            const uint8_t *ptr[] = {s};
            uint64_t gather[6] = {(uintptr_t)d, (uintptr_t)ptr, (uintptr_t)t, 1, n, 0};
            CHECK(!pqf_vdoo_check_abi((void (*)(void))pqf_vdoo_reduce, gather));
            uint64_t strided[6] = {(uintptr_t)d, (uintptr_t)s, n, (uintptr_t)t, 1, n};
            CHECK(!pqf_vdoo_check_abi((void (*)(void))pqf_vdoo_reduce64, strided));
        }
    uint64_t setup[6] = {(uintptr_t)t, 255, 0, 0, 0, 0};
    CHECK(!pqf_vdoo_check_abi((void (*)(void))pqf_vdoo_table16, setup));
    CHECK(!pqf_vdoo_check_abi((void (*)(void))pqf_vdoo_table256, setup));
    uint64_t xorargs[6] = {(uintptr_t)(maps[0] + page), (uintptr_t)(maps[1] + page), 195};
    CHECK(!pqf_vdoo_check_abi((void (*)(void))pqf_vdoo_xor, xorargs));
    for (unsigned i = 0; i < 3; ++i) CHECK(!munmap(maps[i], page * 3));
}

static void matrices(void)
{
    /* Independent scalar oracle, including nonzero accumulators and packed
     * B-column padding. All six exported layout contracts are covered. */
    for (int f = 16; f <= 256; f += 240)
        for (unsigned inner = 1; inner <= 7; ++inner)
            for (unsigned layout = 0; layout < 6; ++layout)
                for (unsigned size = 0; size < 6; ++size) {
                    unsigned lengths[] = {1, 3, 35, 64, 95, 195};
                    unsigned bytes = lengths[size], height = layout < 3 ? inner : 5;
                    unsigned width = 3, stride = inner + 3;
                    uint8_t a[7 * 7 * 195], b[7 * 7 * 195];
                    uint8_t c[7 * 3 * 195 + 16], expected[sizeof(c)];
                    for (size_t k = 0; k < sizeof(a); ++k) a[k] = byte();
                    for (size_t k = 0; k < sizeof(b); ++k) b[k] = byte();
                    for (size_t k = 0; k < sizeof(c); ++k) c[k] = expected[k] = byte();
                    for (unsigned i = 0; i < height; ++i)
                        for (unsigned j = 0; j < width; ++j)
                            for (unsigned k = 0; k < inner; ++k) {
                                if ((layout == 0 && k < i) || (layout == 1 && k > i) ||
                                    (layout == 2 && k == i)) continue;
                                size_t idx;
                                if (layout < 3) {
                                    unsigned r = layout == 0 ? i : layout == 1 ? k : (i < k ? i : k);
                                    unsigned s = layout == 0 ? k : layout == 1 ? i : (i < k ? k : i);
                                    idx = (size_t)r * inner + s - r * (r + 1) / 2;
                                } else idx = layout == 4 ? i + k * height : i * inner + k;
                                unsigned scalar = layout == 5 ?
                                    (f == 16 ? gf16v_get_ele(a + i * stride, k) : a[i * stride + k]) :
                                    (f == 16 ? gf16v_get_ele(b + j * stride, k) : b[j * stride + k]);
                                const uint8_t *src = layout == 5 ? b + k * width * bytes + j * bytes :
                                    a + idx * bytes;
                                for (unsigned q = 0; q < bytes; ++q)
                                    expected[(i * width + j) * bytes + q] ^= product(src[q], scalar, f);
                            }
#define CALL(field) do { \
    if (layout == 0) batch_trimat_madd_##field(c,a,b,inner,stride,width,bytes); \
    if (layout == 1) batch_trimatTr_madd_##field(c,a,b,inner,stride,width,bytes); \
    if (layout == 2) batch_2trimat_madd_##field(c,a,b,inner,stride,width,bytes); \
    if (layout == 3) batch_mat_madd_##field(c,a,height,b,inner,stride,width,bytes); \
    if (layout == 4) batch_bmatTr_madd_##field(c,a,height,b,inner,stride,width,bytes); \
    if (layout == 5) batch_matTr_madd_##field(c,a,inner,stride,height,b,width,bytes); \
} while (0)
                    if (f == 16) CALL(gf16); else CALL(gf256);
                    CHECK(!memcmp(c, expected, sizeof(c)));
                }
}

static void matvecs(void)
{
    for (unsigned rows = 1; rows <= 17; ++rows)
        for (unsigned cols = 1; cols <= 7; ++cols) {
            unsigned stride = (rows + VDOO_ELEMS_PER_BYTE - 1) / VDOO_ELEMS_PER_BYTE;
            uint8_t a[7 * 17], b[7], out[32], expected[32];
            for (size_t k = 0; k < sizeof(a); ++k) a[k] = byte();
            for (size_t k = 0; k < sizeof(b); ++k) b[k] = byte();
            memset(out, 0xa5, sizeof(out));
            memset(expected, 0xa5, sizeof(expected));
            memset(expected, 0, stride);
            for (unsigned r = 0; r < rows; ++r) {
                uint8_t value = 0;
                for (unsigned c = 0; c < cols; ++c)
                    value ^= gfv_mul(gfv_get_ele(a + c * stride, r), gfv_get_ele(b, c));
                gfv_set_ele(expected, r, value);
            }
            pqf_matvec(out, a, b, rows, cols, stride);
            CHECK(!memcmp(out, expected, sizeof(out)));
        }
    batch_trimat_madd_gf16(NULL, NULL, NULL, 0, 0, 3, 35);
    batch_trimat_madd_gf256(NULL, NULL, NULL, 3, 3, 0, 195);
    batch_matTr_madd_gf16(NULL, NULL, 3, 2, 3, NULL, 0, 35);
    batch_matTr_madd_gf256(NULL, NULL, 0, 0, 3, NULL, 3, 195);
}

int main(void)
{
    fields(); reductions(); guards_and_abi(); matrices(); matvecs();
    puts("native tower products, leaves, reductions, layouts, guards and ABI: PASS");
    return 0;
}
