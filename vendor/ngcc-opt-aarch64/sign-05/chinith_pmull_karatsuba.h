/* Fixed public limb indices and fixed-schedule carryless reduction.
 * Includes the 160-bit tight SM4 field with a partial final limb.
 */
#include <arm_neon.h>
static inline void pqf_chinith_clmul(uint64_t a,uint64_t b,uint64_t *lo,uint64_t *hi)
{
    uint64x2_t p=vreinterpretq_u64_p128(vmull_p64((poly64_t)a,(poly64_t)b));
    *lo=vgetq_lane_u64(p,0);*hi=vgetq_lane_u64(p,1);
}
static inline void pqf_chinith_product1(uint64_t *out,const uint64_t *a,const uint64_t *b)
{
    pqf_chinith_clmul(a[0],b[0],&out[0],&out[1]);
}
static inline void pqf_chinith_product2(uint64_t *out,const uint64_t *a,const uint64_t *b)
{
    uint64_t low[2],high[2],cross[2],x[1],y[1];
    pqf_chinith_product1(low,a,b);
    pqf_chinith_product1(high,a+1,b+1);
    for(unsigned i=0;i<1;i++){x[i]=a[i]^a[i+1];y[i]=b[i]^b[i+1];}
    pqf_chinith_product1(cross,x,y);
    for(unsigned i=0;i<4;i++)out[i]=0;
    for(unsigned i=0;i<2;i++){
        out[i]^=low[i];out[i+2]^=high[i];
        out[i+1]^=cross[i]^low[i]^high[i];
    }
}
static inline void pqf_chinith_product4(uint64_t *out,const uint64_t *a,const uint64_t *b)
{
    uint64_t low[4],high[4],cross[4],x[2],y[2];
    pqf_chinith_product2(low,a,b);
    pqf_chinith_product2(high,a+2,b+2);
    for(unsigned i=0;i<2;i++){x[i]=a[i]^a[i+2];y[i]=b[i]^b[i+2];}
    pqf_chinith_product2(cross,x,y);
    for(unsigned i=0;i<8;i++)out[i]=0;
    for(unsigned i=0;i<4;i++){
        out[i]^=low[i];out[i+4]^=high[i];
        out[i+2]^=cross[i]^low[i]^high[i];
    }
}
static inline void pqf_chinith_product8(uint64_t *out,const uint64_t *a,const uint64_t *b)
{
    uint64_t low[8],high[8],cross[8],x[4],y[4];
    pqf_chinith_product4(low,a,b);
    pqf_chinith_product4(high,a+4,b+4);
    for(unsigned i=0;i<4;i++){x[i]=a[i]^a[i+4];y[i]=b[i]^b[i+4];}
    pqf_chinith_product4(cross,x,y);
    for(unsigned i=0;i<16;i++)out[i]=0;
    for(unsigned i=0;i<8;i++){
        out[i]^=low[i];out[i+8]^=high[i];
        out[i+4]^=cross[i]^low[i]^high[i];
    }
}
static inline void pqf_chinith_field_mul_bits(uint64_t *out,const uint64_t *a,
    const uint64_t *b,unsigned bits,uint64_t modulus)
{
    unsigned limbs=(bits+63)/64;
    uint64_t product[16]={0};
    if(limbs==1)pqf_chinith_product1(product,a,b);
    else if(limbs==2)pqf_chinith_product2(product,a,b);
    else if(limbs==4)pqf_chinith_product4(product,a,b);
    else if(limbs==8)pqf_chinith_product8(product,a,b);
    else{
        uint64_t diagonal[3][2];
        for(unsigned i=0;i<3;i++){
            pqf_chinith_clmul(a[i],b[i],&diagonal[i][0],&diagonal[i][1]);
            product[2*i]^=diagonal[i][0];product[2*i+1]^=diagonal[i][1];
        }
        for(unsigned i=0;i<3;i++)for(unsigned j=i+1;j<3;j++){
            uint64_t lo,hi;pqf_chinith_clmul(a[i]^a[j],b[i]^b[j],&lo,&hi);
            product[i+j]^=lo^diagonal[i][0]^diagonal[j][0];
            product[i+j+1]^=hi^diagonal[i][1]^diagonal[j][1];
        }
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
