#ifndef PQF_VDOO_FIELD_BRIDGE_H
#define PQF_VDOO_FIELD_BRIDGE_H
#include <string.h>
#include "../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/gf_config.h"
#include "binary_field_asm.h"
#if VDOO_Q == 16
#define pqf_table pqf_vdoo_table16
#define pqf_madd pqf_vdoo_madd16
#define pqf_row_madd pqf_vdoo_madd_unpacked16
#define pqf_row_scale pqf_vdoo_scale_unpacked16
#else
#define pqf_table pqf_vdoo_table256
#define pqf_madd pqf_vdoo_madd256
#define pqf_row_madd pqf_vdoo_madd
#define pqf_row_scale pqf_vdoo_scale
#endif
static inline void pqf_matvec(uint8_t *d, const uint8_t *a, const uint8_t *b,
                              unsigned rows, unsigned cols, unsigned stride)
{
    memset(d, 0, stride);
    if (!cols || !stride) return;
    uint8_t tables[(size_t)cols * 32];
    const uint8_t *sources[cols];
    size_t bulk = stride & ~(size_t)63;
    for (unsigned k = 0; k < cols; ++k) {
        pqf_table(tables + (size_t)k * 32, gfv_get_ele(b, k));
        sources[k] = a + (size_t)k * stride + bulk;
    }
    pqf_vdoo_reduce64(d, a, stride, tables, cols, bulk);
    pqf_vdoo_reduce(d + bulk, sources, tables, cols, stride - bulk);
#if VDOO_Q == 16
    if (rows & 1) d[rows >> 1] &= 15;
#else
    (void)rows;
#endif
}
#endif
