/* Frozen helpers provide packing and mat_add/sub; all products run in .S. */
#include "neon/matrix_neon_internal.h"
#include "asm/kernels.h"
int pqf_scloud_gemm16x16(uint32_t out[16][16], const uint16_t *,
                       const uint16_t *, size_t);
#include "hash.h"
#if defined(SCLOUDPLUS_FAMILY_SHAKE)
void pqf_scloud_shake128x2(uint8_t *, uint8_t *, size_t,
                         const uint8_t *, const uint8_t *, size_t);
void pqf_scloud_shake128x8(uint8_t *, size_t, size_t, const uint8_t *, uint32_t);
#endif
#if defined(SCLOUDPLUS_FAMILY_AES)
#include "aes.h"
#endif

#define NB ((scloudplus_nbar + 7) & ~7)
#if defined(SCLOUDPLUS_FAMILY_SHAKE) && defined(SCLOUDPLUS_SHAKE_ASM_SME)
#define PACKSTRIDE (((scloudplus_a_bytes_per_row + SHAKE128_RATE - 1) / SHAKE128_RATE) * SHAKE128_RATE)
#else
#define PACKSTRIDE scloudplus_a_padded_bytes_per_row
#endif
_Static_assert(scloudplus_m % 8 == 0 && scloudplus_n % 16 == 0,
               "Assembly matrix tile dimensions");
_Static_assert(scloudplus_mbar % 4 == 0, "Assembly output row tile");

typedef struct {
#if defined(SCLOUDPLUS_FAMILY_AES)
    uint8_t schedule[176];
#else
    uint8_t seed[scloudplus_seedA_bytes];
#endif
} a_state;

static void a_init(a_state *st, const uint8_t *seed)
{
#if defined(SCLOUDPLUS_FAMILY_AES)
    AES128_load_schedule(seed, st->schedule);
#else
    memcpy(st->seed, seed, sizeof(st->seed));
#endif
}

static void a_rows8(a_state *st, size_t start, uint16_t *rows)
{
    uint8_t packed[8 * PACKSTRIDE + 16];
    /* Each x16 decoder reads 20 useful bytes plus six lookup-window bytes.
     * Generators fill every useful byte, including their fallback paths.
     * Initialize only the six-byte row tails before generating the rows;
     * a tail may cross a stride boundary and is then overwritten by that row.
     */
    _Static_assert(PACKSTRIDE >= scloudplus_a_bytes_per_row,
                   "A-row byte stride");
    for (size_t r = 0; r < 8; ++r)
        memset(packed + r * PACKSTRIDE + scloudplus_a_bytes_per_row, 0, 6);
#if defined(SCLOUDPLUS_FAMILY_AES)
    AES128_CTR_zero_sch((uint32_t)(start * scloudplus_a_blocks_per_row),
                       8 * scloudplus_a_blocks_per_row, st->schedule, packed);
#elif defined(SCLOUDPLUS_FAMILY_SHAKE)
#if defined(SCLOUDPLUS_SHAKE_ASM_SME)
    pqf_scloud_shake128x8(packed, PACKSTRIDE,
                         scloudplus_a_bytes_per_row, st->seed, (uint32_t)start);
#else
    uint8_t in[2][scloudplus_seedA_bytes + 4];
    memcpy(in[0], st->seed, scloudplus_seedA_bytes);
    memcpy(in[1], st->seed, scloudplus_seedA_bytes);
    for (size_t r = 0; r < 8; r += 2) {
        for (size_t k = 0; k < 2; ++k)
            for (size_t j = 0; j < 4; ++j)
                in[k][scloudplus_seedA_bytes + j] =
                    (uint8_t)((start + r + k) >> (8 * j));
        pqf_scloud_shake128x2(
            packed + r * scloudplus_a_padded_bytes_per_row,
            packed + (r + 1) * scloudplus_a_padded_bytes_per_row,
            scloudplus_a_bytes_per_row, in[0], in[1], sizeof(in[0]));
    }
#endif
#elif defined(SCLOUDPLUS_FAMILY_SM3)
    uint8_t *out[8];
    for (size_t r = 0; r < 8; ++r)
        out[r] = packed + r * scloudplus_a_padded_bytes_per_row;
    sm3_bounded_xof8_a_rows(out, scloudplus_a_bytes_per_row, st->seed,
                           (uint32_t)start);
#endif
    for (size_t r = 0; r < 8; ++r)
        for (size_t j = 0; j < scloudplus_n; j += 16)
            unpack10_x16(packed + r * PACKSTRIDE +
                         j * 10 / 8, rows + r * scloudplus_n + j);
}

static void transpose_s(const uint16_t *s, uint16_t *st)
{
    for (size_t k = 0; k < scloudplus_n; ++k) {
        for (size_t j = 0; j < scloudplus_nbar; ++j)
            st[k * NB + j] = s[j * scloudplus_n + k];
        for (size_t j = scloudplus_nbar; j < NB; ++j)
            st[k * NB + j] = 0;
    }
}

static void product4(uint16_t *out, const uint16_t *a, const uint16_t *b,
                     const uint16_t *e, size_t k, size_t astride)
{
    uint16_t tile[4 * NB] = {0};
    if (e)
        for (size_t r = 0; r < 4; ++r)
            memcpy(tile + r * NB, e + r * scloudplus_nbar,
                   scloudplus_nbar * sizeof(uint16_t));
    for (size_t j = 0; j < NB; j += 8)
        pqf_scloud_gemm4x8(tile + j, a, b + j, k, 2 * astride,
                          2 * NB, 2 * NB);
    for (size_t r = 0; r < 4; ++r)
        memcpy(out + r * scloudplus_nbar, tile + r * NB,
               scloudplus_nbar * sizeof(uint16_t));
}

void mul_as_e(const uint8_t *seed, const uint16_t *s,
              const uint16_t *e, uint16_t *b)
{
#if defined(SCLOUDPLUS_ASM_SME)
    _Static_assert(scloudplus_m % 16 == 0, "SME A-row tile");
    uint16_t bp[scloudplus_n/2][16][2];
    uint16_t ap[scloudplus_n/2][16][2], rows[16*scloudplus_n];
    uint32_t tile[16][16];
    a_state state;
    for (size_t k = 0; k < scloudplus_n; k += 2)
        for (size_t j = 0; j < 16; ++j)
            for (size_t t = 0; t < 2; ++t)
                bp[k/2][j][t] = j < scloudplus_nbar ?
                    s[j*scloudplus_n+k+t] : 0;
    a_init(&state, seed);
    for (size_t i = 0; i < scloudplus_m; i += 16) {
        a_rows8(&state, i, rows);
        a_rows8(&state, i+8, rows+8*scloudplus_n);
        for (size_t k = 0; k < scloudplus_n; k += 8)
            for (size_t r = 0; r < 16; r += 4) {
                uint32x4_t a = vreinterpretq_u32_u16(vld1q_u16(rows+(r+0)*scloudplus_n+k));
                uint32x4_t b0 = vreinterpretq_u32_u16(vld1q_u16(rows+(r+1)*scloudplus_n+k));
                uint32x4_t c = vreinterpretq_u32_u16(vld1q_u16(rows+(r+2)*scloudplus_n+k));
                uint32x4_t d = vreinterpretq_u32_u16(vld1q_u16(rows+(r+3)*scloudplus_n+k));
                uint64x2_t ab0 = vreinterpretq_u64_u32(vzip1q_u32(a,b0));
                uint64x2_t cd0 = vreinterpretq_u64_u32(vzip1q_u32(c,d));
                uint64x2_t ab1 = vreinterpretq_u64_u32(vzip2q_u32(a,b0));
                uint64x2_t cd1 = vreinterpretq_u64_u32(vzip2q_u32(c,d));
                vst1q_u16(&ap[k/2+0][r][0], vreinterpretq_u16_u64(vzip1q_u64(ab0,cd0)));
                vst1q_u16(&ap[k/2+1][r][0], vreinterpretq_u16_u64(vzip2q_u64(ab0,cd0)));
                vst1q_u16(&ap[k/2+2][r][0], vreinterpretq_u16_u64(vzip1q_u64(ab1,cd1)));
                vst1q_u16(&ap[k/2+3][r][0], vreinterpretq_u16_u64(vzip2q_u64(ab1,cd1)));
            }
        if (!pqf_scloud_gemm16x16(tile, (const uint16_t *)ap,
                                 (const uint16_t *)bp, scloudplus_n)) {
            for (size_t r = 0; r < 16; ++r)
                for (size_t j = 0; j < scloudplus_nbar; ++j)
                    b[(i+r)*scloudplus_nbar+j] =
                        (uint16_t)(tile[r][j]+e[(i+r)*scloudplus_nbar+j]);
        } else {
            uint16_t st[scloudplus_n * NB];
            transpose_s(s, st);
            for (size_t r = 0; r < 16; r += 4)
                product4(b+(i+r)*scloudplus_nbar, rows+r*scloudplus_n,
                         st, e+(i+r)*scloudplus_nbar, scloudplus_n, scloudplus_n);
        }
    }
    memset(&state, 0, sizeof(state));
#else
    uint16_t st[scloudplus_n * NB], rows[8 * scloudplus_n];
    a_state state;
    transpose_s(s, st);
    a_init(&state, seed);
    for (size_t i = 0; i < scloudplus_m; i += 8) {
        a_rows8(&state, i, rows);
        for (size_t r = 0; r < 8; r += 4)
            product4(b + (i + r) * scloudplus_nbar,
                     rows + r * scloudplus_n, st,
                     e + (i + r) * scloudplus_nbar,
                     scloudplus_n, scloudplus_n);
    }
    memset(&state, 0, sizeof(state));
#endif
}

void mul_sa_e(const uint8_t *seed, const uint16_t *s,
              uint16_t *e, uint16_t *c)
{
    uint16_t rows[8 * scloudplus_n];
    a_state state;
    if (c != e)
        memcpy(c, e, 2 * scloudplus_mbar * scloudplus_n);
    a_init(&state, seed);
    for (size_t i = 0; i < scloudplus_m; i += 8) {
        a_rows8(&state, i, rows);
        for (size_t p = 0; p < scloudplus_mbar; p += 2)
            pqf_scloud_sa2(c + p * scloudplus_n,
                          c + (p + 1) * scloudplus_n, rows,
                          s + p * scloudplus_m + i,
                          s + (p + 1) * scloudplus_m + i, scloudplus_n);
    }
    memset(&state, 0, sizeof(state));
}

void mul_cs(uint16_t *c, uint16_t *s, uint16_t *out)
{
    uint16_t st[scloudplus_n * NB];
    transpose_s(s, st);
    for (size_t r = 0; r < scloudplus_mbar; r += 4)
        product4(out + r * scloudplus_nbar, c + r * scloudplus_n,
                 st, NULL, scloudplus_n, scloudplus_n);
}

void mul_sb_e(const uint16_t *s, const uint16_t *b,
              const uint16_t *e, uint16_t *out)
{
    uint16_t bp[scloudplus_m * NB];
    for (size_t r = 0; r < scloudplus_m; ++r) {
        memcpy(bp + r * NB, b + r * scloudplus_nbar,
               2 * scloudplus_nbar);
        for (size_t j = scloudplus_nbar; j < NB; ++j)
            bp[r * NB + j] = 0;
    }
    for (size_t r = 0; r < scloudplus_mbar; r += 4)
        product4(out + r * scloudplus_nbar, s + r * scloudplus_m,
                 bp, e + r * scloudplus_nbar, scloudplus_m, scloudplus_m);
}
