/* SPDX-License-Identifier: Apache-2.0
 * Bundle inversion through norms in Fp. Zero norms are masked to one for
 * the shared inverse, then restored to zero independently.
 */
#define bundlefp2_inv pqf_reference_bundlefp2_inv
#include "../../ngcc/kex-08/Implementations and Test_Vectors/Implementations/Reference_Implementation/gf/bundle_fp2.c"
#undef bundlefp2_inv

void bundlefp2_inv(bundlefp2_t *x, int len)
{
    if (len<=0) return;
    if (len==1) { fp2_inv(&x->list[0]); return; }
    fp_t norms[len],prefix[len],inverse,next,one,zero;
    uint32_t mask[len];
    fp_mont_setone(&one);
    fp_set(&zero,0);
    for (int i=0;i<len;i++) {
        fp_t imag;
        fp_sqr(&norms[i],&x->list[i].re);
        fp_sqr(&imag,&x->list[i].im);
        fp_add(&norms[i],&norms[i],&imag);
        mask[i]=fp_is_zero_mask(&norms[i]);
        fp_select(&norms[i],&norms[i],&one,mask[i]);
    }
    fp_copy(&prefix[0],&norms[0]);
    for (int i=1;i<len;i++) fp_mul(&prefix[i],&prefix[i-1],&norms[i]);
    fp_copy(&inverse,&prefix[len-1]);
    fp_inv(&inverse);
    for (int i=len-1;i>=0;i--) {
        fp_t factor;
        if (i) {
            fp_mul(&next,&inverse,&norms[i]);
            fp_mul(&factor,&prefix[i-1],&inverse);
        } else fp_copy(&factor,&inverse);
        fp_select(&factor,&factor,&zero,mask[i]);
        fp_mul(&x->list[i].re,&x->list[i].re,&factor);
        fp_mul(&x->list[i].im,&x->list[i].im,&factor);
        fp_neg(&x->list[i].im,&x->list[i].im);
        if (i) fp_copy(&inverse,&next);
    }
}
