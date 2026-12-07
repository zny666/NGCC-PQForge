
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "decoder.h"
#include "gf2x.h"

#define PQF_PLANES 8

void pqf_upc_rot(const uint64_t *sp2_src0, uint32_t r, uint64_t *planes, size_t n, size_t stride);
void pqf_flip(uint64_t *e, const uint64_t *planes, const uint64_t *tok, size_t n, size_t stride);

static uint32_t get_hamming_weight(const uint8_t *w)
{
    uint32_t weight = 0;
    for (size_t i = 0; i < R_SIZE_BYTES; i++) {
        uint32_t byte = w[i];
        byte -= (byte >> 1) & UINT32_C(0x55);
        byte = (byte & UINT32_C(0x33)) + ((byte >> 2) & UINT32_C(0x33));
        weight += (byte + (byte >> 4)) & UINT32_C(0x0f);
    }
    return weight;
}

static uint32_t get_threshold(uint32_t sum_init, uint32_t unsat, size_t iter)
{
    double Tp = COA_FP * sum_init + COB_FP;
    double M = (PARAM_D + 1.0) / 2.0;
    uint32_t t;
    if (iter == 0) t = (uint32_t)ceil(Tp) + PARAM_DELTA;
    else if (iter == 1) t = (uint32_t)ceil((2.0 * Tp + M) / 3.0) + PARAM_DELTA;
    else if (iter == 2) t = (uint32_t)ceil((Tp + 2.0 * M) / 3.0) + PARAM_DELTA;
    else t = (uint32_t)ceil(M) + PARAM_DELTA;
    uint32_t fs = (uint32_t)ceil(COA_FP * unsat + COB_FP);
    uint32_t mask = -(fs < t);
    return (t & ~mask) | (fs & mask);
}

static inline uint64_t pqf_window(const uint64_t *sp, size_t start)
{
    size_t src = start >> 6;
    unsigned r = (unsigned)(start & 63);
    return r ? ((sp[src] >> r) | (sp[src + 1] << (64 - r))) : sp[src];
}

/* Build sp_ext (n+1 words, one cyclic period + wrap) then sp2 (2n words, two
 * periods) so each rotation's windows are a wrap-free funnel shift. */
static void pqf_build_sp2(const uint8_t *s, uint64_t *sp_ext, uint64_t *sp2, size_t n)
{
    memcpy(sp_ext, s, R_SIZE_BYTES);
    sp_ext[n - 1] &= R_64_LAST_MASK;
    uint64_t first = sp_ext[0];
    sp_ext[n - 1] |= first << R_64_LAST_BITS;
    sp_ext[n] = first >> (64 - R_64_LAST_BITS);
    for (size_t j = 0; j < 2 * n; j++)
        sp2[j] = pqf_window(sp_ext, (64 * j) % PARAM_R);
}

static void pqf_upc_planes(const uint8_t *s, const uint32_t *idx, uint64_t *planes,
                           uint64_t *sp_ext, uint64_t *sp2, size_t n, size_t stride)
{
    memset(planes, 0, PQF_PLANES * stride * sizeof(uint64_t));
    pqf_build_sp2(s, sp_ext, sp2, n);
    for (size_t k = 0; k < PARAM_D; k++) {
        size_t start = idx[k];
        pqf_upc_rot(sp2 + (start >> 6), (uint32_t)(start & 63), planes, n, stride);
    }
}

static void pqf_flip_planes(uint8_t *e, const uint64_t *planes, uint32_t threshold,
                            size_t n, size_t stride)
{
    uint64_t tok[PQF_PLANES + 1];
    for (int p = 0; p < PQF_PLANES; p++)
        tok[p] = ((threshold >> p) & 1) ? ~UINT64_C(0) : 0;
    tok[PQF_PLANES] = 0;
    uint64_t *ew = (uint64_t *)e;
    pqf_flip(ew, planes, tok, n, stride);
    ew[n - 1] &= R_64_LAST_MASK;
}

static void pqf_calculate_syndrome(
    uint8_t *s, const uint8_t *s_init, const uint8_t *e0, const uint8_t *e1, const uint8_t *e2,
    const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
    memcpy(s, s_init, R_SIZE_BYTES);
    uint8_t *temp = (uint8_t *)calloc(R_ZMM_SIZE_BYTES, sizeof(uint8_t));
    if (temp == NULL) return;
    for (size_t k = 0; k < PARAM_D; k++) { gf2x_shift(temp, e0, idx0[k]); gf2x_add(s, s, temp); }
    for (size_t k = 0; k < PARAM_D; k++) { gf2x_shift(temp, e1, idx1[k]); gf2x_add(s, s, temp); }
    for (size_t k = 0; k < PARAM_D; k++) { gf2x_shift(temp, e2, idx2[k]); gf2x_add(s, s, temp); }
    free(temp);
}

static void pqf_bit_flip_decode(
    uint8_t *e0, uint8_t *e1, uint8_t *e2,
    const uint8_t *s_init, const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
    const size_t n = R_SIZE_64;
    const size_t stride = (n + 1) & ~(size_t)1;
    uint64_t *planes = (uint64_t *)malloc(PQF_PLANES * stride * sizeof(uint64_t));
    uint64_t *sp_ext = (uint64_t *)malloc((n + 1) * sizeof(uint64_t));
    uint64_t *sp2 = (uint64_t *)malloc(2 * n * sizeof(uint64_t));
    uint8_t *s = (uint8_t *)calloc(R_ZMM_SIZE_BYTES, sizeof(uint8_t));
    if (!planes || !sp_ext || !sp2 || !s) goto cleanup;
    memcpy(s, s_init, R_ZMM_SIZE_BYTES);
    uint32_t sum_init = get_hamming_weight(s);
    uint32_t unsat = sum_init;
    for (size_t iter = 0; iter < BIT_FLIP_ITER; iter++) {
        uint32_t threshold = get_threshold(sum_init, unsat, iter);
        pqf_upc_planes(s, idx0, planes, sp_ext, sp2, n, stride);
        pqf_flip_planes(e0, planes, threshold, n, stride);
        pqf_upc_planes(s, idx1, planes, sp_ext, sp2, n, stride);
        pqf_flip_planes(e1, planes, threshold, n, stride);
        pqf_upc_planes(s, idx2, planes, sp_ext, sp2, n, stride);
        pqf_flip_planes(e2, planes, threshold, n, stride);
        pqf_calculate_syndrome(s, s_init, e0, e1, e2, idx0, idx1, idx2);
        unsat = get_hamming_weight(s);
    }
cleanup:
    free(s); free(planes); free(sp_ext); free(sp2);
}

void calc_upc_block(const uint8_t *s, const uint32_t *idx, uint32_t *unsat_cnt)
{
    for (size_t i = 0; i < PARAM_R; i++) {
        uint32_t count = 0;
        for (size_t k = 0; k < PARAM_D; k++) {
            uint32_t idx_to = (uint32_t)((i + idx[k]) % PARAM_R);
            count += (s[idx_to >> 3] >> (idx_to & 7)) & 1;
        }
        unsat_cnt[i] = count;
    }
}

void flip_bits(uint8_t *e, const uint32_t *unsat_cnt, uint32_t threshold)
{
    size_t idx = 0;
    for (size_t i = 0; i < R_SIZE_BYTES; i++) {
        uint8_t byte = 0;
        for (size_t j = 0; j < 8 && idx < PARAM_R; j++, idx++)
            byte |= (uint8_t)(unsat_cnt[idx] >= threshold) << j;
        e[i] ^= byte;
    }
}

void calculate_syndrome(uint8_t *s, const uint8_t *s_init, const uint8_t *e0, const uint8_t *e1, const uint8_t *e2,
    const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{ pqf_calculate_syndrome(s, s_init, e0, e1, e2, idx0, idx1, idx2); }

void bit_flip_decode(uint8_t *e0, uint8_t *e1, uint8_t *e2, const uint8_t *s_init,
    const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{ pqf_bit_flip_decode(e0, e1, e2, s_init, idx0, idx1, idx2); }

void decode(uint8_t *e0, uint8_t *e1, uint8_t *e2, const uint8_t *s,
    const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{ pqf_bit_flip_decode(e0, e1, e2, s, idx0, idx1, idx2); }
