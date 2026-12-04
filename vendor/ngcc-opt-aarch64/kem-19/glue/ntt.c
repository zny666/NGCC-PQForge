/* NTT for the Lore ring: NEON butterflies, scalar base-case multiplication.
 * fqmul matches reduce.h: v = (int16_t)(a*b*(-255)); r = (a - v*257) >> 16. */
#include <stdint.h>
#include <arm_neon.h>
#include "params.h"
#include "ntt.h"
#include "reduce.h"

/* Precomputed zeta values for NTT */
int16_t zetas[128] = {
       1,   -16,    64,     4,    -8,   128,     2,   -32,
    -121,  -120,   -34,    30,   -60,   -68,    15,    17,
      81,   -11,    44,    67,   123,    88,   -95,   -22,
     -35,    46,    73,   117,    23,  -111,   -70,    92,
       9,   113,    62,    36,   -72,   124,    18,   -31,
     -61,   -52,   -49,    13,   -26,   -98,  -122,  -104,
     -42,   -99,  -118,    89,    79,    21,   -84,    59,
     -58,  -100,  -114,    25,   -50,    29,  -116,    57,
       3,   -48,   -65,    12,   -24,   127,     6,   -96,
    -106,  -103,  -102,    90,    77,    53,    45,    51,
     -14,   -33,  -125,   -56,   112,     7,   -28,   -66,
    -105,  -119,   -38,    94,    69,   -76,    47,    19,
      27,    82,   -71,   108,    41,   115,    54,   -93,
      74,   101,   110,    39,   -78,   -37,  -109,   -55,
    -126,   -40,   -97,    10,   -20,    63,     5,   -80,
      83,   -43,   -85,    75,   107,    87,   -91,   -86,
};

static inline int16_t mfqmul(int16_t a, int16_t b)
{
    return (int16_t)montgomery_reduce((int64_t)a * b);
}

#ifdef PQF_NTT_EXTERNAL_FQMUL
int16_t fqmul(int16_t a, int16_t b)
{
    return mfqmul(a, b);
}
#endif

static inline int16x4_t fqmul4(int16x4_t a, int16x4_t b)
{
    int32x4_t p = vmulq_s32(vmovl_s16(a), vmovl_s16(b));
    int32x4_t v = vmulq_s32(p, vdupq_n_s32(-255));
    v = vshrq_n_s32(vshlq_n_s32(v, 16), 16);
    int32x4_t t = vsubq_s32(p, vmulq_s32(v, vdupq_n_s32(257)));
    return vmovn_s32(vshrq_n_s32(t, 16));
}

static inline int16x8_t barrett8(int16x8_t a)
{
    const int16x8_t m = vdupq_n_s16(0xFF);
    int16x8_t t = vsubq_s16(vandq_s16(a, m), vshrq_n_s16(a, 8));
    return vsubq_s16(vandq_s16(t, m), vshrq_n_s16(t, 8));
}

static inline int16x4_t barrett4(int16x4_t a)
{
    const int16x4_t m = vdup_n_s16(0xFF);
    int16x4_t t = vsub_s16(vand_s16(a, m), vshr_n_s16(a, 8));
    return vsub_s16(vand_s16(t, m), vshr_n_s16(t, 8));
}

static void ntt_layers(int16_t *r, unsigned int n, unsigned int first,
                       unsigned int stop)
{
    unsigned int len, start, j, k = 1;
    for (len = first; len >= stop; len >>= 1) {
        for (start = 0; start < n; start = j + len) {
            int16_t zeta = zetas[k++];
            int16x8_t vz = vdupq_n_s16(zeta);
            unsigned int end = start + len;
            j = start;
            for (; j + 8 <= end; j += 8) {
                int16x8_t x = vld1q_s16(r + j);
                int16x8_t y = vld1q_s16(r + j + len);
                int16x8_t t = vcombine_s16(
                    fqmul4(vget_low_s16(vz), vget_low_s16(y)),
                    fqmul4(vget_high_s16(vz), vget_high_s16(y)));
                vst1q_s16(r + j, vaddq_s16(x, t));
                vst1q_s16(r + j + len, vsubq_s16(x, t));
            }
            for (; j + 4 <= end; j += 4) {
                int16x4_t x = vld1_s16(r + j);
                int16x4_t y = vld1_s16(r + j + len);
                int16x4_t t = fqmul4(vget_low_s16(vz), y);
                vst1_s16(r + j, vadd_s16(x, t));
                vst1_s16(r + j + len, vsub_s16(x, t));
            }
            for (; j < end; ++j) {
                int16_t t = mfqmul(zeta, r[j + len]);
                r[j + len] = (int16_t)(r[j] - t);
                r[j] = (int16_t)(r[j] + t);
            }
        }
    }
}

static void invntt_layers(int16_t *r, unsigned int n, unsigned int first,
                          unsigned int stop)
{
    unsigned int len, start, j, k = 127;
    for (len = first; len <= stop; len <<= 1) {
        for (start = 0; start < n; start = j + len) {
            int16_t zeta = zetas[k--];
            int16x8_t vz = vdupq_n_s16(zeta);
            unsigned int end = start + len;
            j = start;
            for (; j + 8 <= end; j += 8) {
                int16x8_t x = vld1q_s16(r + j);
                int16x8_t y = vld1q_s16(r + j + len);
                int16x8_t d = vsubq_s16(y, x);
                int16x8_t t = vcombine_s16(
                    fqmul4(vget_low_s16(vz), vget_low_s16(d)),
                    fqmul4(vget_high_s16(vz), vget_high_s16(d)));
                vst1q_s16(r + j, barrett8(vaddq_s16(x, y)));
                vst1q_s16(r + j + len, t);
            }
            for (; j + 4 <= end; j += 4) {
                int16x4_t x = vld1_s16(r + j);
                int16x4_t y = vld1_s16(r + j + len);
                int16x4_t d = vsub_s16(y, x);
                int16x4_t t = fqmul4(vget_low_s16(vz), d);
                vst1_s16(r + j, barrett4(vadd_s16(x, y)));
                vst1_s16(r + j + len, t);
            }
            for (; j < end; ++j) {
                int16_t t = r[j];
                r[j] = barrett_reduce((int16_t)(t + r[j + len]));
                r[j + len] = (int16_t)(r[j + len] - t);
                r[j + len] = mfqmul(zeta, r[j + len]);
            }
        }
    }
}

#if LORE_N == 512
static void basemul4(int16_t r[4], const int16_t a[4], const int16_t b[4],
                     int16_t zeta)
{
    int16x4_t vb = vld1_s16(b);
    int32x4_t p0 = vmovl_s16(fqmul4(vdup_n_s16(a[0]), vb));
    int32x4_t p1 = vmovl_s16(fqmul4(vdup_n_s16(a[1]), vb));
    int32x4_t p2 = vmovl_s16(fqmul4(vdup_n_s16(a[2]), vb));
    int32x4_t p3 = vmovl_s16(fqmul4(vdup_n_s16(a[3]), vb));
    const int32x4_t z = vdupq_n_s32(0);
    int32x4_t clo = vaddq_s32(vaddq_s32(p0, vextq_s32(z, p1, 3)),
                              vaddq_s32(vextq_s32(z, p2, 2), vextq_s32(z, p3, 1)));
    int32x4_t chi = vaddq_s32(vaddq_s32(vextq_s32(p1, z, 3), vextq_s32(p2, z, 2)),
                              vextq_s32(p3, z, 1));
    int32_t c0 = vgetq_lane_s32(clo, 0), c1 = vgetq_lane_s32(clo, 1);
    int32_t c2 = vgetq_lane_s32(clo, 2), c3 = vgetq_lane_s32(clo, 3);
    int32_t c4 = vgetq_lane_s32(chi, 0), c5 = vgetq_lane_s32(chi, 1);
    int32_t c6 = vgetq_lane_s32(chi, 2);
    r[0] = (int16_t)(c0 + mfqmul((int16_t)c4, zeta));
    r[1] = (int16_t)(c1 + mfqmul((int16_t)c5, zeta));
    r[2] = (int16_t)(c2 + mfqmul((int16_t)c6, zeta));
    r[3] = (int16_t)c3;
}

void ntt(int16_t r[512])
{
    ntt_layers(r, 512, 256, 4);
}

void invntt_tomont(int16_t r[512])
{
    invntt_layers(r, 512, 4, 256);
    for (int j = 0; j < 512; j += 8) {
        int16x8_t v = vld1q_s16(r + j);
        int16x8_t t = vcombine_s16(
            fqmul4(vget_low_s16(vdupq_n_s16(255)), vget_low_s16(v)),
            fqmul4(vget_high_s16(vdupq_n_s16(255)), vget_high_s16(v)));
        vst1q_s16(r + j, t);
    }
}

void poly_mul_ntt(int16_t r[512], const int16_t a[512], const int16_t b[512])
{
    for (int i = 0; i < 64; i++) {
        int16_t zeta = zetas[64 + i];
        basemul4(&r[8 * i], &a[8 * i], &b[8 * i], zeta);
        basemul4(&r[8 * i + 4], &a[8 * i + 4], &b[8 * i + 4], (int16_t)-zeta);
    }
}
#elif LORE_N == 768
static void basemul6(int16_t r[6], const int16_t a[6], const int16_t b[6],
                     int16_t zeta)
{
    int32_t c[11] = {0};
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 6; j++)
            c[i + j] += (int32_t)mfqmul(a[i], b[j]);
    r[0] = (int16_t)(c[0] + mfqmul((int16_t)c[6], zeta));
    r[1] = (int16_t)(c[1] + mfqmul((int16_t)c[7], zeta));
    r[2] = (int16_t)(c[2] + mfqmul((int16_t)c[8], zeta));
    r[3] = (int16_t)(c[3] + mfqmul((int16_t)c[9], zeta));
    r[4] = (int16_t)(c[4] + mfqmul((int16_t)c[10], zeta));
    r[5] = (int16_t)c[5];
}

void ntt(int16_t r[768])
{
    ntt_layers(r, 768, 384, 6);
}

void invntt_tomont(int16_t r[768])
{
    invntt_layers(r, 768, 6, 384);
    for (int j = 0; j < 768; j += 8) {
        int16x8_t v = vld1q_s16(r + j);
        int16x8_t t = vcombine_s16(
            fqmul4(vget_low_s16(vdupq_n_s16(255)), vget_low_s16(v)),
            fqmul4(vget_high_s16(vdupq_n_s16(255)), vget_high_s16(v)));
        vst1q_s16(r + j, t);
    }
}

void poly_mul_ntt(int16_t r[768], const int16_t a[768], const int16_t b[768])
{
    for (int i = 0; i < 64; i++) {
        int16_t zeta = zetas[64 + i];
        basemul6(&r[12 * i], &a[12 * i], &b[12 * i], zeta);
        basemul6(&r[12 * i + 6], &a[12 * i + 6], &b[12 * i + 6], (int16_t)-zeta);
    }
}
#endif
