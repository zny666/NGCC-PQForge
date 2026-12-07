/* Keep the submitted radix, Montgomery chains and field ABI unchanged. */
#if NGCC_PIKE_LEVEL == 1
#include "../../ngcc/kem-31/Implementations/Implementations/src/gf/ref/NGCC_1/fp_p479.c"
#elif NGCC_PIKE_LEVEL == 2
#include "../../ngcc/kem-31/Implementations/Implementations/src/gf/ref/NGCC_2/fp_p765.c"
#elif NGCC_PIKE_LEVEL == 3
#include "../../ngcc/kem-31/Implementations/Implementations/src/gf/ref/NGCC_3/fp_p1534.c"
#else
#error "Unsupported PIKE level"
#endif

#include <fp2.h>

static void pqf_reference_batched_inv(fp2_t *x, int len);

static inline void pqf_add(fp_t *d, const fp_t *a, const fp_t *b)
{
    modadd(*a, *b, *d);
}
static inline void pqf_sub(fp_t *d, const fp_t *a, const fp_t *b)
{
    modsub(*a, *b, *d);
}
static inline void pqf_mul(fp_t *d, const fp_t *a, const fp_t *b)
{
    modmul(*a, *b, *d);
}
static inline void pqf_sqr(fp_t *d, const fp_t *a)
{
    modsqr(*a, *d);
}
static inline void pqf_copy(fp_t *d, const fp_t *a)
{
    modcpy(*a, *d);
}
static inline void pqf_neg(fp_t *d, const fp_t *a)
{
    modneg(*a, *d);
}

#define fp_add pqf_add
#define fp_sub pqf_sub
#define fp_mul pqf_mul
#define fp_sqr pqf_sqr
#define fp_copy pqf_copy
#define fp_neg pqf_neg
/* The unmodified batch body has local linkage and is eliminated when unused. */
#define fp2_batched_inv pqf_reference_batched_inv
#include "../../ngcc/kem-31/Implementations/Implementations/src/gf/ref/gfx/fp2.c"
#undef fp2_batched_inv

void fp2_batched_inv(fp2_t *x, int len)
{
    /* N(a+bi)=a^2+b^2. Invert the norms in Fp rather than products in Fp2.
     * A zero norm still makes every output zero, as in the submitted routine.
     * Loop bounds and memory addresses depend only on the public batch size. */
    fp_t norms[len], prefix[len], inverse, scale, tmp;
    for (int i = 0; i < len; ++i) {
        pqf_sqr(&norms[i], &x[i].re);
        pqf_sqr(&tmp, &x[i].im);
        pqf_add(&norms[i], &norms[i], &tmp);
        if (i == 0)
            pqf_copy(&prefix[i], &norms[i]);
        else
            pqf_mul(&prefix[i], &prefix[i - 1], &norms[i]);
    }
    modinv(prefix[len - 1], NULL, inverse);
    for (int i = len - 1; i > 0; --i) {
        pqf_mul(&scale, &inverse, &prefix[i - 1]);
        pqf_mul(&inverse, &inverse, &norms[i]);
        pqf_mul(&x[i].re, &x[i].re, &scale);
        pqf_mul(&x[i].im, &x[i].im, &scale);
        pqf_neg(&x[i].im, &x[i].im);
    }
    pqf_mul(&x[0].re, &x[0].re, &inverse);
    pqf_mul(&x[0].im, &x[0].im, &inverse);
    pqf_neg(&x[0].im, &x[0].im);
}

/* Both lanes compile their own submitted radix arithmetic in this TU. */
static void pqf_pike_local(void *output,unsigned op,unsigned count)
{
    fp2_t a[64],b;unsigned char raw[FP_NBYTES];
    memset(raw,0,sizeof(raw));raw[0]=7;fp_decode(&b.re,raw);
    raw[0]=11;fp_decode(&b.im,raw);
    for(unsigned i=0;i<count;++i) {
        raw[0]=i+1;fp_decode(&a[i].re,raw);
        raw[0]=i+2;fp_decode(&a[i].im,raw);
    }
    if(op==0)for(unsigned i=0;i<16;++i)fp_mul(&a[0].re,&a[0].re,&b.re);
    if(op==1)for(unsigned i=0;i<16;++i)fp_sqr(&a[0].re,&a[0].re);
    if(op==2)for(unsigned i=0;i<16;++i)fp2_mul(&a[0],&a[0],&b);
    if(op==3)for(unsigned i=0;i<16;++i)fp2_sqr(&a[0],&a[0]);
    if(op==4)fp2_inv(&a[0]);
    if(op==5)fp2_batched_inv(a,count);
    for(unsigned i=0;i<count;++i) {
        fp_encode((unsigned char *)output+i*FP_NBYTES*2,&a[i].re);
        fp_encode((unsigned char *)output+i*FP_NBYTES*2+FP_NBYTES,&a[i].im);
    }
}
void pqf_pike_field_mul(void *p){pqf_pike_local(p,0,1);}
void pqf_pike_field_sqr(void *p){pqf_pike_local(p,1,1);}
void pqf_pike_fp2_mul(void *p){pqf_pike_local(p,2,1);}
void pqf_pike_fp2_sqr(void *p){pqf_pike_local(p,3,1);}
void pqf_pike_fp2_inv(void *p){pqf_pike_local(p,4,1);}
void pqf_pike_batch4(void *p){pqf_pike_local(p,5,4);}
void pqf_pike_batch16(void *p){pqf_pike_local(p,5,16);}
void pqf_pike_batch64(void *p){pqf_pike_local(p,5,64);}
