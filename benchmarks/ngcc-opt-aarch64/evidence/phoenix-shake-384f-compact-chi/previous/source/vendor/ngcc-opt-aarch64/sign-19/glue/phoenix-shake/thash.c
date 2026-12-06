#include <stdint.h>
#include <string.h>
#include <arm_neon.h>
#include "thash.h"
#include "fips202.h"
#include "kernel.h"

#if !defined(__aarch64__) || !defined(__ARM_FEATURE_SHA3)
#error Phoenix fused SHAKE requires AArch64 FEAT_SHA3
#endif
#if defined(__BYTE_ORDER__) && __BYTE_ORDER__ != __ORDER_LITTLE_ENDIAN__
#error Phoenix fused SHAKE requires little endian
#endif
_Static_assert(SPX_ADDR_BYTES == 32, "Phoenix address byte contract");
_Static_assert(SPX_N % 8 == 0 && SPX_N <= 64, "Phoenix node contract");
_Static_assert(sizeof(((spx_ctx *)0)->state_seeded_shake) == 208,
               "Phoenix incremental SHAKE ABI");

static const uint64_t rc[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL,
    0x800000000000808aULL, 0x8000000080008000ULL,
    0x000000000000808bULL, 0x0000000080000001ULL,
    0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008aULL, 0x0000000000000088ULL,
    0x0000000080008009ULL, 0x000000008000000aULL,
    0x000000008000808bULL, 0x800000000000008bULL,
    0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL,
    0x000000000000800aULL, 0x800000008000000aULL,
    0x8000000080008081ULL, 0x8000000000008080ULL,
    0x0000000080000001ULL, 0x8000000080008008ULL
};

/* Exact loads: full vectors then at most one 8-byte node tail. */
static void xor_bytes(uint8_t *dst, const uint8_t *src, size_t n)
{
    while (n >= 16) {
        vst1q_u8(dst, veorq_u8(vld1q_u8(dst), vld1q_u8(src)));
        dst += 16;
        src += 16;
        n -= 16;
    }
    if (n) {
        uint64_t a, b;
        memcpy(&a, dst, 8);
        memcpy(&b, src, 8);
        a ^= b;
        memcpy(dst, &a, 8);
    }
}

/* Keep the fallback frame out of the common one/two-node entry. */
static __attribute__((noinline))
void thash_remaining(unsigned char *out, const unsigned char *in,
                     unsigned int inblocks, const spx_ctx *ctx,
                     uint32_t addr[8])
{
    uint64_t state[26];
    const size_t n = (size_t)inblocks * SPX_N;
    const size_t prefix = SPX_N + SPX_ADDR_BYTES;
    memcpy(state, ctx->state_seeded_shake, sizeof(state));
    /* Fuse only the unpermuted seeded prefix and one remaining rate block.
     * Strict < preserves the exact-rate extra padding block. */
    if (state[25] == SPX_N && n < SHAKE256_RATE - prefix) {
        uint8_t *s = (uint8_t *)state;
        xor_bytes(s + SPX_N, (const uint8_t *)addr, SPX_ADDR_BYTES);
        xor_bytes(s + prefix, in, n);
        s[prefix + n] ^= 0x1f;
        s[SHAKE256_RATE - 1] ^= 0x80;
        pqf_phoenix_keccak(state, rc);
        memcpy(out, s, SPX_N);
        return;
    }
    /* Preserve the original unsigned multiplication on the fallback path. */
    shake256_inc_absorb(state, (const unsigned char *)addr, SPX_ADDR_BYTES);
    shake256_inc_absorb(state, in, inblocks * SPX_N);
    shake256_inc_finalize(state);
    shake256_inc_squeeze(out, SPX_N, state);
}

void thash(unsigned char *out, const unsigned char *in, unsigned int inblocks,
           const spx_ctx *ctx, uint32_t addr[8])
{
    if (ctx->state_seeded_shake[25] == SPX_N) {
#if SPX_N == 16
        if (inblocks == 1) {
            pqf_phoenix_thash16_1(out, in, ctx->state_seeded_shake, addr, rc);
            return;
        }
        if (inblocks == 2) {
            pqf_phoenix_thash16_2(out, in, ctx->state_seeded_shake, addr, rc);
            return;
        }
#elif SPX_N == 24
        if (inblocks == 1) {
            pqf_phoenix_thash24_1(out, in, ctx->state_seeded_shake, addr, rc);
            return;
        }
        if (inblocks == 2) {
            pqf_phoenix_thash24_2(out, in, ctx->state_seeded_shake, addr, rc);
            return;
        }
#elif SPX_N == 32
        if (inblocks == 1) {
            pqf_phoenix_thash32_1(out, in, ctx->state_seeded_shake, addr, rc);
            return;
        }
        if (inblocks == 2) {
            pqf_phoenix_thash32_2(out, in, ctx->state_seeded_shake, addr, rc);
            return;
        }
#elif SPX_N == 48
        if (inblocks == 1) {
            pqf_phoenix_thash48_1(out, in, ctx->state_seeded_shake, addr, rc);
            return;
        }
#endif
    }
    thash_remaining(out, in, inblocks, ctx, addr);
}

void thash_init_bitmask(unsigned char *bitmask_out, unsigned int inblocks,
                       const spx_ctx *ctx, uint32_t addr[8])
{
    (void)bitmask_out; (void)inblocks; (void)ctx; (void)addr;
}

void thash_fin(unsigned char *out, const unsigned char *in,
               unsigned int inblocks, const spx_ctx *ctx, uint32_t addr[8],
               const unsigned char *bitmask)
{
    (void)bitmask;
    thash(out, in, inblocks, ctx, addr);
}
