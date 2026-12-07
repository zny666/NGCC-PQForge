///  @file parallel_matrix_op.c
///  @brief the standard implementations for functions in parallel_matrix_op.h
///
///  the standard implementations for functions in parallel_matrix_op.h
///

#include "blas_comm.h"
#include "blas.h"

#include "parallel_matrix_op.h"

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


////////////////    Section: triangle matrix <-> rectangle matrix   ///////////////////////////////////


void UpperTrianglize( unsigned char * btriC , const unsigned char * bA , unsigned Awidth, unsigned size_batch )
{
    unsigned char * runningC = btriC;
    unsigned Aheight = Awidth;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<i;j++) {
            unsigned idx = idx_of_trimat(j,i,Aheight);
            gf256v_add( btriC + idx*size_batch , bA + size_batch*(i*Awidth+j) , size_batch );
        }
        gf256v_add( runningC , bA + size_batch*(i*Awidth+i) , size_batch*(Aheight-i) );
        runningC += size_batch*(Aheight-i);
    }
}




/////////////////  Section: matrix multiplications  ///////////////////////////////



void batch_trimat_madd_gf16( unsigned char * bC , const unsigned char* btriA ,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Awidth = Bheight;
    unsigned Aheight = Awidth;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                if(k<i) continue;
                gf16v_madd( bC , & btriA[ (k-i)*size_batch ] , gf16v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
        btriA += (Aheight-i)*size_batch;
    }
}

void batch_trimat_madd_gf256( unsigned char * bC , const unsigned char* btriA ,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Awidth = Bheight;
    unsigned Aheight = Awidth;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                if(k<i) continue;
                gf256v_madd( bC , & btriA[ (k-i)*size_batch ] , gf256v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
        btriA += (Aheight-i)*size_batch;
    }
}





void batch_trimatTr_madd_gf16( unsigned char * bC , const unsigned char* btriA ,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Aheight = Bheight;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                if(i<k) continue;
                gf16v_madd( bC , & btriA[ size_batch*(idx_of_trimat(k,i,Aheight)) ] , gf16v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
    }
}

void batch_trimatTr_madd_gf256( unsigned char * bC , const unsigned char* btriA ,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Aheight = Bheight;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                if(i<k) continue;
                gf256v_madd( bC , & btriA[ size_batch*(idx_of_trimat(k,i,Aheight)) ] , gf256v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
    }
}




void batch_2trimat_madd_gf16( unsigned char * bC , const unsigned char* btriA ,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Aheight = Bheight;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                if(i==k) continue;
                gf16v_madd( bC , & btriA[ size_batch*(idx_of_2trimat(i,k,Aheight)) ] , gf16v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
    }
}

void batch_2trimat_madd_gf256( unsigned char * bC , const unsigned char* btriA ,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Aheight = Bheight;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                if(i==k) continue;
                gf256v_madd( bC , & btriA[ size_batch*(idx_of_2trimat(i,k,Aheight)) ] , gf256v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
    }
}




void batch_matTr_madd_gf16( unsigned char * bC , const unsigned char* A_to_tr , unsigned Aheight, unsigned size_Acolvec, unsigned Awidth,
        const unsigned char* bB, unsigned Bwidth, unsigned size_batch )
{
    unsigned Atr_height = Awidth;
    unsigned Atr_width  = Aheight;
    for(unsigned i=0;i<Atr_height;i++) {
        for(unsigned j=0;j<Atr_width;j++) {
            gf16v_madd( bC , & bB[ j*Bwidth*size_batch ] , gf16v_get_ele( &A_to_tr[size_Acolvec*i] , j ) , size_batch*Bwidth );
        }
        bC += size_batch*Bwidth;
    }
}

void batch_matTr_madd_gf256( unsigned char * bC , const unsigned char* A_to_tr , unsigned Aheight, unsigned size_Acolvec, unsigned Awidth,
        const unsigned char* bB, unsigned Bwidth, unsigned size_batch )
{
    unsigned Atr_height = Awidth;
    unsigned Atr_width  = Aheight;
    for(unsigned i=0;i<Atr_height;i++) {
        for(unsigned j=0;j<Atr_width;j++) {
            gf256v_madd( bC , & bB[ j*Bwidth*size_batch ] , gf256v_get_ele( &A_to_tr[size_Acolvec*i] , j ) , size_batch*Bwidth );
        }
        bC += size_batch*Bwidth;
    }
}




void batch_bmatTr_madd_gf16( unsigned char *bC , const unsigned char *bA_to_tr, unsigned Awidth_before_tr,
        const unsigned char *B, unsigned Bheight, unsigned size_Bcolvec, unsigned Bwidth, unsigned size_batch )
{
    const unsigned char *bA = bA_to_tr;
    unsigned Aheight = Awidth_before_tr;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                gf16v_madd( bC , & bA[ size_batch*(i+k*Aheight) ] , gf16v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
    }
}

void batch_bmatTr_madd_gf256( unsigned char *bC , const unsigned char *bA_to_tr, unsigned Awidth_before_tr,
        const unsigned char *B, unsigned Bheight, unsigned size_Bcolvec, unsigned Bwidth, unsigned size_batch )
{
    const unsigned char *bA = bA_to_tr;
    unsigned Aheight = Awidth_before_tr;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                gf256v_madd( bC , & bA[ size_batch*(i+k*Aheight) ] , gf256v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
    }
}





void batch_mat_madd_gf16( unsigned char * bC , const unsigned char* bA , unsigned Aheight,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Awidth = Bheight;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                gf16v_madd( bC , & bA[ k*size_batch ] , gf16v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
        bA += (Awidth)*size_batch;
    }
}

void batch_mat_madd_gf256( unsigned char * bC , const unsigned char* bA , unsigned Aheight,
        const unsigned char* B , unsigned Bheight, unsigned size_Bcolvec , unsigned Bwidth, unsigned size_batch )
{
    unsigned Awidth = Bheight;
    for(unsigned i=0;i<Aheight;i++) {
        for(unsigned j=0;j<Bwidth;j++) {
            for(unsigned k=0;k<Bheight;k++) {
                gf256v_madd( bC , & bA[ k*size_batch ] , gf256v_get_ele( &B[j*size_Bcolvec] , k ) , size_batch );
            }
            bC += size_batch;
        }
        bA += (Awidth)*size_batch;
    }
}



//IF_CRYPTO_CORE:EOF

////////////////////  Section: "quadratric" matrix evaluation  ///////////////////////////////




void batch_quad_trimat_eval_gf16( unsigned char * y, const unsigned char * trimat, const unsigned char * x, unsigned dim , unsigned size_batch )
{
///
///    assert( dim <= 128 );
///    assert( size_batch <= 128 );
    unsigned char tmp[256];

    unsigned char _x[256];
    for(unsigned i=0;i<dim;i++) _x[i] = gf16v_get_ele( x , i );

    gf256v_set_zero( y , size_batch );
    for(unsigned i=0;i<dim;i++) {
        gf256v_set_zero( tmp , size_batch );
        for(unsigned j=i;j<dim;j++) {
           gf16v_madd( tmp , trimat , _x[j] , size_batch );
           trimat += size_batch;
        }
        gf16v_madd( y , tmp , _x[i] , size_batch );
    }
}

void batch_quad_trimat_eval_gf256( unsigned char * y, const unsigned char * trimat, const unsigned char * x, unsigned dim , unsigned size_batch )
{
///
///    assert( dim <= 256 );
///    assert( size_batch <= 256 );
    unsigned char tmp[256];

    unsigned char _x[256];
    for(unsigned i=0;i<dim;i++) _x[i] = gf256v_get_ele( x , i );

    gf256v_set_zero( y , size_batch );
    for(unsigned i=0;i<dim;i++) {
        gf256v_set_zero( tmp , size_batch );
        for(unsigned j=i;j<dim;j++) {
           gf256v_madd( tmp , trimat , _x[j] , size_batch );
           trimat += size_batch;
        }
        gf256v_madd( y , tmp , _x[i] , size_batch );
    }
}







void batch_quad_recmat_eval_gf16( unsigned char * z, const unsigned char * y, unsigned dim_y, const unsigned char * mat,
        const unsigned char * x, unsigned dim_x , unsigned size_batch )
{
///
///    assert( dim_x <= 128 );
///    assert( dim_y <= 128 );
///    assert( size_batch <= 128 );
    unsigned char tmp[128];

    unsigned char _x[128];
    for(unsigned i=0;i<dim_x;i++) _x[i] = gf16v_get_ele( x , i );
    unsigned char _y[128];
    for(unsigned i=0;i<dim_y;i++) _y[i] = gf16v_get_ele( y , i );

    gf256v_set_zero( z , size_batch );
    for(unsigned i=0;i<dim_y;i++) {
        gf256v_set_zero( tmp , size_batch );
        for(unsigned j=0;j<dim_x;j++) {
           gf16v_madd( tmp , mat , _x[j] , size_batch );
           mat += size_batch;
        }
        gf16v_madd( z , tmp , _y[i] , size_batch );
    }
}


void batch_quad_recmat_eval_gf256( unsigned char * z, const unsigned char * y, unsigned dim_y, const unsigned char * mat,
        const unsigned char * x, unsigned dim_x , unsigned size_batch )
{
///
///    assert( dim_x <= 128 );
///    assert( dim_y <= 128 );
///    assert( size_batch <= 128 );
    unsigned char tmp[128];

    unsigned char _x[128];
    for(unsigned i=0;i<dim_x;i++) _x[i] = gf256v_get_ele( x , i );
    unsigned char _y[128];
    for(unsigned i=0;i<dim_y;i++) _y[i] = gf256v_get_ele( y , i );

    gf256v_set_zero( z , size_batch );
    for(unsigned i=0;i<dim_y;i++) {
        gf256v_set_zero( tmp , size_batch );
        for(unsigned j=0;j<dim_x;j++) {
           gf256v_madd( tmp , mat , _x[j] , size_batch );
           mat += size_batch;
        }
        gf256v_madd( z , tmp , _y[i] , size_batch );
    }
}




