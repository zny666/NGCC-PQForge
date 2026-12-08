/*
The software is provided by the Institute of Commercial Cryptography Standards
(ICCS), and is used for algorithm submissions in the Next-generation Commercial
Cryptographic Algorithms Program (NGCC).

ICCS doesn't represent or warrant that the operation of the software will be
uninterrupted or error-free in all cases. ICCS will take no responsibility for
the use of the software or the results thereof, if the software is used for any
other purposes.
*/

#include <string.h>
#include "CryptHash_AlgorithmInstance.h"

int CryptHash(int digest_len_bits, const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *digest)
{
#if DIGEST_BIT_LENGTH == 512
    return CryptHash512(msg, msg_len_bits, digest);
#elif DIGEST_BIT_LENGTH == 1024
    return CryptHash1024(msg, msg_len_bits, digest);
#endif
}

/*
 * Computes a 1024-bit CHIME digest for a bit-length message.
 * Inputs:
 *     msg: message bytes
 *     msg_len_bits: message length in bit
 * Outputs:
 *     digest: 1024-bit digest buffer
 *     return value: 0 on success, -1 on failure
 *
 * 计算按位长度消息的 1024 位 CHIME 摘要。
 * 输入：
 *     msg：消息字节流
 *     msg_len_bits：消息位长度
 * 输出：
 *     digest：1024 位摘要缓冲区
 *     返回值：成功返回 0，失败返回 -1
 */
int CryptHash1024(const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *digest)
{
    return chime_1024_hash_bits((const uint8_t*)msg, msg_len_bits, (uint8_t*)digest);
}

// ==================== Permutation (RVV, SpacemiT K3 VLEN=256) ====================

/* Round constants (unchanged from reference). */
static const uint64_t ARC[20] = {
    0x409AC7567F4A7C15ULL,
    0xE2C34D9DFE94F82BULL,
    0x040BD3C37DDF743DULL,
    0xA670580AFD29F057ULL,
    0xC9B8DE707C746C6DULL,
    0x6BE164B7FBBEE87BULL,
    0x8D29EAFD7B096495ULL,
    0x2F167324FA53E0AFULL,
    0x515EF96A799E5CB5ULL,
    0xF0877FD1F8E8D8DBULL,
    0x12CF8417783354EDULL,
    0xB4340A5EF77DD0F7ULL,
    0xD67C908476C84D1DULL,
    0x79A516CBF612C92BULL,
    0x9BED9F31755D4535ULL,
    0x3DDA2578F4A7C15FULL,
    0x5F02ABBE73F23D75ULL,
    0xC14B31E5F33CB96BULL,
    0x60B3B62B7287359DULL,
    0x82F83C92F1D1B1B7ULL
};

void p_state_zero(p_state_t* s) {
    memset(s, 0, sizeof(*s));
}

/* Hand-written RVV kernel: 6 x 4-lane e64m1 groups kept in vector registers
 * across all rounds; constant-index vrgather shuffles, no vtype toggling. */
extern void pqf_chime_permute(p_state_t* s, int n, const uint64_t* arc);

void p_pn(p_state_t* s, int n) {
    pqf_chime_permute(s, n, ARC);
}

// ==================== END: Permutation ====================


// =========================== CHIME-1024 implementation ===========================

/*
 * Loads 8 little-endian bytes into one 64-bit word.
 * Inputs:
 *     src: 8-byte little-endian array
 * Outputs:
 *     return value: decoded 64-bit word
 *
 * 将 8 字节小端数据加载为一个 64 位字。
 * 输入：
 *     src：8 字节小端数组
 * 输出：
 *     返回值：解码后的 64 位字
 */
static uint64_t load64_le(const uint8_t src[8]) {
    return ((uint64_t)src[0]      ) |
           ((uint64_t)src[1] <<  8) |
           ((uint64_t)src[2] << 16) |
           ((uint64_t)src[3] << 24) |
           ((uint64_t)src[4] << 32) |
           ((uint64_t)src[5] << 40) |
           ((uint64_t)src[6] << 48) |
           ((uint64_t)src[7] << 56);
}

/*
 * Stores one 64-bit word into 8 bytes in little-endian format.
 * Inputs:
 *     x: source 64-bit word
 * Outputs:
 *     dst: 8-byte little-endian array
 *
 * 将一个 64 位字按小端格式写入 8 字节数组。
 * 输入：
 *     x：源 64 位字
 * 输出：
 *     dst：写入后的 8 字节小端数组
 */
static void store64_le(uint8_t dst[8], uint64_t x) {
    dst[0] = (uint8_t)(x      );
    dst[1] = (uint8_t)(x >>  8);
    dst[2] = (uint8_t)(x >> 16);
    dst[3] = (uint8_t)(x >> 24);
    dst[4] = (uint8_t)(x >> 32);
    dst[5] = (uint8_t)(x >> 40);
    dst[6] = (uint8_t)(x >> 48);
    dst[7] = (uint8_t)(x >> 56);
}

/*
 * XORs four 64-bit source lanes into destination lanes.
 * Inputs:
 *     src: source lane array
 * Outputs:
 *     dst: updated in place with dst[i] ^= src[i]
 *
 * 将 4 个 64 位源 lane 异或到目标 lane。
 * 输入：
 *     src：源 lane 数组
 * 输出：
 *     dst：按 dst[i] ^= src[i] 原地更新
 */
static void xor64x4(uint64_t dst[4], const uint64_t src[4]) {
    int i;
    for (i = 0; i < 4; i++) dst[i] ^= src[i];
}

/* ============================================================
 * Padded block builder
 * Each block occupies 64 bytes, but only low 56 bytes are used.
 * ============================================================ */

/*
 * Copies the first n bits from source to destination using MSB-first semantics in the tail byte.
 * Inputs:
 *     src: source byte buffer
 *     nbits: number of bits to copy
 * Outputs:
 *     dst: destination buffer containing copied prefix bits
 *
 * 按尾字节高位优先语义将源数据前 n 位复制到目标。
 * 输入：
 *     src：源字节缓冲区
 *     nbits：要复制的位数
 * 输出：
 *     dst：写入前缀比特后的目标缓冲区
 */
static void copy_bits_msb_prefix(
    uint8_t* dst,
    const uint8_t* src,
    unsigned long long nbits
) {
    unsigned long long full_bytes = nbits >> 3;
    unsigned rem_bits = (unsigned)(nbits & 7u);

    if (full_bytes > 0) {
        memcpy(dst, src, (size_t)full_bytes);
    }

    if (rem_bits != 0u) {
        uint8_t mask = (uint8_t)(0xFFu << (8u - rem_bits));
        dst[full_bytes] = (uint8_t)(src[full_bytes] & mask);
    }
}

/*
 * Builds padded CHIME-1024 blocks with bit-level pad10*1 rule.
 * Inputs:
 *     msg: message bitstream
 *     len_bits: message bit length
 * Outputs:
 *     blocks_out: allocated block buffer
 *     num_blocks_out: block count
 *     return value: status code, 0 on success, -1 on failure
 *
 * 按位级 pad10*1 规则构建 CHIME-1024 填充块。
 * 输入：
 *     msg：消息比特流
 *     len_bits：消息位长度
 * 输出：
 *     blocks_out：分配得到的块缓冲区
 *     num_blocks_out：块数量
 *     返回值：状态码，成功返回 0，失败返回 -1
 */
int chime_1024_build_padded_blocks_bit_level(
    const uint8_t* msg,
    unsigned long long len_bits,
    uint8_t** blocks_out,
    size_t* num_blocks_out
) {
    unsigned long long full_blocks_ull, rem_bits_ull, num_blocks_ull;
    size_t num_blocks_sz;
    uint8_t* blocks;

    if (blocks_out == NULL || num_blocks_out == NULL) return -1;
    if (msg == NULL && len_bits != 0ULL) return -1;

    *blocks_out = NULL;
    *num_blocks_out = 0;

    full_blocks_ull = len_bits / CHIME_1024_RATE_BITS;
    rem_bits_ull    = len_bits % CHIME_1024_RATE_BITS;

    if (rem_bits_ull <= CHIME_1024_RATE_BITS - 2u) {
        num_blocks_ull = full_blocks_ull + 1u;
    } else if (rem_bits_ull == CHIME_1024_RATE_BITS - 1u) {
        num_blocks_ull = full_blocks_ull + 2u;
    } else {
        /* rem_bits == 0 */
        num_blocks_ull = full_blocks_ull + 1u;
    }

    if (num_blocks_ull > (unsigned long long)SIZE_MAX) return -1;
    num_blocks_sz = (size_t)num_blocks_ull;

    if (num_blocks_sz > SIZE_MAX / CHIME_1024_BLOCK_BYTES) return -1;

    blocks = (uint8_t*)calloc(num_blocks_sz, CHIME_1024_BLOCK_BYTES);
    if (blocks == NULL) return -1;

    /* Copy all full 56-byte blocks directly */
    for (size_t i = 0; i < (size_t)full_blocks_ull; i++) {
        memcpy(blocks + i * CHIME_1024_BLOCK_BYTES,
               msg + i * CHIME_1024_RATE_BYTES,
               CHIME_1024_RATE_BYTES);
    }

    if (rem_bits_ull <= CHIME_1024_RATE_BITS - 2u) {
        uint8_t* blk = blocks + (size_t)full_blocks_ull * CHIME_1024_BLOCK_BYTES;
        unsigned long long full_bytes = rem_bits_ull >> 3;
        unsigned rem_bits = (unsigned)(rem_bits_ull & 7u);

        copy_bits_msb_prefix(blk, msg + (size_t)full_blocks_ull * CHIME_1024_RATE_BYTES, rem_bits_ull);

        /* first '1' */
        if (rem_bits == 0u) {
            blk[full_bytes] |= 0x80u;
        } else {
            blk[full_bytes] |= (uint8_t)(1u << (7u - rem_bits));
        }

        /* final '1' = bit 447 = byte 55 bit 0 */
        blk[CHIME_1024_RATE_BYTES - 1] |= 0x01u;
    }
    else if (rem_bits_ull == CHIME_1024_RATE_BITS - 1u) {
        uint8_t* blk0 = blocks + (size_t)full_blocks_ull * CHIME_1024_BLOCK_BYTES;
        uint8_t* blk1 = blocks + ((size_t)full_blocks_ull + 1u) * CHIME_1024_BLOCK_BYTES;

        copy_bits_msb_prefix(blk0, msg + (size_t)full_blocks_ull * CHIME_1024_RATE_BYTES, rem_bits_ull);

        blk0[CHIME_1024_RATE_BYTES - 1] |= 0x01u;
        blk1[CHIME_1024_RATE_BYTES - 1] |= 0x01u;
    }
    else {
        uint8_t* blk = blocks + (size_t)full_blocks_ull * CHIME_1024_BLOCK_BYTES;
        blk[0] |= 0x80u;
        blk[CHIME_1024_RATE_BYTES - 1] |= 0x01u;
    }

    *blocks_out = blocks;
    *num_blocks_out = num_blocks_sz;
    return 0;
}

/*
 * Frees the padded block buffer allocated during block building.
 * Inputs:
 *     blocks: heap buffer to release
 *
 * 释放构建填充块时分配的块缓冲区。
 * 输入：
 *     blocks：待释放的堆缓冲区
 */
void chime_1024_free_blocks(uint8_t* blocks) {
    free(blocks);
}

/*
 * Loads one 448-bit rate block into A0 and A1 lanes under the CHIME-1024 mapping.
 * Inputs:
 *     block64: 64-byte block buffer (low 56 bytes meaningful)
 * Outputs:
 *     A0: first 256-bit lane group from block[0..31]
 *     A1: lane group where A1[0] is zero and A1[1..3] come from block[32..55]
 *
 * 按 CHIME-1024 映射将一个 448 位速率块装载到 A0 和 A1 lane。
 * 输入：
 *     block64：64 字节块缓冲区（低 56 字节有效）
 * 输出：
 *     A0：来自 block[0..31] 的首个 256 位 lane 组
 *     A1：A1[0] 置零，A1[1..3] 来自 block[32..55] 的 lane 组
 */
static void load_rate448_to_A0_A1(
    const uint8_t block64[64],
    uint64_t A0[4],
    uint64_t A1[4]
) {
    /* A0 = first 32 bytes */
    A0[0] = load64_le(block64 +  0);
    A0[1] = load64_le(block64 +  8);
    A0[2] = load64_le(block64 + 16);
    A0[3] = load64_le(block64 + 24);

    /* A1[63:0] = 0, A1[255:64] = next 24 bytes */
    A1[0] = 0u;
    A1[1] = load64_le(block64 + 32);
    A1[2] = load64_le(block64 + 40);
    A1[3] = load64_le(block64 + 48);
}

/*
 * Applies feed-forward on the 1088-bit capacity portion only.
 * Inputs:
 *     old_s: state snapshot before permutation
 *     new_s: state after permutation before feed-forward
 * Outputs:
 *     new_s: updated in place with capacity-only feed-forward
 *
 * 仅对 1088 位容量部分执行前馈。
 * 输入：
 *     old_s：置换前的状态快照
 *     new_s：置换后且前馈前的状态
 * 输出：
 *     new_s：容量部分前馈后原地更新
 */
static void feedforward_inner_1088(const p_state_t* old_s, p_state_t* new_s) {
    new_s->A1[0] ^= old_s->A1[0];
    xor64x4(new_s->B0, old_s->B0);
    xor64x4(new_s->B1, old_s->B1);
    xor64x4(new_s->C0, old_s->C0);
    xor64x4(new_s->C1, old_s->C1);
}

/*
 * Absorbs all input blocks into the state and applies 20 rounds per block.
 * Inputs:
 *     blocks: contiguous block buffer
 *     num_blocks: number of blocks
 * Outputs:
 *     out_state: final state after absorption
 *
 * 将所有输入块吸收到状态中，并对每个块执行 20 轮置换。
 * 输入：
 *     blocks：连续块缓冲区
 *     num_blocks：块数量
 * 输出：
 *     out_state：吸收完成后的最终状态
 */
void chime_1024_p_448_1088_blocks_ref(
    const uint8_t* blocks,
    unsigned long long num_blocks,
    p_state_t* out_state
) {
    unsigned long long i;
    p_state_t s;

    p_state_zero(&s);

    for (i = 0; i < num_blocks; i++) {
        const uint8_t* blk = blocks + i * CHIME_1024_BLOCK_BYTES;

        if (i == num_blocks - 1) {
            // xor 0^{c-1}||1 to the capacity part to prevent length extension attacks
            s.C1[0] ^= 1ull;
        }
        p_state_t old_s = s;
        uint64_t mA0[4], mA1[4];

        load_rate448_to_A0_A1(blk, mA0, mA1);

        xor64x4(s.A0, mA0);
        xor64x4(s.A1, mA1);

        p_pn(&s, 20);
        
        feedforward_inner_1088(&old_s, &s);

    }

    *out_state = s;
}

/*
 * Extracts a 1024-bit digest from state lanes B0, B1, C0 and C1.
 * Inputs:
 *     s: state to read digest from
 * Outputs:
 *     digest: 128-byte output digest
 *
 * 从状态的 B0、B1、C0 和 C1 lane 中提取 1024 位摘要。
 * 输入：
 *     s：用于读取摘要的状态
 * 输出：
 *     digest：128 字节输出摘要
 */
void chime_1024_extract_digest1024(
    const p_state_t* s,
    uint8_t digest[CHIME_1024_DIGEST_BYTES]
) {
    /* low 256 bits = B0 */
    store64_le(digest +   0, s->B0[0]);
    store64_le(digest +   8, s->B0[1]);
    store64_le(digest +  16, s->B0[2]);
    store64_le(digest +  24, s->B0[3]);

    /* next 256 bits = B1 */
    store64_le(digest +  32, s->B1[0]);
    store64_le(digest +  40, s->B1[1]);
    store64_le(digest +  48, s->B1[2]);
    store64_le(digest +  56, s->B1[3]);

    /* next 256 bits = C0 */
    store64_le(digest +  64, s->C0[0]);
    store64_le(digest +  72, s->C0[1]);
    store64_le(digest +  80, s->C0[2]);
    store64_le(digest +  88, s->C0[3]);

    /* high 256 bits = C1 */
    store64_le(digest +  96, s->C1[0]);
    store64_le(digest + 104, s->C1[1]);
    store64_le(digest + 112, s->C1[2]);
    store64_le(digest + 120, s->C1[3]);
}

/*
 * Performs complete CHIME-1024 hashing: padding, absorption, and digest extraction.
 * Inputs:
 *     msg: message bitstream
 *     len_bits: message bit length
 * Outputs:
 *     digest: final 1024-bit digest
 *     return value: 0 on success, -1 on failure
 *
 * 执行完整 CHIME-1024 哈希流程：填充、吸收、摘要提取。
 * 输入：
 *     msg：消息比特流
 *     len_bits：消息位长度
 * 输出：
 *     digest：最终 1024 位摘要
 *     返回值：成功返回 0，失败返回 -1
 */
int chime_1024_hash_bits(
    const uint8_t* msg,
    unsigned long long len_bits,
    uint8_t digest[CHIME_1024_DIGEST_BYTES]
) {
    uint8_t* blocks = NULL;
    size_t num_blocks = 0;
    p_state_t s;
    int rc;

    rc = chime_1024_build_padded_blocks_bit_level(msg, len_bits, &blocks, &num_blocks);
    if (rc != 0) return -1;

    chime_1024_p_448_1088_blocks_ref(blocks, num_blocks, &s);
    chime_1024_extract_digest1024(&s, digest);

    chime_1024_free_blocks(blocks);
    return 0;
}

// =========================== END: CHIME-1024 implementation ===========================
