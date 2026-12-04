/*
 * PQForge kem-10: PMULL-based GF(2^m) multiplication for the C-Multi-UR-AG
 * field layers.  The reference rbc_elt.c computes every product with a
 * bit-serial shift/XOR loop (79/127/181 rounds over a 64-entry shift table
 * rebuilt on each call), which dominates keygen/encaps/decaps.
 *
 * This overlay keeps the reference semantics (little-endian 64-bit limbs,
 * modulus x^m + PQF_MOD_LOW) but forms the 2m-2 bit product with 64x64
 * carry-less multiplies (FEAT_PMULL) and reduces with the sparse modulus.
 * Operand bits never steer control flow, so the data flow stays constant
 * time; only public parameter constants select code paths.
 *
 * Including translation unit defines:
 *   PQF_ELT_LIMBS  number of 64-bit limbs of rbc_elt (2 or 3)
 *   PQF_FIELD_M    extension degree m (79, 127, 181)
 *   PQF_TOP_SHIFT  m - 64 * (PQF_ELT_LIMBS - 1)
 *   PQF_MOD_LOW    low part of the modulus, i.e. x^m is replaced by it
 */

#ifndef PQF_KEM10_GF2X_ELT_INC
#define PQF_KEM10_GF2X_ELT_INC

#include <stdint.h>
#include <arm_neon.h>

#ifndef PQF_ELT_LIMBS
#error "PQF_ELT_LIMBS must be defined"
#endif

#define PQF_L PQF_ELT_LIMBS
#define PQF_P (2 * PQF_L)

typedef struct {
    uint64_t lo;
    uint64_t hi;
} pqf_clprod;

_Static_assert((PQF_MOD_LOW >> 16) == 0, "sparse modulus low part must fit 16 bits");
_Static_assert(PQF_TOP_SHIFT >= 1 && PQF_TOP_SHIFT <= 63, "top limb shift");
_Static_assert(PQF_P >= 4, "product limbs");

/* 64 x 64 -> 128 bit carry-less product. */
static inline pqf_clprod pqf_clmul64(uint64_t a, uint64_t b)
{
    uint64x2_t v = vreinterpretq_u64_p128(vmull_p64((poly64_t)a, (poly64_t)b));
    pqf_clprod r = { vgetq_lane_u64(v, 0), vgetq_lane_u64(v, 1) };
    return r;
}

/* r[0 .. 2*PQF_L-1] = a * b over GF(2)[x] (schoolbook on 64-bit limbs). */
static inline __attribute__((always_inline)) void
pqf_mul_raw(uint64_t r[PQF_P], const uint64_t a[PQF_L], const uint64_t b[PQF_L])
{
    for (int i = 0; i < PQF_P; ++i)
        r[i] = 0;
    for (int i = 0; i < PQF_L; ++i) {
        for (int j = 0; j < PQF_L; ++j) {
            pqf_clprod p = pqf_clmul64(a[i], b[j]);
            r[i + j] ^= p.lo;
            r[i + j + 1] ^= p.hi;
        }
    }
}

/*
 * Multiply the 64-bit word w by the sparse modulus low part, yielding a
 * 128-bit (ulo, uhi) product.  The three supported moduli are spelled out so
 * the shift/XOR chain folds at compile time (a bit loop over MOD_LOW is not
 * unrolled at -O2 and dominates the product).
 */
#if PQF_MOD_LOW == 0x201u
#define PQF_FOLD_MUL(w, ulo, uhi)          \
    do {                                   \
        uint64_t pqf_w = (w);              \
        (ulo) = pqf_w ^ (pqf_w << 9);      \
        (uhi) = pqf_w >> 55;               \
    } while (0)
#elif PQF_MOD_LOW == 0x3u
#define PQF_FOLD_MUL(w, ulo, uhi)          \
    do {                                   \
        uint64_t pqf_w = (w);              \
        (ulo) = pqf_w ^ (pqf_w << 1);      \
        (uhi) = pqf_w >> 63;               \
    } while (0)
#elif PQF_MOD_LOW == 0xc3u
#define PQF_FOLD_MUL(w, ulo, uhi)                              \
    do {                                                       \
        uint64_t pqf_w = (w);                                  \
        (ulo) = pqf_w ^ (pqf_w << 1) ^ (pqf_w << 6) ^ (pqf_w << 7); \
        (uhi) = (pqf_w >> 63) ^ (pqf_w >> 58) ^ (pqf_w >> 57); \
    } while (0)
#else
#error "unsupported kem-10 modulus"
#endif

/*
 * Fold the 64-bit word w (placed at degree 64*k) down by s = 64*k - m bits,
 * i.e. add w * x^(64k-m) * (x^m mod x^m+MOD_LOW) into t.
 */
static inline __attribute__((always_inline)) void
pqf_fold_add(uint64_t t[PQF_P], uint64_t w, unsigned s)
{
    uint64_t ulo, uhi;
    PQF_FOLD_MUL(w, ulo, uhi);
    unsigned word = s >> 6;
    unsigned sh = s & 63u;
    if (sh == 0) {
        t[word] ^= ulo;
        t[word + 1] ^= uhi;
    } else {
        t[word] ^= ulo << sh;
        t[word + 1] ^= (ulo >> (64 - sh)) ^ (uhi << sh);
        t[word + 2] ^= uhi >> (64 - sh);
    }
}

/* Reduce a 2m-2 bit product modulo x^m + PQF_MOD_LOW into m bits. */
static inline __attribute__((always_inline)) void
pqf_reduce_low(uint64_t o[PQF_L], const uint64_t p[PQF_P])
{
    uint64_t t[PQF_P];
    for (int i = 0; i < PQF_P; ++i)
        t[i] = p[i];
    /* Whole limbs above the boundary limb: fold from the top so every fold
     * only writes to already-processed-or-lower words (branch-free). */
    for (int k = PQF_P - 1; k >= PQF_L; --k) {
        uint64_t w = t[k];
        t[k] = 0;
        pqf_fold_add(t, w, (unsigned)(64 * k) - PQF_FIELD_M);
    }
    /* Boundary limb: bits at or above m fold back to degree 0. */
    uint64_t hi = t[PQF_L - 1] >> PQF_TOP_SHIFT;
    t[PQF_L - 1] &= ((uint64_t)1 << PQF_TOP_SHIFT) - 1u;
    pqf_fold_add(t, hi, 0);
    for (int i = 0; i < PQF_L; ++i)
        o[i] = t[i];
}

static inline __attribute__((always_inline)) void pqf_mul_low(uint64_t o[PQF_L],
                                                              const uint64_t a[PQF_L],
                                                              const uint64_t b[PQF_L])
{
    uint64_t p[PQF_P];
    uint64_t r[PQF_L];
    pqf_mul_raw(p, a, b);
    pqf_reduce_low(r, p);
    for (int i = 0; i < PQF_L; ++i)
        o[i] = r[i];
}

/* acc ^= a * b, i.e. fuse the reduction with the accumulation. */
static inline __attribute__((always_inline)) void pqf_mul_acc(uint64_t acc[PQF_L],
                                                              const uint64_t a[PQF_L],
                                                              const uint64_t b[PQF_L])
{
    uint64_t p[PQF_P];
    uint64_t r[PQF_L];
    pqf_mul_raw(p, a, b);
    pqf_reduce_low(r, p);
    for (int i = 0; i < PQF_L; ++i)
        acc[i] ^= r[i];
}

static inline __attribute__((always_inline)) void
pqf_sqr_low(uint64_t o[PQF_L], const uint64_t a[PQF_L])
{
    pqf_mul_low(o, a, a);
}

static inline __attribute__((always_inline)) void
pqf_copy(uint64_t o[PQF_L], const uint64_t a[PQF_L])
{
    for (int i = 0; i < PQF_L; ++i)
        o[i] = a[i];
}

/* o = a^(2^n) by repeated squaring (n is a public parameter). */
static inline void pqf_sqr_n(uint64_t o[PQF_L], const uint64_t a[PQF_L], unsigned n)
{
    uint64_t t[PQF_L];
    pqf_copy(t, a);
    for (unsigned i = 0; i < n; ++i) {
        uint64_t r[PQF_L];
        pqf_sqr_low(r, t);
        pqf_copy(t, r);
    }
    pqf_copy(o, t);
}

/* o = a^(2^m - 2) = 1/a, Itoh-Tsujii addition chain on m - 1 bits. */
static inline void pqf_inv_low(uint64_t o[PQF_L], const uint64_t a[PQF_L])
{
    const unsigned e = (unsigned)PQF_FIELD_M - 1u;
    uint64_t t[PQF_L], s[PQF_L];
    unsigned k = 1;
    pqf_copy(t, a);
    int top = 31 - __builtin_clz(e);
    for (int bit = top - 1; bit >= 0; --bit) {
        pqf_sqr_n(s, t, k);
        pqf_mul_low(t, t, s);
        k *= 2;
        if ((e >> bit) & 1u) {
            pqf_sqr_low(t, t);
            pqf_mul_low(t, t, a);
            k += 1;
        }
    }
    pqf_sqr_low(o, t);
}

/* o = e^(2^(n*(m-1) mod m)), matching the reference nth root. */
static inline void pqf_nth_root_low(uint64_t o[PQF_L], const uint64_t e[PQF_L],
                                    uint32_t n)
{
    uint32_t exp = (uint32_t)((uint64_t)n * (PQF_FIELD_M - 1) % PQF_FIELD_M);
    if (exp == 0) {
        pqf_copy(o, e);
        return;
    }
    pqf_sqr_low(o, e);
    for (uint32_t i = 0; i + 1 < exp; ++i) {
        uint64_t r[PQF_L];
        pqf_sqr_low(r, o);
        pqf_copy(o, r);
    }
}

#endif /* PQF_KEM10_GF2X_ELT_INC */
