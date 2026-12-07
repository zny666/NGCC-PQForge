/* SPDX-License-Identifier: Apache-2.0
 * Derived from the submitted SQIsign/OSIDH-LD Fp2 implementation.
 * Preserve field representation and operand order; shorten parity extraction
 * and batch-inversion storage. Included after the parameter field helpers.
 */
#define fp2_sqrt pqf_reference_fp2_sqrt
#define fp2_batched_inv pqf_reference_fp2_batched_inv
#if PQF_NIIKE_LIMBS == 5
#include "../../ngcc/kex-08/Implementations and Test_Vectors/Implementations/Reference_Implementation/NIIKE-lv128/gf/fp2.c"
#elif PQF_NIIKE_LIMBS == 9
#include "../../ngcc/kex-08/Implementations and Test_Vectors/Implementations/Reference_Implementation/NIIKE-lv256/gf/fp2.c"
#else
#error unsupported NIIKE limb count
#endif
#undef fp2_sqrt
#undef fp2_batched_inv

/* fp_encode first calls redc, then emits the bytes. Its low bit suffices here. */
static inline uint32_t pqf_parity(const fp_t *a)
{
    spint canonical[Nlimbs];
    redc(*a, canonical);
    return -((uint32_t)canonical[0] & 1);
}

void fp2_sqrt(fp2_t *a)
{
    fp_t x0, x1, t0, t1;
    fp_sqr(&x0, &(a->re));
    fp_sqr(&x1, &(a->im));
    fp_add(&x0, &x0, &x1);
    fp_sqrt(&x0);
    fp_select(&x0, &x0, &(a->re), fp_is_zero_mask(&(a->im)));
    fp_add(&x0, &x0, &(a->re));
    fp_add(&t0, &x0, &x0);
    fp_exp3div4(&x1, &t0);
    fp_mul(&x0, &x0, &x1);
    fp_mul(&x1, &x1, &(a->im));
    fp_add(&t1, &x0, &x0);
    fp_sqr(&t1, &t1);
    fp_sub(&t0, &t0, &t1);
    uint32_t f = fp_is_zero_mask(&t0);
    fp_neg(&t1, &x0);
    fp_copy(&t0, &x1);
    fp_select(&t0, &t0, &x0, f);
    fp_select(&t1, &t1, &x1, f);
    uint32_t t0_is_zero = fp_is_zero_mask(&t0);
    uint32_t t0_is_odd = pqf_parity(&t0);
    uint32_t t1_is_odd = pqf_parity(&t1);
    uint32_t negate_output = t0_is_odd | (t0_is_zero & t1_is_odd);
    fp_neg(&x0, &t0);
    fp_select(&(a->re), &t0, &x0, negate_output);
    fp_neg(&x0, &t1);
    fp_select(&(a->im), &t1, &x0, negate_output);
}

void fp2_batched_inv(fp2_t *x, int len)
{
    fp2_t prefix[len], inverse, next;
    fp2_copy(&prefix[0], &x[0]);
    for (int i = 1; i < len; i++)
        fp2_mul(&prefix[i], &prefix[i - 1], &x[i]);
    fp2_copy(&inverse, &prefix[len - 1]);
    fp2_inv(&inverse);
    for (int i = len - 1; i > 0; i--) {
        /* Save the next inverse before overwriting the original factor. */
        fp2_mul(&next, &inverse, &x[i]);
        fp2_mul(&x[i], &prefix[i - 1], &inverse);
        fp2_copy(&inverse, &next);
    }
    fp2_copy(&x[0], &inverse);
}
