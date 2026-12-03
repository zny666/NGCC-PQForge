/* GALAS field arithmetic using PMULL and the original field polynomials. */
#include "gf2n.h"
#include <arm_neon.h>
#include <string.h>

extern void pqf_galas_product(uint64_t *, const uint64_t *, const uint64_t *, unsigned);
extern void pqf_galas_square(uint64_t *, const uint64_t *, unsigned);

int gf_init(gf_ctx *c, unsigned n) {
    uint64_t p;
    switch (n) {
    case 128: p = 0x87; break;
    case 160: p = 0x2d; break;
    case 256: p = 0x425; break;
    case 384: p = 0x18041; break;
    case 512: p = 0x125; break;
    default: return -1;
    }
    memset(c, 0, sizeof(*c));
    c->n = c->nbits = n; c->nbytes = (n+7)/8; c->nlimbs = GF_LIMBS(n);
    c->phi[0] = p;
    c->phi[n/64] |= UINT64_C(1) << (n%64);
    return 0;
}
void gf_zero(const gf_ctx *c, uint64_t *o) { memset(o, 0, c->nlimbs*8); }
void gf_copy(const gf_ctx *c, uint64_t *o, const uint64_t *a) { memmove(o,a,c->nlimbs*8); }
int gf_is_zero(const gf_ctx *c, const uint64_t *a) {
    uint64_t t=0; for(unsigned i=0;i<c->nlimbs;i++) t|=a[i]; return t==0;
}
void gf_from_bytes(const gf_ctx *c, uint64_t *o, const uint8_t *a) {
    gf_zero(c,o); memcpy(o,a,c->nbytes);
}
void gf_to_bytes(const gf_ctx *c, uint8_t *o, const uint64_t *a) { memcpy(o,a,c->nbytes); }
void gf_add(const gf_ctx *c, uint64_t *o, const uint64_t *a, const uint64_t *b) {
    for(unsigned i=0;i<c->nlimbs;i++) o[i]=a[i]^b[i];
}
void gf_xor(const gf_ctx *c, uint64_t *o, const uint64_t *b) {
    for(unsigned i=0;i<c->nlimbs;i++) o[i]^=b[i];
}
static void fold(uint64_t *w, unsigned offset, uint64_t h, uint64_t p) {
    uint64x2_t t=vreinterpretq_u64_p128(vmull_p64((poly64_t)h,(poly64_t)p));
    uint64_t lo=vgetq_lane_u64(t,0), hi=vgetq_lane_u64(t,1);
    unsigned k=offset/64, s=offset%64;
    if(!s) { w[k]^=lo; w[k+1]^=hi; }
    else { w[k]^=lo<<s; w[k+1]^=(lo>>(64-s))^(hi<<s); w[k+2]^=hi>>(64-s); }
}
static void reduce(const gf_ctx *c, uint64_t *o, uint64_t *w) {
    unsigned L=c->nlimbs;
    for(unsigned i=2*L;i-- > L;) {
        uint64_t h=w[i]; w[i]=0;
        fold(w,64*i-c->n,h,c->phi[0]);
        /* For GF(2^64), the product can leave a small second carry. */
        if(c->n==64) { h=w[i]; w[i]=0; fold(w,64*i-64,h,c->phi[0]); }
    }
    if(c->n%64) {
        unsigned s=c->n%64;
        uint64_t h=w[L-1]>>s;
        w[L-1]&=(UINT64_C(1)<<s)-1;
        fold(w,0,h,c->phi[0]);
    }
    memcpy(o,w,L*8);
}
void gf_mul(const gf_ctx *c, uint64_t *o, const uint64_t *a, const uint64_t *b) {
    uint64_t w[18]={0};
    pqf_galas_product(w,a,b,c->nlimbs); reduce(c,o,w);
}
void gf_sqr(const gf_ctx *c, uint64_t *o, const uint64_t *a) {
    uint64_t w[18]={0};
    pqf_galas_square(w,a,c->nlimbs); reduce(c,o,w);
}
void gf_frobenius(const gf_ctx *c, uint64_t *o, const uint64_t *a, unsigned j) {
    gf_copy(c,o,a); for(unsigned k=0;k<j;k++) gf_sqr(c,o,o);
}
void gf_inv(const gf_ctx *c, uint64_t *o, const uint64_t *a) {
    /* Itoh–Tsujii: build a^(2^(n-1)-1), then square. */
    uint64_t base[8], acc[8], t[8];
    gf_copy(c,base,a); gf_copy(c,acc,a);
    unsigned m=c->n-1, top=0, k=1;
    for(unsigned v=m;v>>=1;) top++;
    for(unsigned bit=top;bit-- > 0;) {
        gf_frobenius(c,t,acc,k); gf_mul(c,acc,t,acc); k*=2;
        if((m>>bit)&1) { gf_sqr(c,acc,acc); gf_mul(c,acc,acc,base); k++; }
    }
    gf_sqr(c,o,acc);
}
