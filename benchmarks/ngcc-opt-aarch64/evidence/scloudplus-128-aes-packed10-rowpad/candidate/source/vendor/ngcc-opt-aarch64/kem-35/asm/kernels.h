#ifndef PQFORGE_SCLOUD_ASM_KERNELS_H
#define PQFORGE_SCLOUD_ASM_KERNELS_H
#include <stddef.h>
#include <stdint.h>

/* All strides are bytes. K is a positive multiple of four. */
void pqf_scloud_gemm4x8(uint16_t *c, const uint16_t *a,
                      const uint16_t *b, size_t k, size_t a_stride,
                      size_t b_stride, size_t c_stride);
/* n is a positive multiple of sixteen; rows is an 8 by n matrix. */
void pqf_scloud_sa2(uint16_t *c0, uint16_t *c1, const uint16_t *rows,
                   const uint16_t *s0, const uint16_t *s1, size_t n);
#endif
