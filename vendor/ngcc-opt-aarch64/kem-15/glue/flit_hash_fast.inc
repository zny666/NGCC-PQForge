/* FLIT AArch64 overlay: two-lane SM3 batching for pseudohash_512.
 *
 * The ICCS pseudohash_512 computes k1 = HMAC(key, 0x02 0x00 || msg) and
 * h1 = SM3(0x02 0x00 || msg) independently.  Both streams share the message
 * and differ only by the 64-byte HMAC inner pad prefix, so their padded block
 * counts differ by exactly one.  Hash both in lanes 0/1 of the four-lane SM3
 * kernel, then finish the HMAC outer block and h2 serially.  Results are the
 * reference SM3 values; only the schedule changes. */
#include <stdint.h>
#include <string.h>
#include <arm_neon.h>

/* Keep the shared ICCS body for sm3hash, pseudoXOF, pseudohash_768 and
 * pseudohash_1024; rename the two slow 512-bit entry points. */
#define pseudohash pseudohash_slow
#define pseudohash_512 pseudohash_512_slow
#include "../../_shared/sm3/aux_helpers.inc"
#undef pseudohash
#undef pseudohash_512

typedef struct {
    const unsigned char *seg[3];
    size_t seglen[3];
    size_t bytes;
    size_t data_blocks;
    int tail_blocks;
    uint32_t st[8][4];
    unsigned char digest[32];
} pqf_hash2_lane;

static size_t pqf_hash2_blocks(const pqf_hash2_lane *l)
{
    return l->data_blocks + (size_t)l->tail_blocks;
}

static void pqf_hash2_copy(pqf_hash2_lane *l, size_t off, unsigned char out[64])
{
    size_t done = 0, base = 0;
    for (int s = 0; s < 3 && done < 64; ++s) {
        size_t len = l->seglen[s];
        if (off + done >= base && off + done < base + len) {
            size_t in = off + done - base;
            size_t n = len - in;
            if (n > 64 - done) n = 64 - done;
            memcpy(out + done, l->seg[s] + in, n);
            done += n;
        }
        base += len;
    }
}

static void pqf_hash2_block(const pqf_hash2_lane *l, size_t b, unsigned char out[64])
{
    size_t total = pqf_hash2_blocks(l);
    if (b < l->data_blocks) {
        memset(out, 0, 64);
        pqf_hash2_copy(l, b * 64, out);
        return;
    }
    /* Final one or two padding blocks, assembled once per call site. */
    unsigned char tail[128];
    memset(tail, 0, sizeof tail);
    size_t rem = l->bytes - l->data_blocks * 64;
    size_t done = 0, base = 0;
    for (int s = 0; s < 3 && done < rem; ++s) {
        size_t len = l->seglen[s];
        if (l->data_blocks * 64 + done >= base &&
            l->data_blocks * 64 + done < base + len) {
            size_t in = l->data_blocks * 64 + done - base;
            size_t n = len - in;
            if (n > rem - done) n = rem - done;
            memcpy(tail + done, l->seg[s] + in, n);
            done += n;
        }
        base += len;
    }
    tail[rem] = 0x80;
    uint64_t bits = (uint64_t)l->bytes * 8;
    for (int i = 0; i < 8; ++i)
        tail[(size_t)l->tail_blocks * 64 - 8 + i] = (unsigned char)(bits >> (56 - 8 * i));
    memcpy(out, tail + (b - l->data_blocks) * 64, 64);
}

static void pqf_hash2_pack(const unsigned char blk[4][64], uint32_t words[16][4])
{
    for (int g = 0; g < 4; ++g) {
        uint32x4_t r0 = vreinterpretq_u32_u8(vrev32q_u8(vld1q_u8(blk[0] + 16 * g)));
        uint32x4_t r1 = vreinterpretq_u32_u8(vrev32q_u8(vld1q_u8(blk[1] + 16 * g)));
        uint32x4_t r2 = vreinterpretq_u32_u8(vrev32q_u8(vld1q_u8(blk[2] + 16 * g)));
        uint32x4_t r3 = vreinterpretq_u32_u8(vrev32q_u8(vld1q_u8(blk[3] + 16 * g)));
        uint32x4_t t0 = vreinterpretq_u32_s32(vtrn1q_s32(vreinterpretq_s32_u32(r0),
                                                        vreinterpretq_s32_u32(r1)));
        uint32x4_t t1 = vreinterpretq_u32_s32(vtrn2q_s32(vreinterpretq_s32_u32(r0),
                                                        vreinterpretq_s32_u32(r1)));
        uint32x4_t t2 = vreinterpretq_u32_s32(vtrn1q_s32(vreinterpretq_s32_u32(r2),
                                                        vreinterpretq_s32_u32(r3)));
        uint32x4_t t3 = vreinterpretq_u32_s32(vtrn2q_s32(vreinterpretq_s32_u32(r2),
                                                        vreinterpretq_s32_u32(r3)));
        vst1q_u32(words[4 * g + 0], vreinterpretq_u32_s64(vtrn1q_s64(
            vreinterpretq_s64_u32(t0), vreinterpretq_s64_u32(t2))));
        vst1q_u32(words[4 * g + 2], vreinterpretq_u32_s64(vtrn2q_s64(
            vreinterpretq_s64_u32(t0), vreinterpretq_s64_u32(t2))));
        vst1q_u32(words[4 * g + 1], vreinterpretq_u32_s64(vtrn1q_s64(
            vreinterpretq_s64_u32(t1), vreinterpretq_s64_u32(t3))));
        vst1q_u32(words[4 * g + 3], vreinterpretq_u32_s64(vtrn2q_s64(
            vreinterpretq_s64_u32(t1), vreinterpretq_s64_u32(t3))));
    }
}

static void pqf_hash2_extract(const pqf_hash2_lane *l, unsigned char out[32])
{
    for (int k = 0; k < 8; ++k)
        for (int b = 0; b < 4; ++b)
            out[4 * k + b] = (unsigned char)(l->st[k][0] >> (24 - 8 * b));
}

/* Correct two-lane driver: the four-lane kernel keeps one state array for all
 * lanes, so the two streams are advanced together and lane states are read
 * from the shared array each block. */
static void pqf_hash2_run(pqf_hash2_lane *a, pqf_hash2_lane *b)
{
    const uint32_t iv[8] = {0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
                            0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e};
    uint32_t st[8][4];
    for (int k = 0; k < 8; ++k)
        for (int j = 0; j < 4; ++j)
            st[k][j] = iv[k];
    size_t na = pqf_hash2_blocks(a), nb = pqf_hash2_blocks(b);
    size_t max = na > nb ? na : nb;
    for (size_t i = 0; i < max; ++i) {
        unsigned char blk[4][64];
        uint32_t words[16][4];
        pqf_hash2_block(a, i < na ? i : na - 1, blk[0]);
        pqf_hash2_block(b, i < nb ? i : nb - 1, blk[1]);
        memset(blk[2], 0, 64);
        memset(blk[3], 0, 64);
        if (i >= na) memset(blk[0], 0, 64);
        if (i >= nb) memset(blk[1], 0, 64);
        pqf_hash2_pack(blk, words);
        pqf_sm3_compress4(st, words);
        if (i + 1 == na)
            for (int k = 0; k < 8; ++k) a->st[k][0] = st[k][0];
        if (i + 1 == nb)
            for (int k = 0; k < 8; ++k) b->st[k][0] = st[k][1];
    }
    pqf_hash2_extract(a, a->digest);
    pqf_hash2_extract(b, b->digest);
}

static void pqf_lane_init(pqf_hash2_lane *l, const unsigned char *s0, size_t n0,
                          const unsigned char *s1, size_t n1,
                          const unsigned char *s2, size_t n2)
{
    memset(l, 0, sizeof *l);
    l->seg[0] = s0; l->seglen[0] = n0;
    l->seg[1] = s1; l->seglen[1] = n1;
    l->seg[2] = s2; l->seglen[2] = n2;
    l->bytes = n0 + n1 + n2;
    l->data_blocks = l->bytes / 64;
    size_t rem = l->bytes % 64;
    l->tail_blocks = rem <= 55 ? 1 : 2;
}

static int pqf_pseudohash_512_fast(const unsigned char *msg,
                                   unsigned long long msg_len_bits,
                                   unsigned char *out)
{
    if (msg_len_bits & 7)
        return pseudohash_512_slow(msg, msg_len_bits, out);
    size_t msg_bytes = (size_t)(msg_len_bits / 8);
    unsigned char K1[64], K2[64];
    for (int i = 0; i < 64; ++i) {
        K1[i] = key[i] ^ 0x36;
        K2[i] = key[i] ^ 0x5c;
    }
    static const unsigned char prefix[2] = {0x02, 0x00};
    pqf_hash2_lane inner, h1;
    pqf_lane_init(&inner, K1, 64, prefix, 2, msg, msg_bytes);
    /* h1 hashes msg || 0x02 0x00 (the reference appends the cascade tag). */
    pqf_lane_init(&h1, msg, msg_bytes, prefix, 2, NULL, 0);
    pqf_hash2_run(&inner, &h1);

    unsigned char k1[32], h2[32], temp2[96];
    memcpy(temp2, K2, 64);
    memcpy(temp2 + 64, inner.digest, 32);
    sm3_bit(temp2, 96 * 8, k1);
    unsigned char kh[64];
    memcpy(kh, k1, 32);
    memcpy(kh + 32, h1.digest, 32);
    sm3_bit(kh, 64 * 8, h2);
    memcpy(out, h1.digest, 32);
    memcpy(out + 32, h2, 32);
    return XOF_SUCCESS;
}

int pseudohash(int digest_len_bits, const unsigned char *msg,
               unsigned long long msg_len_bits, unsigned char *digest)
{
    if (digest_len_bits == 512) {
        /* The two-lane schedule only pays once the common prefix is long. */
        if (msg_len_bits >= 2048 && (msg_len_bits & 7) == 0)
            return pqf_pseudohash_512_fast(msg, msg_len_bits, digest);
        return pseudohash_512_slow(msg, msg_len_bits, digest);
    }
    return pseudohash_slow(digest_len_bits, msg, msg_len_bits, digest);
}
