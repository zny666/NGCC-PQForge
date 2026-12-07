/******************************************************************************
 * BIKE_MLThre
 ******************************************************************************/

#include <string.h>

#include "ntl.h"
#include <arm_neon.h>

#if !defined(__aarch64__) || !defined(__ARM_NEON)
#error "BIKE word rotation requires AArch64 AdvSIMD"
#endif
#if __BYTE_ORDER__ != __ORDER_LITTLE_ENDIAN__
#error "BIKE packed polynomial requires little-endian byte order"
#endif

#define WORD_BITS 64U
#define POLY_WORDS DIVIDE_AND_CEIL((R_BITS + 1ULL), WORD_BITS)
#define R_WORDS DIVIDE_AND_CEIL(R_BITS, WORD_BITS)

_Static_assert(R_BITS % 64U != 0, "supported BIKE tail");
_Static_assert(POLY_WORDS == R_WORDS, "ring and Euclidean storage sizes");

static void ring_from_bytes(uint64_t out[R_WORDS],
                            const uint8_t in[R_SIZE])
{
    const size_t full = R_SIZE / sizeof(uint64_t);
    memset(out, 0, sizeof(uint64_t) * R_WORDS);
    memcpy(out, in, full * sizeof(uint64_t));
    memcpy((uint8_t *)out + full * sizeof(uint64_t),
           in + full * sizeof(uint64_t), R_SIZE % sizeof(uint64_t));
    out[R_WORDS - 1] &= (UINT64_C(1) << (R_BITS % 64U)) - 1;
}

/* A zero-extended 64-bit window of the canonical r-bit polynomial. */
static uint64_t ring_window(const uint64_t p[R_WORDS], int64_t bit)
{
    if (bit <= -64 || bit >= (int64_t)R_BITS)
        return 0;
    if (bit < 0)
        return p[0] << (unsigned)(-bit);
    const size_t word = (size_t)bit / 64;
    const unsigned off = (unsigned)bit % 64;
    uint64_t v = p[word] >> off;
    if (off && word + 1 < R_WORDS)
        v |= p[word + 1] << (64 - off);
    return v;
}

static uint64_t rotated_word(const uint64_t p[R_WORDS],
                             uint32_t shift, size_t word)
{
    const int64_t bit = (int64_t)(64 * word) - shift;
    return ring_window(p, bit) ^ ring_window(p, bit + (int64_t)R_BITS);
}

/* x^s p mod (x^r+1) = (p << s) XOR (p >> (r-s)), truncated to r bits. */
static void xor_packed_rotation(uint8_t res[R_SIZE],
                                const uint64_t p[R_WORDS], uint32_t shift)
{
    size_t byte = 0;
    shift %= R_BITS;
    for (; byte + 16 <= R_SIZE; byte += 16)
    {
        const uint64_t pair[2] = {
            rotated_word(p, shift, byte / 8),
            rotated_word(p, shift, byte / 8 + 1)
        };
        vst1q_u8(res + byte, veorq_u8(vld1q_u8(res + byte),
                       vreinterpretq_u8_u64(vld1q_u64(pair))));
    }
    for (; byte < R_SIZE; )
    {
        uint64_t v = rotated_word(p, shift, byte / 8);
        size_t n = R_SIZE - byte;
        if (n > 8)
            n = 8;
        if (byte + n == R_SIZE)
            v &= (UINT64_C(1) << (R_BITS - byte * 8)) - 1;
        for (size_t k = 0; k < n; ++k)
            res[byte + k] ^= (uint8_t)(v >> (8 * k));
        byte += n;
    }
}

static void xor_ring_rotation(uint64_t res[R_WORDS],
                              const uint64_t p[R_WORDS], uint32_t shift)
{
#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
    shift %= R_BITS;
    if (!shift) {
        for (size_t i = 0; i < R_WORDS; ++i) res[i] ^= p[i];
        return;
    }
    /* Two contiguous, public-size spans and one word crossing the ring seam.
     * Interior windows need no zero-extension or range branches. */
    const size_t seam = shift / 64;
    size_t source = (R_BITS - shift) / 64;
    unsigned offset = (R_BITS - shift) % 64;
    if (offset)
        for (size_t i = 0; i < seam; ++i, ++source)
            res[i] ^= (p[source] >> offset) | (p[source + 1] << (64 - offset));
    else
        for (size_t i = 0; i < seam; ++i, ++source)
            res[i] ^= p[source];
    res[seam] ^= rotated_word(p, shift, seam);
    source = (64 * (seam + 1) - shift) / 64;
    offset = (64 - shift % 64) % 64;
    if (offset) {
        for (size_t i = seam + 1; i < R_WORDS; ++i, ++source)
            res[i] ^= (p[source] >> offset) | (p[source + 1] << (64 - offset));
    } else {
        for (size_t i = seam + 1; i < R_WORDS; ++i, ++source)
            res[i] ^= p[source];
    }
    res[R_WORDS - 1] &= (UINT64_C(1) << (R_BITS % 64U)) - 1;
#else
    size_t word = 0;
    shift %= R_BITS;
    for (; word + 2 <= R_WORDS; word += 2)
    {
        const uint64_t pair[2] = {
            rotated_word(p, shift, word),
            rotated_word(p, shift, word + 1)
        };
        vst1q_u64(res + word, veorq_u64(vld1q_u64(res + word),
                                      vld1q_u64(pair)));
    }
    if (word < R_WORDS)
        res[word] ^= rotated_word(p, shift, word);
    res[R_WORDS - 1] &= (UINT64_C(1) << (R_BITS % 64U)) - 1;
#endif
}

static int ring_overlap(const void *a, const void *b)
{
    const uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x >= y ? x - y < R_SIZE : y - x < R_SIZE;
}

static void mask_unused_bits(OUT uint8_t a[R_SIZE])
{
    const uint32_t bits_in_last_byte = R_BITS % 8ULL;

    if (bits_in_last_byte != 0)
    {
        a[R_SIZE - 1] &= (uint8_t)((1U << bits_in_last_byte) - 1U);
    }
}

static uint8_t get_bit(IN const uint8_t *in, IN const uint32_t bit_idx)
{
    return (uint8_t)((in[bit_idx / 8U] >> (bit_idx % 8U)) & 1U);
}

static void set_bit(OUT uint8_t *out, IN const uint32_t bit_idx, IN const uint8_t bit)
{
    if (bit)
    {
        out[bit_idx / 8U] |= (uint8_t)(1U << (bit_idx % 8U));
    }
}

static uint32_t count_ones(IN const uint8_t in[R_SIZE])
{
    uint32_t count = 0;

    for (uint32_t i = 0; i < R_SIZE; i++)
    {
        count += (uint32_t)__builtin_popcount((unsigned int)in[i]);
    }

    return count;
}

static void xor_cyclic_shift(OUT uint8_t res[R_SIZE],
        IN const uint8_t poly[R_SIZE],
        IN const uint32_t shift)
{
    uint64_t packed[R_WORDS];
    ring_from_bytes(packed, poly);
    xor_packed_rotation(res, packed, shift);
}

static void poly_mask(OUT uint64_t a[POLY_WORDS])
{
    const uint32_t used_bits = (R_BITS + 1ULL) % WORD_BITS;

    if (used_bits != 0)
    {
        a[POLY_WORDS - 1] &= (1ULL << used_bits) - 1ULL;
    }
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
            {
                word &= (1ULL << used_bits) - 1ULL;
            }
        }

        if (word != 0)
        {
            return (int32_t)(i * WORD_BITS + (WORD_BITS - 1U - __builtin_clzll(word)));
        }
    }

    return -1;
}

static void poly_xor_shift(OUT uint64_t dest[POLY_WORDS],
        IN const uint64_t src[POLY_WORDS],
        IN const uint32_t shift, IN const int32_t src_degree)
{
    const uint32_t word_shift = shift / WORD_BITS;
    const uint32_t bit_shift = shift % WORD_BITS;

#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
    /* src_degree + shift <= R_BITS in the Euclidean step. All interior
     * destination words are therefore valid; only the final carry can
     * leave the allocation. Combine adjacent shifted words before storing. */
    const size_t last = (size_t)src_degree / WORD_BITS;
    size_t i = 0;
    if (!bit_shift) {
        for (; i + 2 <= last + 1; i += 2)
            vst1q_u64(dest + word_shift + i,
                      veorq_u64(vld1q_u64(dest + word_shift + i), vld1q_u64(src + i)));
        if (i <= last) dest[word_shift + i] ^= src[i];
    } else {
        dest[word_shift] ^= src[0] << bit_shift;
        i = 1;
        const int64x2_t left = vdupq_n_s64(bit_shift);
        const int64x2_t right = vdupq_n_s64(-(int)(WORD_BITS - bit_shift));
        for (; i + 2 <= last + 1; i += 2) {
            uint64x2_t window = vorrq_u64(vshlq_u64(vld1q_u64(src + i), left),
                                          vshlq_u64(vld1q_u64(src + i - 1), right));
            vst1q_u64(dest + word_shift + i,
                      veorq_u64(vld1q_u64(dest + word_shift + i), window));
        }
        if (i <= last)
            dest[word_shift + i] ^= (src[i] << bit_shift) | (src[i-1] >> (WORD_BITS-bit_shift));
        if (word_shift + last + 1 < POLY_WORDS)
            dest[word_shift + last + 1] ^= src[last] >> (WORD_BITS-bit_shift);
    }
#else
    for (int32_t i = src_degree / (int32_t)WORD_BITS; i >= 0; i--)
    {
        const uint64_t word = src[i];

        if (word == 0)
        {
            continue;
        }

        if ((uint32_t)i + word_shift < POLY_WORDS)
        {
            dest[i + word_shift] ^= word << bit_shift;
        }

        if ((bit_shift != 0) && ((uint32_t)i + word_shift + 1U < POLY_WORDS))
        {
            dest[i + word_shift + 1U] ^= word >> (WORD_BITS - bit_shift);
        }
    }
#endif

    poly_mask(dest);
}

void ntl_add(OUT uint8_t res_bin[R_SIZE],
        IN const uint8_t a_bin[R_SIZE],
        IN const uint8_t b_bin[R_SIZE])
{
    for (uint32_t i = 0; i < R_SIZE; i++)
    {
        res_bin[i] = a_bin[i] ^ b_bin[i];
    }

    mask_unused_bits(res_bin);
}

void ntl_mod_inv(OUT uint8_t res_bin[R_SIZE],
        IN const uint8_t a_bin[R_SIZE])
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
#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
    int32_t bound_g1 = 0, bound_g2 = -1;
#endif
    /* v is unchanged between swaps; subtraction cannot increase deg(u).
     * A nonzero degree-zero GF(2) polynomial is exactly one. */
    while (deg_u != 0)
    {
        if (deg_u < 0)
        {
            memset(res_bin, 0, R_SIZE);
            return;
        }

        if (deg_u < deg_v)
        {
            uint64_t *tmp = u;
            u = v;
            v = tmp;
            tmp = g1;
            g1 = g2;
            g2 = tmp;
            const int32_t degree = deg_u;
            deg_u = deg_v;
            deg_v = degree;
#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
            const int32_t bound = bound_g1;
            bound_g1 = bound_g2;
            bound_g2 = bound;
#endif
        }

        const uint32_t shift = (uint32_t)(deg_u - deg_v);
        poly_xor_shift(u, v, shift, deg_v);
#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
        /* Euclidean coefficients start sparse in degree, not in support.
         * Keep an upper bound and avoid scanning the untouched high words.
         * General ring reduction remains available if the bound wraps. */
        if (bound_g2 >= 0) {
            int32_t next = bound_g2 + (int32_t)shift;
            if (next < (int32_t)R_BITS)
                poly_xor_shift(g1, g2, shift, bound_g2);
            else {
                xor_ring_rotation(g1, g2, shift);
                next = (int32_t)R_BITS - 1;
            }
            if (next > bound_g1) bound_g1 = next;
        }
#else
        xor_ring_rotation(g1, g2, shift);
#endif
        deg_u = poly_degree(u, deg_u);
    }

    memcpy(res_bin, g1, R_SIZE);
    mask_unused_bits(res_bin);
}

void ntl_mod_mul(OUT uint8_t res_bin[R_SIZE],
        IN const uint8_t a_bin[R_SIZE],
        IN const uint8_t b_bin[R_SIZE])
{
    const uint8_t *sparse = a_bin;
    const uint8_t *poly = b_bin;

    memset(res_bin, 0, R_SIZE);

    if (count_ones(b_bin) < count_ones(a_bin))
    {
        sparse = b_bin;
        poly = a_bin;
    }

    /* Retain the reference's clear-before-read and partial-overlap behavior. */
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
    uint64_t packed[R_WORDS], support[R_WORDS];
#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
    uint64_t accumulator[R_WORDS] = {0};
#endif
    ring_from_bytes(packed, poly);
    ring_from_bytes(support, sparse);
    for (size_t word = 0; word < R_WORDS; ++word)
    {
        uint64_t bits = support[word];
        while (bits)
        {
            const unsigned bit = (unsigned)__builtin_ctzll(bits);
#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
            xor_ring_rotation(accumulator, packed, (uint32_t)(64 * word + bit));
#else
            xor_packed_rotation(res_bin, packed, (uint32_t)(64 * word + bit));
#endif
            bits &= bits - 1;
        }
    }

#if defined(BIKE_SECURITY_256) || defined(BIKE_SECURITY_512)
    memcpy(res_bin, accumulator, R_SIZE);
#endif
    mask_unused_bits(res_bin);
}

void ntl_split_polynomial(OUT uint8_t e0[R_SIZE],
        OUT uint8_t e1[R_SIZE],
        IN const uint8_t e[N_SIZE])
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
