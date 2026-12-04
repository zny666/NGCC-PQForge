#include "viper_arith.h"
#include <stdint.h>
#include <stdio.h>
#include <string.h>

void oracle_conv64(uint16_t *, const uint16_t *, const uint16_t *);
void oracle_poly_mul(vpoly, const vpoly, const vpoly);
void oracle_matvec(vpolyvec, vpoly [VIPER_K][VIPER_K], const vpolyvec);
void oracle_matTvec(vpolyvec, vpoly [VIPER_K][VIPER_K], const vpolyvec);
void oracle_dot(vpoly, const vpolyvec, const vpolyvec);
void pqf_viper_conv64(uint16_t *, const uint16_t *, const uint16_t *);
void pqf_viper_eval(uint16_t *, const uint16_t *);

static uint32_t state = 0x763231ab;
static uint16_t next(void)
{
    state ^= state << 13;
    state ^= state >> 17;
    state ^= state << 5;
    return (uint16_t)state;
}

static int equal(const uint16_t *a, const uint16_t *b, size_t n,
                 const char *operation, unsigned trial)
{
    for (size_t i = 0; i < n; ++i)
        if (a[i] != b[i]) {
            fprintf(stderr, "%s level=%d trial=%u index=%zu got=%u want=%u\n",
                    operation, VIPER_LEVEL, trial, i, a[i], b[i]);
            return 0;
        }
    return 1;
}

static void fill(uint16_t *out, size_t n, unsigned trial)
{
    for (size_t i = 0; i < n; ++i) {
        switch (trial % 8) {
        case 0: out[i] = 0; break;
        case 1: out[i] = 65535; break;
        case 2: out[i] = (i & 1) ? 65535 : 0; break;
        case 3: out[i] = (uint16_t)(1u << (i % 16)); break;
        case 4: out[i] = next() & VIPER_Q_MASK; break;
        case 5: out[i] = (uint16_t)(i * 257u); break;
        default: out[i] = next(); break;
        }
    }
}

int main(void)
{
    vpoly a, b, got, want;
    uint16_t e[7][64], ew[7][64];
    /* Halfword-aligned, deliberately not 16-byte-aligned, guarded outputs. */
    uint16_t guarded[130], conv[128];
    for (unsigned trial = 0; trial < 1024; ++trial) {
        fill(a, VIPER_N, trial);
        fill(b, VIPER_N, trial + 3);
        guarded[0] = 0xa55a;
        guarded[129] = 0x5aa5;
        memset(guarded + 1, 0xcc, 256);
        pqf_viper_conv64(guarded + 1, a, b);
        oracle_conv64(conv, a, b);
        if (!equal(guarded + 1, conv, 128, "conv64", trial) ||
            guarded[0] != 0xa55a || guarded[129] != 0x5aa5) return 1;
        pqf_viper_eval(&e[0][0], a);
        for (size_t j = 0; j < 64; ++j) {
            uint16_t a0 = a[j], a1 = a[j + 64];
            uint16_t a2 = a[j + 128], a3 = a[j + 192];
            ew[0][j] = a3;
            ew[1][j] = (a3 << 3) + (a2 << 2) + (a1 << 1) + a0;
            ew[2][j] = a0 + a2 + a1 + a3;
            ew[3][j] = a0 + a2 - a1 - a3;
            ew[4][j] = 8 * a0 + 2 * a2 + 4 * a1 + a3;
            ew[5][j] = 8 * a0 + 2 * a2 - 4 * a1 - a3;
            ew[6][j] = a0;
        }
        if (!equal(&e[0][0], &ew[0][0], 448, "eval", trial)) return 1;
        poly_mul_basebackend_ref(got, a, b);
        oracle_poly_mul(want, a, b);
        if (!equal(got, want, VIPER_N, "poly", trial)) return 1;
    }
    vpoly A[VIPER_K][VIPER_K];
    vpolyvec s, out, reference;
    for (unsigned trial = 0; trial < 32; ++trial) {
        fill(&A[0][0][0], VIPER_K * VIPER_K * VIPER_N, trial);
        fill(&s[0][0], VIPER_K * VIPER_N, trial + 4);
        matvec_basebackend_ref(out, A, s);
        oracle_matvec(reference, A, s);
        if (!equal(&out[0][0], &reference[0][0], VIPER_K * VIPER_N,
                   "matvec", trial)) return 1;
        matTvec_basebackend_ref(out, A, s);
        oracle_matTvec(reference, A, s);
        if (!equal(&out[0][0], &reference[0][0], VIPER_K * VIPER_N,
                   "matTvec", trial)) return 1;
        dot_basebackend_ref(got, s, A[0]);
        oracle_dot(want, s, A[0]);
        if (!equal(got, want, VIPER_N, "dot", trial)) return 1;
    }
    printf("level=%d kernels=pass poly_trials=1024 matrix_trials=32\n", VIPER_LEVEL);
    return 0;
}
