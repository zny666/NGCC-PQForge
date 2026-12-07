/* SPDX-License-Identifier: MIT */
#include <arm_neon.h>
#define bf64_mul bf64_mul_predecessor
#define bf128_mul bf128_mul_predecessor
#define bf128_mul_inplace bf128_mul_inplace_predecessor
#define bf128_mul_64_inplace bf128_mul_64_inplace_predecessor
#define bf192_mul bf192_mul_predecessor
#define bf192_mul_inplace bf192_mul_inplace_predecessor
#define bf192_mul_64_inplace bf192_mul_64_inplace_predecessor
#define bf256_mul bf256_mul_predecessor
#define bf256_mul_inplace bf256_mul_inplace_predecessor
#define bf256_mul_64_inplace bf256_mul_64_inplace_predecessor
#include "../../../ngcc/sign-28/Implementations/Reference_Implementation/sydo_160f/src/fields.c"
#undef bf64_mul
#undef bf128_mul
#undef bf128_mul_inplace
#undef bf128_mul_64_inplace
#undef bf192_mul
#undef bf192_mul_inplace
#undef bf192_mul_64_inplace
#undef bf256_mul
#undef bf256_mul_inplace
#undef bf256_mul_64_inplace

static inline void reduced_product(uint64_t *out, const uint64_t *a,
                                    const uint64_t *b, unsigned n, uint64_t mod) {
  uint64_t p[8] = {0};
  for (unsigned i = 0; i < n; ++i)
    for (unsigned j = 0; j < n; ++j) {
      uint64x2_t t = vreinterpretq_u64_p128(vmull_p64(a[i],b[j]));
      p[i+j] ^= vgetq_lane_u64(t,0);
      p[i+j+1] ^= vgetq_lane_u64(t,1);
    }
  for (unsigned j = 2*n; j-- > n;) {
    uint64x2_t t = vreinterpretq_u64_p128(vmull_p64(p[j],mod));
    p[j] = 0;
    p[j-n] ^= vgetq_lane_u64(t,0);
    p[j-n+1] ^= vgetq_lane_u64(t,1);
  }
  memcpy(out,p,n*8);
}
bf64_t bf64_mul(bf64_t a, bf64_t b) {
  uint64x2_t p = vreinterpretq_u64_p128(vmull_p64(a,b));
  uint64x2_t f = vreinterpretq_u64_p128(vmull_p64(vgetq_lane_u64(p,1),bf64_modulus));
  uint64x2_t g = vreinterpretq_u64_p128(vmull_p64(vgetq_lane_u64(f,1),bf64_modulus));
  return vgetq_lane_u64(p,0) ^ vgetq_lane_u64(f,0) ^ vgetq_lane_u64(g,0);
}
#define DEFINE_FIELD(N,W) \
void bf##N##_mul(bf##N##_t *out, const bf##N##_t *a, const bf##N##_t *b) { \
  uint64_t x[W],y[W],z[W]; \
  for (unsigned i=0;i<W;++i) { x[i]=BF_VALUE(*a,i); y[i]=BF_VALUE(*b,i); } \
  reduced_product(z,x,y,W,bf##N##_modulus); \
  for (unsigned i=0;i<W;++i) BF_VALUE(*out,i)=z[i]; \
} \
void bf##N##_mul_inplace(bf##N##_t *a,const bf##N##_t *b) { bf##N##_mul(a,a,b); } \
void bf##N##_mul_64_inplace(bf##N##_t *a,bf64_t b) { \
  bf##N##_t t = {0}; BF_VALUE(t,0)=b; bf##N##_mul(a,a,&t); \
}
DEFINE_FIELD(128,2)
DEFINE_FIELD(192,3)
DEFINE_FIELD(256,4)
