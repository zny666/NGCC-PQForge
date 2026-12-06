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
uint64_t poly_sqnorm(const poly *a)
{
    uint64x2_t acc=vdupq_n_u64(0);
    for (unsigned i=0;i<N;i+=8) {
        int32x4_t x=vld1q_s32(a->coeffs+i),y=vld1q_s32(a->coeffs+i+4);
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_low_s32(x),vget_low_s32(x))));
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_high_s32(x),vget_high_s32(x))));
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_low_s32(y),vget_low_s32(y))));
        acc=vaddq_u64(acc,vreinterpretq_u64_s64(vmull_s32(vget_high_s32(y),vget_high_s32(y))));
    }
    return vaddvq_u64(acc);
}
