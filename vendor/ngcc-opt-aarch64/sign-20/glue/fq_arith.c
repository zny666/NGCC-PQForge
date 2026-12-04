/* QingLuan F_127 arithmetic; the reduction is the submission's Barrett rule. */
#include "fq_arith.h"
#include <string.h>

_Static_assert(PARAM_Q == 127 && sizeof(fq_t) == 1, "byte F_127");

uint32_t pqf_qing_dot(const uint8_t *, const uint8_t *, size_t);
void pqf_qing_dot4(uint32_t [4], const uint8_t *, const uint8_t *, size_t);

fq_t fq_add(fq_t a, fq_t b)
{
    uint32_t sum = (uint32_t)a + b;
    uint32_t reduced = sum - PARAM_Q;
    uint32_t mask = (uint32_t)(-(int32_t)(reduced >> 31));
    return (fq_t)((reduced & ~mask) | (sum & mask));
}

fq_t fq_sub(fq_t a, fq_t b)
{
    int32_t diff = (int32_t)a - b;
    int32_t mask = diff >> 31;
    return (fq_t)(diff + (PARAM_Q & mask));
}

fq_t fq_mul(fq_t a, fq_t b)
{
    uint32_t n = (uint32_t)a * b;
    uint32_t q_hat = (n * (uint32_t)BARRETT_M) >> BARRETT_K;
    uint32_t r = n - q_hat * (uint32_t)PARAM_Q;
    uint32_t reduced = r - (uint32_t)PARAM_Q;
    uint32_t mask = (uint32_t)(-(int32_t)(reduced >> 31));
    return (fq_t)((reduced & ~mask) | (r & mask));
}

fq_t fq_neg(fq_t a)
{
    uint32_t v = a;
    uint32_t mask = (uint32_t)(-((v | (uint32_t)(-(int32_t)v)) >> 31));
    return (fq_t)(((uint32_t)PARAM_Q - v) & mask);
}

void fq_vec_add(fq_t *out, const fq_t *a, const fq_t *b, size_t len)
{
    for (size_t i = 0; i < len; ++i) out[i] = fq_add(a[i], b[i]);
}

void fq_vec_sub(fq_t *out, const fq_t *a, const fq_t *b, size_t len)
{
    for (size_t i = 0; i < len; ++i) out[i] = fq_sub(a[i], b[i]);
}

static fq_t reduce_sum(uint64_t sum)
{
    uint64_t q_hat = (sum * 33818640ULL) >> 32;
    uint32_t r = (uint32_t)(sum - q_hat * (uint64_t)PARAM_Q);
    uint32_t reduced = r - (uint32_t)PARAM_Q;
    uint32_t mask = (uint32_t)(-(int32_t)(reduced >> 31));
    return (fq_t)((reduced & ~mask) | (r & mask));
}

static int overlaps(const void *a, size_t alen, const void *b, size_t blen)
{
    if (!alen || !blen) return 0;
    uintptr_t ap = (uintptr_t)a, bp = (uintptr_t)b;
    return ap <= bp ? bp - ap < alen : ap - bp < blen;
}

fq_t fq_vec_inner(const fq_t *a, const fq_t *b, size_t len)
{
    /* 512 * 255^2 < 2^32, even for noncanonical byte inputs. */
    if (len <= 512) return reduce_sum(pqf_qing_dot(a, b, len));
    uint64_t sum = 0;
    for (size_t i = 0; i < len; ++i) sum += (uint64_t)a[i] * b[i];
    return reduce_sum(sum);
}

void fq_mat_vec_mul(fq_t *out, const fq_t *M, const fq_t *v,
                    size_t rows, size_t cols)
{
    size_t row = 0;
    /* Aliasing callers retain the reference's sequential row updates. */
    if (cols <= 512 && !overlaps(out, rows, v, cols) &&
        !overlaps(out, rows, M, rows * cols)) {
        for (; rows - row >= 4; row += 4) {
            uint32_t sums[4];
            pqf_qing_dot4(sums, M + row * cols, v, cols);
            for (unsigned i = 0; i < 4; ++i)
                out[row + i] = reduce_sum(sums[i]);
        }
    }
    for (; row < rows; ++row)
        out[row] = fq_vec_inner(M + row * cols, v, cols);
}

void fq_vec_zero(fq_t *v, size_t len)
{
    memset(v, 0, len * sizeof(fq_t));
}

void fq_vec_copy(fq_t *dst, const fq_t *src, size_t len)
{
    memcpy(dst, src, len * sizeof(fq_t));
}
