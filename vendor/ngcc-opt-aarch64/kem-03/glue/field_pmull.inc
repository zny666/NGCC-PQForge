/* Two-limb GF(2^83)/GF(2^97) arithmetic. Keep the submitted raw-bit
 * behavior through reference fallbacks for noncanonical operands. */
#include <arm_neon.h>

_Static_assert(RBC_ELT_WORDS == 2, "two-limb BAG field");
_Static_assert(RBC_FIELD_M == 83 || RBC_FIELD_M == 97, "selected BAG fields");

static int pqf_bag_canonical(const rbc_elt *a)
{
    return !(a->v[1] >> (RBC_FIELD_M - 64));
}

static void pqf_bag_reduce(rbc_elt *out, uint64_t p0, uint64_t p1,
                            uint64_t p2, uint64_t p3)
{
    enum { TOP = RBC_FIELD_M - 64 };
    const uint64_t mask = (UINT64_C(1) << TOP) - 1;
    uint64_t h0 = (p1 >> TOP) | (p2 << (64 - TOP));
    uint64_t h1 = (p2 >> TOP) | (p3 << (64 - TOP));
#if RBC_FIELD_M == 97
    /* x^97 = x^6 + 1; the first fold spills at most six bits. */
    uint64_t lo = p0 ^ h0 ^ (h0 << 6);
    uint64_t hi = (p1 & mask) ^ h1 ^ (h1 << 6) ^ (h0 >> 58);
    uint64_t spill = hi >> TOP;
    lo ^= spill ^ (spill << 6);
#else
    /* x^83 = x^7 + x^4 + x^2 + 1. The second fold fits in limb 0. */
    uint64_t lo = p0 ^ h0 ^ (h0 << 7) ^ (h0 << 4) ^ (h0 << 2);
    uint64_t hi = (p1 & mask) ^ h1 ^ (h1 << 7) ^ (h1 << 4) ^ (h1 << 2)
                  ^ (h0 >> 57) ^ (h0 >> 60) ^ (h0 >> 62);
    uint64_t spill = hi >> TOP;
    lo ^= spill ^ (spill << 7) ^ (spill << 4) ^ (spill << 2);
#endif
    out->v[0] = lo;
    out->v[1] = hi & mask;
}

void rbc_elt_mul(rbc_elt *out, const rbc_elt *a, const rbc_elt *b)
{
    if (!out || !a || !b) return;
    if (!pqf_bag_canonical(a) || !pqf_bag_canonical(b)) {
        pqf_ref_rbc_elt_mul(out, a, b);
        return;
    }
    const uint64_t a0 = a->v[0], a1 = a->v[1], b0 = b->v[0], b1 = b->v[1];
    uint64x2_t low = vreinterpretq_u64_p128(vmull_p64(a0,b0));
    uint64x2_t high = vreinterpretq_u64_p128(vmull_p64(a1,b1));
    uint64x2_t cross = veorq_u64(veorq_u64(low,high),
        vreinterpretq_u64_p128(vmull_p64(a0^a1,b0^b1)));
    pqf_bag_reduce(out,vgetq_lane_u64(low,0),
        vgetq_lane_u64(low,1)^vgetq_lane_u64(cross,0),
        vgetq_lane_u64(high,0)^vgetq_lane_u64(cross,1),vgetq_lane_u64(high,1));
}

void rbc_elt_sqr(rbc_elt *out, const rbc_elt *a)
{
    if (!out || !a) return;
    if (!pqf_bag_canonical(a)) {pqf_ref_rbc_elt_sqr(out,a); return;}
    uint64x2_t low = vreinterpretq_u64_p128(vmull_p64(a->v[0],a->v[0]));
    uint64x2_t high = vreinterpretq_u64_p128(vmull_p64(a->v[1],a->v[1]));
    pqf_bag_reduce(out,vgetq_lane_u64(low,0),vgetq_lane_u64(low,1),
                        vgetq_lane_u64(high,0),vgetq_lane_u64(high,1));
}

void rbc_elt_qpow_2exp(rbc_elt *out, const rbc_elt *a, unsigned int exponent)
{
    if (!out || !a) return;
    rbc_elt t;
    rbc_elt_set(&t,a);
    for (unsigned i=0;i<exponent;++i) rbc_elt_sqr(&t,&t);
    rbc_elt_set(out,&t);
}

void rbc_elt_nth_root(rbc_elt *out, const rbc_elt *a, unsigned int n)
{
    if (!out || !a) return;
    rbc_elt_qpow_2exp(out,a,(RBC_FIELD_M-(n%RBC_FIELD_M))%RBC_FIELD_M);
}

int rbc_elt_inv(rbc_elt *out, const rbc_elt *a)
{
    if (!out || !a) return -1;
    if (!pqf_bag_canonical(a)) return pqf_ref_rbc_elt_inv(out,a);
    if (rbc_elt_is_zero(a)) {rbc_elt_set_zero(out); return -1;}
#if RBC_FIELD_M == 97
    static const unsigned chain[] = {1,2,3,6,12,24,48,96};
#else
    static const unsigned chain[] = {1,2,4,5,10,20,40,41,82};
#endif
    rbc_elt powers[sizeof(chain)/sizeof(*chain)];
    rbc_elt_set(&powers[0],a);
    for (unsigned i=1;i<sizeof(chain)/sizeof(*chain);++i) {
        unsigned delta=chain[i]-chain[i-1], index=0;
        while (chain[index]!=delta) ++index;
        rbc_elt_qpow_2exp(&powers[i],&powers[i-1],delta);
        rbc_elt_mul(&powers[i],&powers[i],&powers[index]);
    }
    rbc_elt_sqr(out,&powers[sizeof(chain)/sizeof(*chain)-1]);
    return 0;
}
