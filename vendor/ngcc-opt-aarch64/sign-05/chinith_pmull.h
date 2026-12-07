/* Fixed-schedule carryless products with the submitted binary polynomials.
 * Requires AArch64 FEAT_PMULL (the compiler's +crypto target).
 * All limb accesses have public constant indices.
 */
#include <arm_neon.h>
static inline void pqf_chinith_clmul(uint64_t a,uint64_t b,uint64_t *lo,uint64_t *hi)
{
    uint64x2_t p=vreinterpretq_u64_p128(vmull_p64((poly64_t)a,(poly64_t)b));
    *lo=vgetq_lane_u64(p,0);*hi=vgetq_lane_u64(p,1);
}
static inline void pqf_chinith_field_mul(uint64_t *out,const uint64_t *a,
                                        const uint64_t *b,unsigned limbs,
                                        uint64_t modulus)
{
    uint64_t product[16]={0};
    for(unsigned i=0;i<limbs;i++)
        for(unsigned j=0;j<limbs;j++){
            uint64_t lo,hi;pqf_chinith_clmul(a[i],b[j],&lo,&hi);
            product[i+j]^=lo;product[i+j+1]^=hi;
        }
    if(limbs==1){
        uint64_t lo,hi,last,unused;
        pqf_chinith_clmul(product[1],modulus,&lo,&hi);
        pqf_chinith_clmul(hi,modulus,&last,&unused);
        out[0]=product[0]^lo^last;
    }else{
        for(unsigned k=2*limbs;k-->limbs;){
            uint64_t lo,hi;pqf_chinith_clmul(product[k],modulus,&lo,&hi);
            product[k-limbs]^=lo;product[k-limbs+1]^=hi;
        }
        for(unsigned i=0;i<limbs;i++)out[i]=product[i];
    }
}
