#include <arm_neon.h>

int poly_chknorm(const poly *a, int32_t B)
{
    for (unsigned i=0;i<N;i+=8) {
        int32x4_t x=vabsq_s32(vld1q_s32(a->coeffs+i));
        int32x4_t y=vabsq_s32(vld1q_s32(a->coeffs+i+4));
        if (vmaxvq_s32(vmaxq_s32(x,y))>=B) return 1;
    }
    return 0;
}
