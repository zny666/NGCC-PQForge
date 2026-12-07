/* SPDX-License-Identifier: Apache-2.0
 * Fuse the submitted operation order within each independent bundle lane.
 */
#include "bundle_curve_extras.h"
extern void pqf_reference_bundlexDBLv2(bundleec_point_t *,const bundleec_point_t *,const bundleec_point_t *,int);
extern void pqf_reference_bundlexADD(bundleec_point_t *,const bundleec_point_t *,const bundleec_point_t *,const bundleec_point_t *,int);
extern void pqf_reference_bundlexDBLADD(bundleec_point_t *,bundleec_point_t *,const bundleec_point_t *,const bundleec_point_t *,const bundleec_point_t *,const bundleec_point_t *,int);

PQF_INLINE void pqf_curve_add(fp2_t *x,const fp2_t *y,const fp2_t *z)
{
    fp_add(&x->re,&y->re,&z->re);
    fp_add(&x->im,&y->im,&z->im);
}
PQF_INLINE void pqf_curve_sub(fp2_t *x,const fp2_t *y,const fp2_t *z)
{
    fp_sub(&x->re,&y->re,&z->re);
    fp_sub(&x->im,&y->im,&z->im);
}
PQF_INLINE void pqf_curve_mul(fp2_t *x,const fp2_t *y,const fp2_t *z)
{
    fp_t t0,t1;
    fp_add(&t0,&y->re,&y->im);
    fp_add(&t1,&z->re,&z->im);
    fp_mul(&t0,&t0,&t1);
    fp_mul(&t1,&y->im,&z->im);
    fp_mul(&x->re,&y->re,&z->re);
    fp_sub(&x->im,&t0,&t1);
    fp_sub(&x->im,&x->im,&x->re);
    fp_sub(&x->re,&x->re,&t1);
}
PQF_INLINE void pqf_curve_sqr(fp2_t *x,const fp2_t *y)
{
    fp_t sum,diff;
    fp_add(&sum,&y->re,&y->im);
    fp_sub(&diff,&y->re,&y->im);
    fp_mul(&x->im,&y->re,&y->im);
    fp_add(&x->im,&x->im,&x->im);
    fp_mul(&x->re,&sum,&diff);
}
static int pqf_shifted_point(const void *a,const void *b)
{
    uintptr_t x=(uintptr_t)a,y=(uintptr_t)b;
    return x!=y && (x-y<sizeof(bundleec_point_t) || y-x<sizeof(bundleec_point_t));
}

void bundlexDBLv2(bundleec_point_t *Q,const bundleec_point_t *P,const bundleec_point_t *A24,int len)
{
    if (pqf_shifted_point(Q,P)||pqf_shifted_point(Q,A24)) {
        pqf_reference_bundlexDBLv2(Q,P,A24,len);return;
    }
    for (int i=0;i<len;i++) {
        fp2_t t0,t1,t2;
        pqf_curve_add(&t0,&P->x.list[i],&P->z.list[i]);
        pqf_curve_sqr(&t0,&t0);
        pqf_curve_sub(&t1,&P->x.list[i],&P->z.list[i]);
        pqf_curve_sqr(&t1,&t1);
        pqf_curve_sub(&t2,&t0,&t1);
        pqf_curve_mul(&t1,&t1,&A24->z.list[i]);
        pqf_curve_mul(&Q->x.list[i],&t0,&t1);
        pqf_curve_mul(&t0,&t2,&A24->x.list[i]);
        pqf_curve_add(&t0,&t0,&t1);
        pqf_curve_mul(&Q->z.list[i],&t0,&t2);
    }
}
void bundlexADD(bundleec_point_t *R,const bundleec_point_t *P,const bundleec_point_t *Q,const bundleec_point_t *PQ,int len)
{
    if (pqf_shifted_point(R,P)||pqf_shifted_point(R,Q)||pqf_shifted_point(R,PQ)) {
        pqf_reference_bundlexADD(R,P,Q,PQ,len);return;
    }
    for (int i=0;i<len;i++) {
        fp2_t t0,t1,t2,t3;
        pqf_curve_add(&t0,&P->x.list[i],&P->z.list[i]);
        pqf_curve_sub(&t1,&P->x.list[i],&P->z.list[i]);
        pqf_curve_add(&t2,&Q->x.list[i],&Q->z.list[i]);
        pqf_curve_sub(&t3,&Q->x.list[i],&Q->z.list[i]);
        pqf_curve_mul(&t0,&t0,&t3);
        pqf_curve_mul(&t1,&t1,&t2);
        pqf_curve_add(&t2,&t0,&t1);
        pqf_curve_sub(&t3,&t0,&t1);
        pqf_curve_sqr(&t2,&t2);
        pqf_curve_sqr(&t3,&t3);
        pqf_curve_mul(&t2,&PQ->z.list[i],&t2);
        pqf_curve_mul(&R->z.list[i],&PQ->x.list[i],&t3);
        fp_copy(&R->x.list[i].re,&t2.re);
        fp_copy(&R->x.list[i].im,&t2.im);
    }
}
void bundlexDBLADD(bundleec_point_t *R,bundleec_point_t *S,const bundleec_point_t *P,const bundleec_point_t *Q,const bundleec_point_t *PQ,const bundleec_point_t *A24,int len)
{
    const bundleec_point_t *inputs[]={P,Q,PQ,A24};
    int shifted=pqf_shifted_point(R,S);
    for (unsigned k=0;k<4;k++)
        shifted|=pqf_shifted_point(R,inputs[k])|pqf_shifted_point(S,inputs[k]);
    if (shifted) {pqf_reference_bundlexDBLADD(R,S,P,Q,PQ,A24,len);return;}
    for (int i=0;i<len;i++) {
        fp2_t t0,t1,t2;
        pqf_curve_add(&t0,&P->x.list[i],&P->z.list[i]);
        pqf_curve_sub(&t1,&P->x.list[i],&P->z.list[i]);
        pqf_curve_sqr(&R->x.list[i],&t0);
        pqf_curve_sub(&t2,&Q->x.list[i],&Q->z.list[i]);
        pqf_curve_add(&S->x.list[i],&Q->x.list[i],&Q->z.list[i]);
        pqf_curve_mul(&t0,&t0,&t2);
        pqf_curve_sqr(&R->z.list[i],&t1);
        pqf_curve_mul(&t1,&t1,&S->x.list[i]);
        pqf_curve_sub(&t2,&R->x.list[i],&R->z.list[i]);
        pqf_curve_mul(&R->z.list[i],&R->z.list[i],&A24->z.list[i]);
        pqf_curve_mul(&R->x.list[i],&R->x.list[i],&R->z.list[i]);
        pqf_curve_mul(&S->x.list[i],&A24->x.list[i],&t2);
        pqf_curve_sub(&S->z.list[i],&t0,&t1);
        pqf_curve_add(&R->z.list[i],&R->z.list[i],&S->x.list[i]);
        pqf_curve_add(&S->x.list[i],&t0,&t1);
        pqf_curve_mul(&R->z.list[i],&R->z.list[i],&t2);
        pqf_curve_sqr(&S->z.list[i],&S->z.list[i]);
        pqf_curve_sqr(&S->x.list[i],&S->x.list[i]);
        pqf_curve_mul(&S->z.list[i],&S->z.list[i],&PQ->x.list[i]);
        pqf_curve_mul(&S->x.list[i],&S->x.list[i],&PQ->z.list[i]);
    }
}
