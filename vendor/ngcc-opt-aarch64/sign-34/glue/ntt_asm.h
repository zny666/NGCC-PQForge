#ifndef PQF_YY_NTT_ASM_H
#define PQF_YY_NTT_ASM_H
#include <stdint.h>

void yy_ntt_forward(uint32_t *, const uint32_t *, unsigned, uint32_t, uint32_t);
void yy_ntt_inverse(uint32_t *, const uint32_t *, unsigned, uint32_t, uint32_t,
    uint32_t);
/* Pointwise kernels support exact input/output aliasing, not partial overlap.
 * Their counts must be positive multiples of four.
 */
void yy_ntt_mul(uint32_t *, const uint32_t *, const uint32_t *,
    unsigned, uint32_t, uint32_t);
void yy_ntt_mul_normal(uint32_t *, const uint32_t *, const uint32_t *,
    unsigned, uint32_t, uint32_t, uint32_t);
void yy_ntt_muladd(uint32_t *, const uint32_t *, const uint32_t *,
    const uint32_t *, const uint32_t *, unsigned, uint32_t, uint32_t);
void yy_ntt_scale(uint32_t *, unsigned, uint32_t, uint32_t, uint32_t);
#endif
