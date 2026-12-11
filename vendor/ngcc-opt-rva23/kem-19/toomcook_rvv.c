#include "toomcook.h"
#include <stdint.h>
#include <string.h>
#include <riscv_vector.h>

/* Wrapping int16 multiply-accumulate into memory, matching OVERFLOWING_MUL and
 * the int16_t accumulator additions of the reference. */
#define PQF_MAC(dst, scalar, vec, vl)                                          \
    __riscv_vse16_v_i16m2((dst), __riscv_vadd_vv_i16m2(                        \
        __riscv_vle16_v_i16m2((dst), (vl)),                                    \
        __riscv_vmul_vx_i16m2((vec), (scalar), (vl)), (vl)), (vl))

#define OVERFLOWING_MUL(X, Y) ((int16_t)((int32_t)(X) * (int32_t)(Y)))
#define KARATSUBA_N N_SB
#define N_SB (LORE_N >> 2)
#define N_SB_RES (2 * N_SB - 1)

/*************************************************
* Name:        karatsuba_simple
*
* Description: A simple implementation of the Karatsuba multiplication algorithm.
* This function is used as a base case for the Toom-Cook algorithm.
*
* Arguments:   - const int16_t *a_1:          pointer to the first input polynomial
* - const int16_t *b_1:          pointer to the second input polynomial
* - int16_t *result_final: pointer to the output polynomial
**************************************************/
static void karatsuba_simple(const int16_t *a_1, const int16_t *b_1,
                             int16_t *result_final) {
    int16_t d01[KARATSUBA_N / 2 - 1];
    int16_t d0123[KARATSUBA_N / 2 - 1];
    int16_t d23[KARATSUBA_N / 2 - 1];
    int16_t result_d01[KARATSUBA_N - 1];
    int32_t i, j;

    memset(result_d01, 0, (KARATSUBA_N - 1) * sizeof(int16_t));
    memset(d01, 0, (KARATSUBA_N / 2 - 1) * sizeof(int16_t));
    memset(d0123, 0, (KARATSUBA_N / 2 - 1) * sizeof(int16_t));
    memset(d23, 0, (KARATSUBA_N / 2 - 1) * sizeof(int16_t));
    memset(result_final, 0, (2 * KARATSUBA_N - 1) * sizeof(int16_t));

    int16_t acc1, acc2, acc3, acc4, acc5, acc6, acc7, acc8, acc9, acc10;
    for (i = 0; i < KARATSUBA_N / 4; i++) {
        acc1 = a_1[i]; acc2 = a_1[i + KARATSUBA_N / 4];
        acc3 = a_1[i + 2 * KARATSUBA_N / 4]; acc4 = a_1[i + 3 * KARATSUBA_N / 4];
        {
            /* a-side sums are loop-invariant in j; the reference recomputes them
             * per iteration from int16_t acc variables, so they wrap the same. */
            const int16_t s01 = (int16_t)(acc1 + acc2);
            const int16_t s23 = (int16_t)(acc3 + acc4);
            const int16_t s02 = (int16_t)(acc1 + acc3);
            const int16_t s13 = (int16_t)(acc2 + acc4);
            const int16_t s0123 = (int16_t)(s02 + s13);
            const unsigned Q = KARATSUBA_N / 4;
            size_t jj = 0;
            while (jj < Q) {
                size_t vl = __riscv_vsetvl_e16m2(Q - jj);
                vint16m2_t b0 = __riscv_vle16_v_i16m2(b_1 + jj, vl);
                vint16m2_t b1 = __riscv_vle16_v_i16m2(b_1 + jj + Q, vl);
                vint16m2_t b2 = __riscv_vle16_v_i16m2(b_1 + jj + 2 * Q, vl);
                vint16m2_t b3 = __riscv_vle16_v_i16m2(b_1 + jj + 3 * Q, vl);
                vint16m2_t b01 = __riscv_vadd_vv_i16m2(b0, b1, vl);
                vint16m2_t b23 = __riscv_vadd_vv_i16m2(b2, b3, vl);
                vint16m2_t b02 = __riscv_vadd_vv_i16m2(b0, b2, vl);
                vint16m2_t b13 = __riscv_vadd_vv_i16m2(b1, b3, vl);
                vint16m2_t b0123 = __riscv_vadd_vv_i16m2(b02, b13, vl);
                PQF_MAC(result_final + i + jj, acc1, b0, vl);
                PQF_MAC(result_final + i + jj + 2 * Q, acc2, b1, vl);
                PQF_MAC(d01 + i + jj, s01, b01, vl);
                PQF_MAC(result_final + i + jj + 4 * Q, acc3, b2, vl);
                PQF_MAC(result_final + i + jj + 6 * Q, acc4, b3, vl);
                PQF_MAC(d23 + i + jj, s23, b23, vl);
                PQF_MAC(result_d01 + i + jj, s02, b02, vl);
                PQF_MAC(result_d01 + i + jj + 2 * Q, s13, b13, vl);
                PQF_MAC(d0123 + i + jj, s0123, b0123, vl);
                jj += vl;
            }
        }
    }
    for (i = 0; i < KARATSUBA_N / 2 - 1; i++) {
        d0123[i] -= (int16_t)(result_d01[i] + result_d01[i + 2 * KARATSUBA_N / 4]);
        d01[i] -= (int16_t)(result_final[i] + result_final[i + 2 * KARATSUBA_N / 4]);
        d23[i] -= (int16_t)(result_final[i + 4 * KARATSUBA_N / 4] + result_final[i + 6 * KARATSUBA_N / 4]);
    }
    for (i = 0; i < KARATSUBA_N / 2 - 1; i++) {
        result_d01[i + KARATSUBA_N / 4] += d0123[i];
        result_final[i + KARATSUBA_N / 4] += d01[i];
        result_final[i + 5 * KARATSUBA_N / 4] += d23[i];
    }
    for (i = 0; i < KARATSUBA_N - 1; i++) {
       result_d01[i] -= (int16_t)(result_final[i] + result_final[i + KARATSUBA_N]);
    }
    for (i = 0; i < KARATSUBA_N - 1; i++) {
        result_final[i + KARATSUBA_N / 2] += result_d01[i];
    }
}

/*************************************************
* Name:        toom_cook_4way
*
* Description: Toom-Cook 4-way multiplication algorithm.
*
* Arguments:   - const int16_t *a1:     pointer to the first input polynomial
* - const int16_t *b1:     pointer to the second input polynomial
* - int16_t *result: pointer to the output polynomial
**************************************************/
static void toom_cook_4way(const int16_t *a1, const int16_t *b1, int16_t *result) {
    //int16_t inv3 = 43691, inv9 = 36409, inv15 = 61167; 
    int16_t inv3 = -21845, inv9 = -29127, inv15 = -4369;
    int16_t aw1[N_SB], aw2[N_SB], aw3[N_SB], aw4[N_SB], aw5[N_SB], aw6[N_SB], aw7[N_SB];
    int16_t bw1[N_SB], bw2[N_SB], bw3[N_SB], bw4[N_SB], bw5[N_SB], bw6[N_SB], bw7[N_SB];
    int16_t w1[N_SB_RES] = {0}, w2[N_SB_RES] = {0}, w3[N_SB_RES] = {0},
            w4[N_SB_RES] = {0}, w5[N_SB_RES] = {0}, w6[N_SB_RES] = {0},
            w7[N_SB_RES] = {0};
    int16_t r0, r1, r2, r3, r4, r5, r6, r7;
    const int16_t *A0, *A1, *A2, *A3, *B0, *B1, *B2, *B3;
    
    A0 = a1; A1 = &a1[N_SB]; A2 = &a1[2 * N_SB]; A3 = &a1[3 * N_SB];
    B0 = b1; B1 = &b1[N_SB]; B2 = &b1[2 * N_SB]; B3 = &b1[3 * N_SB];

    int i, j;
    for (j = 0; j < N_SB; ++j) {
        r0 = A0[j]; r1 = A1[j]; r2 = A2[j]; r3 = A3[j];
        r4 = r0 + r2; r5 = r1 + r3; r6 = r4 + r5; r7 = r4 - r5;
        aw3[j] = r6; aw4[j] = r7;
        r4 = (int16_t)(((int32_t)r0 * 4 + r2) * 2); r5 = (int16_t)((int32_t)r1 * 4 + r3);
        r6 = r4 + r5; r7 = r4 - r5;
        aw5[j] = r6; aw6[j] = r7;
        r4 = (int16_t)((int32_t)r3 * 8 + (int32_t)r2 * 4 + (int32_t)r1 * 2 + r0);
        aw2[j] = r4; aw7[j] = r0; aw1[j] = r3;
    }
    for (j = 0; j < N_SB; ++j) {
        r0 = B0[j]; r1 = B1[j]; r2 = B2[j]; r3 = B3[j];
        r4 = r0 + r2; r5 = r1 + r3; r6 = r4 + r5; r7 = r4 - r5;
        bw3[j] = r6; bw4[j] = r7;
        r4 = (int16_t)(((int32_t)r0 * 4 + r2) * 2); r5 = (int16_t)((int32_t)r1 * 4 + r3);
        r6 = r4 + r5; r7 = r4 - r5;
        bw5[j] = r6; bw6[j] = r7;
       r4 = (int16_t)((int32_t)r3 * 8 + (int32_t)r2 * 4 + (int32_t)r1 * 2 + r0);
        bw2[j] = r4; bw7[j] = r0; bw1[j] = r3;
    }
    
    karatsuba_simple(aw1, bw1, w1); karatsuba_simple(aw2, bw2, w2);
    karatsuba_simple(aw3, bw3, w3); karatsuba_simple(aw4, bw4, w4);
    karatsuba_simple(aw5, bw5, w5); karatsuba_simple(aw6, bw6, w6);
    karatsuba_simple(aw7, bw7, w7);

    for (i = 0; i < N_SB_RES; ++i) {
        r0 = w1[i]; r1 = w2[i]; r2 = w3[i]; r3 = w4[i];
        r4 = w5[i]; r5 = w6[i]; r6 = w7[i];
        r1 += r4; r5 -= r4; r3 = (int16_t)((r3 - r2) >> 1);
        r4 -= r0; r4 -= (int16_t)((int32_t)r6 * 64); r4 = (int16_t)((int32_t)r4 * 2 + r5);
        r2 += r3; r1 -= (int16_t)((int32_t)r2 * 64 + r2);
        r2 -= r6; r2 -= r0; r1 += (int16_t)(45 * r2);
        r4 = (int16_t)(((int64_t)(r4 - (int32_t)r2 * 8) * inv3) >> 3);
        r5 += r1; r1 = (int16_t)(((int64_t)(r1 + (int32_t)r3 * 16) * inv9) >> 1);
        r3 = (int16_t)(-(r3 + r1)); r5 = (int16_t)(((int64_t)(30 * r1 - r5) * inv15) >> 2);
        r2 -= r4; r1 -= r5;
        // Accumulate results with N_SB offsets.
        result[i] += r6; 
        result[i + N_SB] += r5; 
        result[i + 2 * N_SB] += r4;
        result[i + 3 * N_SB] += r3; 
        result[i + 4 * N_SB] += r2; 
        result[i + 5 * N_SB] += r1;
        result[i + 6 * N_SB] += r0;
    }
}

/*************************************************
* Name:        poly_mul_acc
*
* Description: Polynomial multiplication with accumulation. This function
* uses Toom-Cook 4-way multiplication and reduces the result
* modulo (X^N + 1).
*
* Arguments:   - const int16_t a[LORE_N]:   the first input polynomial
* - const int16_t b[LORE_N]:   the second input polynomial
* - int16_t res[LORE_N]:       the output polynomial (accumulator)
**************************************************/
void poly_mul_acc(const int16_t a[LORE_N], const int16_t b[LORE_N], int16_t res[LORE_N]) {
    int16_t c[2 * LORE_N] = {0};
    toom_cook_4way(a, b, c);
    for (int i = 0; i < LORE_N; i++) {
        res[i] += (int16_t)(c[i] - c[i + LORE_N]);
    }
}