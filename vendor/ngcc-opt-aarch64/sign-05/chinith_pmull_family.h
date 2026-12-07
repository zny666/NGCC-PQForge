/* Fixed public limb indices and fixed-schedule carryless reduction.
 * Includes the 160-bit tight SM4 field with a partial final limb.
 */
#include <arm_neon.h>
static inline void pqf_chinith_clmul(uint64_t a,uint64_t b,uint64_t *lo,uint64_t *hi)
{
    uint64x2_t p=vreinterpretq_u64_p128(vmull_p64((poly64_t)a,(poly64_t)b));
    *lo=vgetq_lane_u64(p,0);*hi=vgetq_lane_u64(p,1);
}
static inline void pqf_chinith_field_mul_bits(uint64_t *out,const uint64_t *a,
    const uint64_t *b,unsigned bits,uint64_t modulus)
{
    unsigned limbs=(bits+63)/64;
    uint64_t product[16]={0};
    for(unsigned i=0;i<limbs;i++)
        for(unsigned j=0;j<limbs;j++){
            uint64_t lo,hi;pqf_chinith_clmul(a[i],b[j],&lo,&hi);
            product[i+j]^=lo;product[i+j+1]^=hi;
        }
    if(bits==64){
        uint64_t lo,hi,last,unused;
        pqf_chinith_clmul(product[1],modulus,&lo,&hi);
        pqf_chinith_clmul(hi,modulus,&last,&unused);
        out[0]=product[0]^lo^last;
        return;
    }
    for(unsigned k=2*limbs;k-->limbs;){
        uint64_t lo,hi;pqf_chinith_clmul(product[k],modulus,&lo,&hi);
        unsigned shift=k*64-bits,index=shift/64,offset=shift%64;
        if(offset){
            product[index]^=lo<<offset;
            product[index+1]^=(lo>>(64-offset))^(hi<<offset);
            product[index+2]^=hi>>(64-offset);
        }else{
            product[index]^=lo;product[index+1]^=hi;
        }
    }
    if(bits%64){
        uint64_t lo,hi;
        pqf_chinith_clmul(product[limbs-1]>>(bits%64),modulus,&lo,&hi);
        product[0]^=lo;product[1]^=hi;
        product[limbs-1]&=(UINT64_C(1)<<(bits%64))-1;
    }
    for(unsigned i=0;i<limbs;i++)out[i]=product[i];
}
