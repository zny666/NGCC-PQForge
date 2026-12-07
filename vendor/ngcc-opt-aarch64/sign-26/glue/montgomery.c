#include <fp.h>
#include <gmp.h>

#if NWORDS_FIELD != 4
extern const uint64_t p[NWORDS_FIELD];

#if NWORDS_FIELD == 4 || NWORDS_FIELD == 6
#define FIRST_NONZERO 2
#elif NWORDS_FIELD == 8
#define FIRST_NONZERO 4
#elif NWORDS_FIELD == 17
#define FIRST_NONZERO 8
#else
#error Unsupported field size
#endif

static void
reduce(fp_t *out, mp_limb_t product[2 * NWORDS_FIELD + 1])
{
    mp_limb_t difference[NWORDS_FIELD];
    /* p + 1 has zero low limbs; t[i] cancels the -1 term exactly. */
    #pragma clang loop unroll(full)
    for (unsigned int i = 0; i < NWORDS_FIELD; i++) {
        mp_limb_t m = product[i];
        product[i] = 0;
        mp_limb_t carry = 0;
        #pragma clang loop unroll(full)
        for (unsigned int j = FIRST_NONZERO; j < NWORDS_FIELD; j++) {
            uint64_t modulus = p[j] + (j == FIRST_NONZERO);
            __uint128_t sum = (__uint128_t)m * modulus + product[i + j] + carry;
            product[i + j] = sum;
            carry = sum >> 64;
        }
        #pragma clang loop unroll(full)
        for (unsigned int j = i + NWORDS_FIELD; j <= 2 * NWORDS_FIELD; j++) {
            __uint128_t sum = (__uint128_t)product[j] + carry;
            product[j] = sum;
            carry = sum >> 64;
        }
    }
    uint64_t borrow = 0;
    for (unsigned int i = 0; i < NWORDS_FIELD; i++) {
        __uint128_t sub = (__uint128_t)p[i] + borrow;
        difference[i] = product[i + NWORDS_FIELD] - sub;
        borrow = (__uint128_t)product[i + NWORDS_FIELD] < sub;
    }
    uint64_t mask = 0 - borrow;
    for (unsigned int i = 0; i < NWORDS_FIELD; i++)
        (*out)[i] = (difference[i] & ~mask) | (product[i + NWORDS_FIELD] & mask);
}

void
pqf_mont_mul(fp_t *out, const fp_t *a, const fp_t *b)
{
    mp_limb_t product[2 * NWORDS_FIELD + 1] = {0};
#if NWORDS_FIELD <= 8
    #pragma clang loop unroll(full)
    for (unsigned int i = 0; i < NWORDS_FIELD; i++) {
        uint64_t carry = 0;
        #pragma clang loop unroll(full)
        for (unsigned int j = 0; j < NWORDS_FIELD; j++) {
            __uint128_t sum = (__uint128_t)(*a)[j] * (*b)[i] + product[i + j] + carry;
            product[i + j] = sum;
            carry = sum >> 64;
        }
        product[i + NWORDS_FIELD] = carry;
    }
#else
    mpn_mul_n(product, *a, *b, NWORDS_FIELD);
#endif
    reduce(out, product);
}

void
pqf_mont_sqr(fp_t *out, const fp_t *a)
{
#if NWORDS_FIELD <= 8
    pqf_mont_mul(out, a, a);
#else
    mp_limb_t product[2 * NWORDS_FIELD + 1];
    mpn_sqr(product, *a, NWORDS_FIELD);
    product[2 * NWORDS_FIELD] = 0;
    reduce(out, product);
#endif
}
#endif
