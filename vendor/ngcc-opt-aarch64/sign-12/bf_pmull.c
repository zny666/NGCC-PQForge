/* Keep submitted lazy field contexts; replace the unreduced hot path. */
#define bf_mul_unreduced pqf_galas_unused_reference_product
#include "../../ngcc/sign-12/Implementations/Reference_Implementation/Galas-160F/galas/bf.c"
#undef bf_mul_unreduced
extern void pqf_galas_product(uint64_t *, const uint64_t *, const uint64_t *, unsigned);
void bf_mul_unreduced(uint64_t *out, const uint64_t *a, const uint64_t *b, unsigned nbits) {
    unsigned L=(nbits+63)/64, W=(2*nbits+63)/64;
    uint64_t tmp[16], aa[8];
    memcpy(aa,a,L*8);
    if(nbits%64) aa[L-1]&=(UINT64_C(1)<<(nbits%64))-1;
    pqf_galas_product(tmp,aa,b,L);
    memcpy(out,tmp,W*8);
}
