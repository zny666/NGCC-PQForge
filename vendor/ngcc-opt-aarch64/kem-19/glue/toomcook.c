/* Toom-Cook 4-way / Karatsuba multiplication with 16-bit NEON lanes.
 * All arithmetic is modular mod 2^16 exactly as the reference int16_t code. */
#include "toomcook.h"
#include <stdint.h>
#include <string.h>
#include <arm_neon.h>

#define OVERFLOWING_MUL(X, Y) ((int16_t)((int32_t)(X) * (int32_t)(Y)))
#define KARATSUBA_N N_SB
#define N_SB (LORE_N >> 2)
#define N_SB_RES (2 * N_SB - 1)

static void karatsuba_simple(const int16_t *a_1, const int16_t *b_1,
                             int16_t *result_final)
{
    int16_t d01[KARATSUBA_N / 2 - 1];
    int16_t d0123[KARATSUBA_N / 2 - 1];
    int16_t d23[KARATSUBA_N / 2 - 1];
    int16_t result_d01[KARATSUBA_N - 1];
    int32_t i, j;
    const int q = KARATSUBA_N / 4;

    memset(result_d01, 0, (KARATSUBA_N - 1) * sizeof(int16_t));
    memset(d01, 0, (KARATSUBA_N / 2 - 1) * sizeof(int16_t));
    memset(d0123, 0, (KARATSUBA_N / 2 - 1) * sizeof(int16_t));
    memset(d23, 0, (KARATSUBA_N / 2 - 1) * sizeof(int16_t));
    memset(result_final, 0, (2 * KARATSUBA_N - 1) * sizeof(int16_t));

    for (i = 0; i < q; i++) {
        int16_t acc1 = a_1[i], acc2 = a_1[i + q];
        int16_t acc3 = a_1[i + 2 * q], acc4 = a_1[i + 3 * q];
        int16x8_t va1 = vdupq_n_s16(acc1), va2 = vdupq_n_s16(acc2);
        int16x8_t va3 = vdupq_n_s16(acc3), va4 = vdupq_n_s16(acc4);
        int16x8_t va12 = vaddq_s16(va1, va2), va34 = vaddq_s16(va3, va4);
        int16x8_t va13 = vaddq_s16(va1, va3), va24 = vaddq_s16(va2, va4);
        int16x8_t vaall = vaddq_s16(va13, va24);
        for (j = 0; j < q; j += 8) {
            int16x8_t b0 = vld1q_s16(b_1 + j);
            int16x8_t b1 = vld1q_s16(b_1 + j + q);
            int16x8_t b2 = vld1q_s16(b_1 + j + 2 * q);
            int16x8_t b3 = vld1q_s16(b_1 + j + 3 * q);
            int16x8_t t;

            t = vld1q_s16(result_final + i + j);
            vst1q_s16(result_final + i + j, vaddq_s16(t, vmulq_s16(va1, b0)));
            t = vld1q_s16(result_final + i + j + 2 * q);
            vst1q_s16(result_final + i + j + 2 * q, vaddq_s16(t, vmulq_s16(va2, b1)));
            t = vld1q_s16(result_final + i + j + 4 * q);
            vst1q_s16(result_final + i + j + 4 * q, vaddq_s16(t, vmulq_s16(va3, b2)));
            t = vld1q_s16(result_final + i + j + 6 * q);
            vst1q_s16(result_final + i + j + 6 * q, vaddq_s16(t, vmulq_s16(va4, b3)));

            t = vld1q_s16(d01 + i + j);
            vst1q_s16(d01 + i + j,
                      vaddq_s16(t, vmulq_s16(vaddq_s16(b0, b1), va12)));
            t = vld1q_s16(d23 + i + j);
            vst1q_s16(d23 + i + j,
                      vaddq_s16(t, vmulq_s16(va34, vaddq_s16(b2, b3))));
            t = vld1q_s16(result_d01 + i + j);
            vst1q_s16(result_d01 + i + j,
                      vaddq_s16(t, vmulq_s16(vaddq_s16(b0, b2), va13)));
            t = vld1q_s16(result_d01 + i + j + 2 * q);
            vst1q_s16(result_d01 + i + j + 2 * q,
                      vaddq_s16(t, vmulq_s16(vaddq_s16(b1, b3), va24)));
            t = vld1q_s16(d0123 + i + j);
            vst1q_s16(d0123 + i + j,
                      vaddq_s16(t, vmulq_s16(vaddq_s16(vaddq_s16(b0, b1),
                                                       vaddq_s16(b2, b3)), vaall)));
        }
    }

    for (i = 0; i + 8 <= KARATSUBA_N / 2 - 1; i += 8) {
        int16x8_t t0123 = vld1q_s16(d0123 + i);
        int16x8_t t01 = vld1q_s16(d01 + i);
        int16x8_t t23 = vld1q_s16(d23 + i);
        t0123 = vsubq_s16(t0123, vaddq_s16(vld1q_s16(result_d01 + i),
                                           vld1q_s16(result_d01 + i + 2 * q)));
        t01 = vsubq_s16(t01, vaddq_s16(vld1q_s16(result_final + i),
                                       vld1q_s16(result_final + i + 2 * q)));
        t23 = vsubq_s16(t23, vaddq_s16(vld1q_s16(result_final + i + 4 * q),
                                       vld1q_s16(result_final + i + 6 * q)));
        vst1q_s16(d0123 + i, t0123);
        vst1q_s16(d01 + i, t01);
        vst1q_s16(d23 + i, t23);
    }
    for (; i < KARATSUBA_N / 2 - 1; i++) {
        d0123[i] -= (int16_t)(result_d01[i] + result_d01[i + 2 * q]);
        d01[i] -= (int16_t)(result_final[i] + result_final[i + 2 * q]);
        d23[i] -= (int16_t)(result_final[i + 4 * q] + result_final[i + 6 * q]);
    }

    for (i = 0; i + 8 <= KARATSUBA_N / 2 - 1; i += 8) {
        vst1q_s16(result_d01 + i + q,
                  vaddq_s16(vld1q_s16(result_d01 + i + q), vld1q_s16(d0123 + i)));
        vst1q_s16(result_final + i + q,
                  vaddq_s16(vld1q_s16(result_final + i + q), vld1q_s16(d01 + i)));
        vst1q_s16(result_final + i + 5 * q,
                  vaddq_s16(vld1q_s16(result_final + i + 5 * q), vld1q_s16(d23 + i)));
    }
    for (; i < KARATSUBA_N / 2 - 1; i++) {
        result_d01[i + q] += d0123[i];
        result_final[i + q] += d01[i];
        result_final[i + 5 * q] += d23[i];
    }

    for (i = 0; i + 8 <= KARATSUBA_N - 1; i += 8) {
        vst1q_s16(result_d01 + i,
                  vsubq_s16(vld1q_s16(result_d01 + i),
                            vaddq_s16(vld1q_s16(result_final + i),
                                      vld1q_s16(result_final + i + KARATSUBA_N))));
    }
    for (; i < KARATSUBA_N - 1; i++)
        result_d01[i] -= (int16_t)(result_final[i] + result_final[i + KARATSUBA_N]);

    for (i = 0; i + 8 <= KARATSUBA_N - 1; i += 8) {
        vst1q_s16(result_final + i + KARATSUBA_N / 2,
                  vaddq_s16(vld1q_s16(result_final + i + KARATSUBA_N / 2),
                            vld1q_s16(result_d01 + i)));
    }
    for (; i < KARATSUBA_N - 1; i++)
        result_final[i + KARATSUBA_N / 2] += result_d01[i];
}

static void toom_cook_4way(const int16_t *a1, const int16_t *b1, int16_t *result)
{
    int16_t inv3 = -21845, inv9 = -29127, inv15 = -4369;
    int16_t aw1[N_SB], aw2[N_SB], aw3[N_SB], aw4[N_SB], aw5[N_SB], aw6[N_SB], aw7[N_SB];
    int16_t bw1[N_SB], bw2[N_SB], bw3[N_SB], bw4[N_SB], bw5[N_SB], bw6[N_SB], bw7[N_SB];
    int16_t w1[N_SB_RES] = {0}, w2[N_SB_RES] = {0}, w3[N_SB_RES] = {0},
            w4[N_SB_RES] = {0}, w5[N_SB_RES] = {0}, w6[N_SB_RES] = {0},
            w7[N_SB_RES] = {0};
    const int16_t *A0 = a1, *A1 = &a1[N_SB], *A2 = &a1[2 * N_SB], *A3 = &a1[3 * N_SB];
    const int16_t *B0 = b1, *B1 = &b1[N_SB], *B2 = &b1[2 * N_SB], *B3 = &b1[3 * N_SB];
    int i, j;

    for (j = 0; j < N_SB; j += 8) {
        int16x8_t a0 = vld1q_s16(A0 + j), a1v = vld1q_s16(A1 + j);
        int16x8_t a2 = vld1q_s16(A2 + j), a3 = vld1q_s16(A3 + j);
        int16x8_t b0 = vld1q_s16(B0 + j), b1v = vld1q_s16(B1 + j);
        int16x8_t b2 = vld1q_s16(B2 + j), b3 = vld1q_s16(B3 + j);
        int16x8_t r4, r5, r6, r7;

        /* a side */
        r4 = vaddq_s16(a0, a2); r5 = vaddq_s16(a1v, a3);
        vst1q_s16(aw3 + j, vaddq_s16(r4, r5));
        vst1q_s16(aw4 + j, vsubq_s16(r4, r5));
        r4 = vshlq_n_s16(vaddq_s16(vshlq_n_s16(a0, 2), a2), 1);
        r5 = vaddq_s16(vshlq_n_s16(a1v, 2), a3);
        vst1q_s16(aw5 + j, vaddq_s16(r4, r5));
        vst1q_s16(aw6 + j, vsubq_s16(r4, r5));
        vst1q_s16(aw2 + j, vaddq_s16(vaddq_s16(vshlq_n_s16(a3, 3), vshlq_n_s16(a2, 2)),
                                     vaddq_s16(vshlq_n_s16(a1v, 1), a0)));
        vst1q_s16(aw7 + j, a0);
        vst1q_s16(aw1 + j, a3);

        /* b side */
        r4 = vaddq_s16(b0, b2); r5 = vaddq_s16(b1v, b3);
        vst1q_s16(bw3 + j, vaddq_s16(r4, r5));
        vst1q_s16(bw4 + j, vsubq_s16(r4, r5));
        r4 = vshlq_n_s16(vaddq_s16(vshlq_n_s16(b0, 2), b2), 1);
        r5 = vaddq_s16(vshlq_n_s16(b1v, 2), b3);
        vst1q_s16(bw5 + j, vaddq_s16(r4, r5));
        vst1q_s16(bw6 + j, vsubq_s16(r4, r5));
        vst1q_s16(bw2 + j, vaddq_s16(vaddq_s16(vshlq_n_s16(b3, 3), vshlq_n_s16(b2, 2)),
                                     vaddq_s16(vshlq_n_s16(b1v, 1), b0)));
        vst1q_s16(bw7 + j, b0);
        vst1q_s16(bw1 + j, b3);
    }

    karatsuba_simple(aw1, bw1, w1);
    karatsuba_simple(aw2, bw2, w2);
    karatsuba_simple(aw3, bw3, w3);
    karatsuba_simple(aw4, bw4, w4);
    karatsuba_simple(aw5, bw5, w5);
    karatsuba_simple(aw6, bw6, w6);
    karatsuba_simple(aw7, bw7, w7);

    for (i = 0; i < N_SB_RES; ++i) {
        int16_t r0 = w1[i], r1 = w2[i], r2 = w3[i], r3 = w4[i];
        int16_t r4 = w5[i], r5 = w6[i], r6 = w7[i];
        r1 += r4; r5 -= r4; r3 = (int16_t)((r3 - r2) >> 1);
        r4 -= r0; r4 -= (int16_t)((int32_t)r6 * 64); r4 = (int16_t)((int32_t)r4 * 2 + r5);
        r2 += r3; r1 -= (int16_t)((int32_t)r2 * 64 + r2);
        r2 -= r6; r2 -= r0; r1 += (int16_t)(45 * r2);
        r4 = (int16_t)(((int64_t)(r4 - (int32_t)r2 * 8) * inv3) >> 3);
        r5 += r1; r1 = (int16_t)(((int64_t)(r1 + (int32_t)r3 * 16) * inv9) >> 1);
        r3 = (int16_t)(-(r3 + r1)); r5 = (int16_t)(((int64_t)(30 * r1 - r5) * inv15) >> 2);
        r2 -= r4; r1 -= r5;
        result[i] += r6;
        result[i + N_SB] += r5;
        result[i + 2 * N_SB] += r4;
        result[i + 3 * N_SB] += r3;
        result[i + 4 * N_SB] += r2;
        result[i + 5 * N_SB] += r1;
        result[i + 6 * N_SB] += r0;
    }
}

void poly_mul_acc(const int16_t a[LORE_N], const int16_t b[LORE_N], int16_t res[LORE_N])
{
    int16_t c[2 * LORE_N] = {0};
    toom_cook_4way(a, b, c);
    for (int i = 0; i < LORE_N; i += 8) {
        vst1q_s16(res + i, vaddq_s16(vld1q_s16(res + i),
                    vsubq_s16(vld1q_s16(c + i), vld1q_s16(c + i + LORE_N))));
    }
}
