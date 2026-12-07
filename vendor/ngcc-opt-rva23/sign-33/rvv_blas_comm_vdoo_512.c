/// @file blas_comm.c
/// @brief The standard implementations for blas_comm.h
///

#include "blas_comm.h"
#include "blas.h"

#include <stdint.h>

#include <riscv_vector.h>
#include <stdint.h>
static inline vuint32m4_t pqf_gf4v_mul_2(vuint32m4_t a, size_t vl){
    vuint32m4_t b0=__riscv_vand_vx_u32m4(a,0x55555555u,vl);
    vuint32m4_t b1=__riscv_vand_vx_u32m4(a,0xaaaaaaaau,vl);
    return __riscv_vxor_vv_u32m4(__riscv_vxor_vv_u32m4(__riscv_vsll_vx_u32m4(b0,1,vl),b1,vl),__riscv_vsrl_vx_u32m4(b1,1,vl),vl);
}
static inline vuint32m4_t pqf_gf4v_mul_3(vuint32m4_t a, size_t vl){
    vuint32m4_t b0=__riscv_vand_vx_u32m4(a,0x55555555u,vl);
    vuint32m4_t b1=__riscv_vand_vx_u32m4(a,0xaaaaaaaau,vl);
    return __riscv_vxor_vv_u32m4(__riscv_vxor_vv_u32m4(__riscv_vsll_vx_u32m4(b0,1,vl),b0,vl),__riscv_vsrl_vx_u32m4(b1,1,vl),vl);
}
static inline vuint32m4_t pqf_gf4v_mul(vuint32m4_t a, uint8_t b, size_t vl){
    uint32_t m0=0u-(uint32_t)(b&1), m1=0u-(uint32_t)((b>>1)&1);
    return __riscv_vxor_vv_u32m4(__riscv_vand_vx_u32m4(a,m0,vl),__riscv_vand_vx_u32m4(pqf_gf4v_mul_2(a,vl),m1,vl),vl);
}
static inline vuint32m4_t pqf_gf16v_mul_8(vuint32m4_t a, size_t vl){
    vuint32m4_t a1=__riscv_vand_vx_u32m4(a,0xccccccccu,vl);
    vuint32m4_t a0=__riscv_vand_vx_u32m4(__riscv_vsll_vx_u32m4(a,2,vl),0xccccccccu,vl);
    return __riscv_vor_vv_u32m4(pqf_gf4v_mul_2(__riscv_vxor_vv_u32m4(a0,a1,vl),vl),pqf_gf4v_mul_3(__riscv_vsrl_vx_u32m4(a1,2,vl),vl),vl);
}
static inline vuint32m4_t pqf_gf16v_mul(vuint32m4_t a, uint8_t b, size_t vl){
    vuint32m4_t x0=pqf_gf4v_mul(a,b,vl), x1=pqf_gf4v_mul(a,b>>2,vl);
    vuint32m4_t a0b1=__riscv_vand_vx_u32m4(__riscv_vsll_vx_u32m4(x1,2,vl),0xccccccccu,vl);
    vuint32m4_t a1b1=__riscv_vand_vx_u32m4(x1,0xccccccccu,vl);
    return __riscv_vxor_vv_u32m4(__riscv_vxor_vv_u32m4(__riscv_vxor_vv_u32m4(x0,a0b1,vl),a1b1,vl),pqf_gf4v_mul_2(__riscv_vsrl_vx_u32m4(a1b1,2,vl),vl),vl);
}
static inline vuint32m4_t pqf_gf256v_mul(vuint32m4_t a, uint8_t b, size_t vl){
    vuint32m4_t x0=pqf_gf16v_mul(a,b,vl), x1=pqf_gf16v_mul(a,b>>4,vl);
    vuint32m4_t a0b1=__riscv_vand_vx_u32m4(__riscv_vsll_vx_u32m4(x1,4,vl),0xf0f0f0f0u,vl);
    vuint32m4_t a1b1=__riscv_vand_vx_u32m4(x1,0xf0f0f0f0u,vl);
    return __riscv_vxor_vv_u32m4(__riscv_vxor_vv_u32m4(__riscv_vxor_vv_u32m4(x0,a0b1,vl),a1b1,vl),pqf_gf16v_mul_8(__riscv_vsrl_vx_u32m4(a1b1,4,vl),vl),vl);
}
static inline void pqf_gf256v_madd_rvv(uint8_t *accu_c, const uint8_t *a, uint8_t gf256_b, unsigned n){
    if((((uintptr_t)a)|((uintptr_t)accu_c))&3u){ _gf256v_madd_u32(accu_c,a,gf256_b,n); return; }
    unsigned nu=n>>2; size_t i=0;
    while(i<nu){
        size_t vl=__riscv_vsetvl_e32m4(nu-i);
        vuint32m4_t ax=__riscv_vle32_v_u32m4((const uint32_t*)(a+4*i),vl);
        vuint32m4_t cx=__riscv_vle32_v_u32m4((uint32_t*)(accu_c+4*i),vl);
        cx=__riscv_vxor_vv_u32m4(cx,pqf_gf256v_mul(ax,gf256_b,vl),vl);
        __riscv_vse32_v_u32m4((uint32_t*)(accu_c+4*i),cx,vl);
        i+=vl;
    }
    unsigned rem=n&3;
    if(rem){
        union {uint8_t u8[4];uint32_t u32;} t;
        const uint8_t *aa=a+(nu<<2); uint8_t *cc=accu_c+(nu<<2);
        t.u32=0;
        for(unsigned k=0;k<rem;k++) t.u8[k]=aa[k];
        t.u32=gf256v_mul_u32(t.u32,gf256_b);
        for(unsigned k=0;k<rem;k++) cc[k]^=t.u8[k];
    }
}
#undef gf256v_madd
#define gf256v_madd pqf_gf256v_madd_rvv


//
//  gf256v_add() should be defined in blas.h
//


void gf256v_set_zero(uint8_t *b, unsigned _num_byte) {
    gf256v_add(b, b, _num_byte);
}

unsigned gf256v_is_zero(const uint8_t *a, unsigned _num_byte) {
    uint8_t r = 0;
    while( _num_byte-- ) { r |= a[0]; a++; }
    return (0 == r);
}

