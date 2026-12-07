/******************************************************************************
 * BIKE_MLThre -- RVA23 word-level gf2x overlay (port of AArch64 ntl_core).
 * The reference xor_cyclic_shift / poly_from_bytes / ntl_split_polynomial scan
 * R_BITS one bit at a time. Here polynomials are packed into uint64 words and
 * the cyclic rotation x^s p mod (x^r+1) = (p<<s)^(p>>(r-s)) is done word-wise.
 * ntl_mod_mul builds a doubled cyclic buffer p2 once and accumulates each sparse
 * rotation with a vectorized funnel-shift kernel (asm/bike.S pqf_bike_rot).
 ******************************************************************************/
#include <string.h>
#include <stdint.h>

#include "ntl.h"

#define WORD_BITS 64U
#define POLY_WORDS DIVIDE_AND_CEIL((R_BITS + 1ULL), WORD_BITS)
#define R_WORDS DIVIDE_AND_CEIL(R_BITS, WORD_BITS)
#define R_TAIL ((uint32_t)(R_BITS % 64U))
#define R_TAIL_MASK ((UINT64_C(1) << R_TAIL) - 1)

void pqf_bike_rot(uint64_t *res, const uint64_t *p2, uint32_t off, size_t base, size_t n);

static void mask_unused_bits(OUT uint8_t a[R_SIZE])
{
    const uint32_t bits_in_last_byte = R_BITS % 8ULL;
    if (bits_in_last_byte != 0)
        a[R_SIZE - 1] &= (uint8_t)((1U << bits_in_last_byte) - 1U);
}

static uint8_t get_bit(IN const uint8_t *in, IN const uint32_t bit_idx)
{
    return (uint8_t)((in[bit_idx / 8U] >> (bit_idx % 8U)) & 1U);
}

static void set_bit(OUT uint8_t *out, IN const uint32_t bit_idx, IN const uint8_t bit)
{
    if (bit)
        out[bit_idx / 8U] |= (uint8_t)(1U << (bit_idx % 8U));
}

static uint32_t count_ones(IN const uint8_t in[R_SIZE])
{
    uint32_t count = 0;
    for (uint32_t i = 0; i < R_SIZE; i++)
        count += (uint32_t)__builtin_popcount((unsigned int)in[i]);
    return count;
}

static void ring_from_bytes(uint64_t out[R_WORDS], const uint8_t in[R_SIZE])
{
    const size_t full = R_SIZE / sizeof(uint64_t);
    memset(out, 0, sizeof(uint64_t) * R_WORDS);
    memcpy(out, in, full * sizeof(uint64_t));
    memcpy((uint8_t *)out + full * sizeof(uint64_t),
           in + full * sizeof(uint64_t), R_SIZE % sizeof(uint64_t));
    out[R_WORDS - 1] &= R_TAIL_MASK;
}

static uint64_t ring_window(const uint64_t p[R_WORDS], int64_t bit)
{
    if (bit <= -64 || bit >= (int64_t)R_BITS)
        return 0;
    if (bit < 0)
        return p[0] << (unsigned)(-bit);
    const size_t word = (size_t)bit / 64;
    const unsigned off = (unsigned)(bit % 64);
    uint64_t v = p[word] >> off;
    if (off && word + 1 < R_WORDS)
        v |= p[word + 1] << (64 - off);
    return v;
}

static uint64_t rotated_word(const uint64_t p[R_WORDS], uint32_t shift, size_t word)
{
    const int64_t bit = (int64_t)(64 * word) - (int64_t)shift;
    return ring_window(p, bit) ^ ring_window(p, bit + (int64_t)R_BITS);
}

/* word-level cyclic rotation-xor (scalar funnel; used by the Euclidean inverse) */
static void xor_ring_rotation(uint64_t res[R_WORDS], const uint64_t p[R_WORDS], uint32_t shift)
{
    shift %= R_BITS;
    for (size_t word = 0; word < R_WORDS; word++)
        res[word] ^= rotated_word(p, shift, word);
    res[R_WORDS - 1] &= R_TAIL_MASK;
}

/* doubled cyclic buffer: p2[j] = word j of the infinite r-periodic repetition */
static void build_p2(uint64_t *p2, const uint64_t packed[R_WORDS])
{
    uint64_t pext[R_WORDS + 1];
    memcpy(pext, packed, sizeof(uint64_t) * R_WORDS);
    pext[R_WORDS - 1] &= R_TAIL_MASK;
    const uint64_t first = pext[0];
    pext[R_WORDS - 1] |= first << R_TAIL;
    pext[R_WORDS] = first >> (64 - R_TAIL);
    for (size_t j = 0; j < 2 * R_WORDS + 1; j++)
    {
        const uint64_t start = (64 * j) % R_BITS;
        const size_t w = (size_t)(start / 64);
        const unsigned off = (unsigned)(start % 64);
        p2[j] = off ? ((pext[w] >> off) | (pext[w + 1] << (64 - off))) : pext[w];
    }
}

static int ring_overlap(const void *a, const void *b)
{
    const uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x >= y ? x - y < R_SIZE : y - x < R_SIZE;
}

static void poly_mask(OUT uint64_t a[POLY_WORDS])
{
    const uint32_t used_bits = (R_BITS + 1ULL) % WORD_BITS;
    if (used_bits != 0)
        a[POLY_WORDS - 1] &= (1ULL << used_bits) - 1ULL;
}

static void poly_set_bit(OUT uint64_t a[POLY_WORDS], IN const uint32_t bit_idx)
{
    a[bit_idx / WORD_BITS] |= 1ULL << (bit_idx % WORD_BITS);
}

static void poly_from_bytes(OUT uint64_t out[POLY_WORDS], IN const uint8_t in[R_SIZE])
{
    memset(out, 0, sizeof(uint64_t) * POLY_WORDS);
    ring_from_bytes(out, in);
}

static int32_t poly_degree(IN const uint64_t a[POLY_WORDS], int32_t upper)
{
    for (int32_t i = upper / (int32_t)WORD_BITS; i >= 0; i--)
    {
        uint64_t word = a[i];
        if (i == (int32_t)POLY_WORDS - 1)
        {
            const uint32_t used_bits = (R_BITS + 1ULL) % WORD_BITS;
            if (used_bits != 0)
                word &= (1ULL << used_bits) - 1ULL;
        }
        if (word != 0)
            return (int32_t)(i * WORD_BITS + (WORD_BITS - 1U - __builtin_clzll(word)));
    }
    return -1;
}

static void poly_xor_shift(OUT uint64_t dest[POLY_WORDS], IN const uint64_t src[POLY_WORDS],
        IN const uint32_t shift, IN const int32_t src_degree)
{
    const uint32_t word_shift = shift / WORD_BITS;
    const uint32_t bit_shift = shift % WORD_BITS;
    for (int32_t i = src_degree / (int32_t)WORD_BITS; i >= 0; i--)
    {
        const uint64_t word = src[i];
        if (word == 0)
            continue;
        if ((uint32_t)i + word_shift < POLY_WORDS)
            dest[i + word_shift] ^= word << bit_shift;
        if ((bit_shift != 0) && ((uint32_t)i + word_shift + 1U < POLY_WORDS))
            dest[i + word_shift + 1U] ^= word >> (WORD_BITS - bit_shift);
    }
    poly_mask(dest);
}

void ntl_add(OUT uint8_t res_bin[R_SIZE], IN const uint8_t a_bin[R_SIZE], IN const uint8_t b_bin[R_SIZE])
{
    for (uint32_t i = 0; i < R_SIZE; i++)
        res_bin[i] = a_bin[i] ^ b_bin[i];
    mask_unused_bits(res_bin);
}

void ntl_mod_inv(OUT uint8_t res_bin[R_SIZE], IN const uint8_t a_bin[R_SIZE])
{
    uint64_t uv[2][POLY_WORDS];
    uint64_t gg[2][R_WORDS] = {{0}};
    uint64_t *u = uv[0], *v = uv[1];
    uint64_t *g1 = gg[0], *g2 = gg[1];

    memset(res_bin, 0, R_SIZE);
    poly_from_bytes(u, a_bin);
    memset(v, 0, sizeof(uv[1]));
    poly_set_bit(v, 0);
    poly_set_bit(v, R_BITS);
    g1[0] = 1;

    int32_t deg_u = poly_degree(u, (int32_t)R_BITS);
    int32_t deg_v = (int32_t)R_BITS;
    while (deg_u != 0)
    {
        if (deg_u < 0)
        {
            memset(res_bin, 0, R_SIZE);
            return;
        }
        if (deg_u < deg_v)
        {
            uint64_t *tmp = u; u = v; v = tmp;
            tmp = g1; g1 = g2; g2 = tmp;
            const int32_t degree = deg_u; deg_u = deg_v; deg_v = degree;
        }
        const uint32_t shift = (uint32_t)(deg_u - deg_v);
        poly_xor_shift(u, v, shift, deg_v);
        xor_ring_rotation(g1, g2, shift);
        deg_u = poly_degree(u, deg_u);
    }
    memcpy(res_bin, g1, R_SIZE);
    mask_unused_bits(res_bin);
}

void ntl_mod_mul(OUT uint8_t res_bin[R_SIZE], IN const uint8_t a_bin[R_SIZE], IN const uint8_t b_bin[R_SIZE])
{
    const uint8_t *sparse = a_bin;
    const uint8_t *poly = b_bin;
    memset(res_bin, 0, R_SIZE);
    if (count_ones(b_bin) < count_ones(a_bin))
    {
        sparse = b_bin;
        poly = a_bin;
    }
    if (ring_overlap(res_bin, a_bin) || ring_overlap(res_bin, b_bin))
    {
        for (uint32_t i = 0; i < R_BITS; ++i)
            if (get_bit(sparse, i))
                for (uint32_t j = 0; j < R_BITS; ++j)
                    if (get_bit(poly, j))
                    {
                        const uint32_t k = (i + j) % R_BITS;
                        res_bin[k / 8] ^= (uint8_t)(1U << (k % 8));
                    }
        mask_unused_bits(res_bin);
        return;
    }
    uint64_t packed[R_WORDS], support[R_WORDS], resw[R_WORDS], p2[2 * R_WORDS + 1];
    ring_from_bytes(packed, poly);
    ring_from_bytes(support, sparse);
    memset(resw, 0, sizeof(resw));
    build_p2(p2, packed);
    for (size_t word = 0; word < R_WORDS; ++word)
    {
        uint64_t bits = support[word];
        while (bits)
        {
            const unsigned bit = (unsigned)__builtin_ctzll(bits);
            const uint32_t shift = (uint32_t)(64 * word + bit);
            const uint32_t rs = (uint32_t)(R_BITS - shift);
            pqf_bike_rot(resw, p2, rs % 64, rs / 64, R_WORDS);
            bits &= bits - 1;
        }
    }
    resw[R_WORDS - 1] &= R_TAIL_MASK;
    memcpy(res_bin, resw, R_SIZE);
    mask_unused_bits(res_bin);
}

void ntl_split_polynomial(OUT uint8_t e0[R_SIZE], OUT uint8_t e1[R_SIZE], IN const uint8_t e[N_SIZE])
{
    memset(e0, 0, R_SIZE);
    memset(e1, 0, R_SIZE);
    for (uint32_t i = 0; i < R_BITS; i++)
    {
        set_bit(e0, i, get_bit(e, i));
        set_bit(e1, i, get_bit(e, R_BITS + i));
    }
    mask_unused_bits(e0);
    mask_unused_bits(e1);
}