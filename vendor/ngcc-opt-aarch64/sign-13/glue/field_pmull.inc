#include <arm_neon.h>

/* The reference limb order is the little-endian polynomial coefficient order. */
#define REF_CLMUL64(out_, a_, b_)                                      \
    do {                                                              \
        uint64x2_t gw_product_ = vreinterpretq_u64_p128(                \
            vmull_p64((poly64_t)(a_), (poly64_t)(b_)));                 \
        vst1q_u64((out_), gw_product_);                                \
    } while (0)
