#include <stdint.h>
#include <string.h>

#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "cedrusc_batch.h"

_Static_assert(SPX_N == 48 && SPX_ADDR_BYTES == 32, "CEDRUSC-384f shape");
_Static_assert(SPX_WOTS_LEN == 76 && SPX_MAX_WOTS_W == 32, "WOTS shape");
_Static_assert(sizeof(unsigned int) == sizeof(uint32_t), "SM3 word ABI");

void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

static const uint32_t sm3_iv[8] = {
    0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
    0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
};

static uint32_t load_be32(const unsigned char *p)
{
    return (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 |
           (uint32_t)p[2] << 8 | p[3];
}

static void store_be32(unsigned char *p, uint32_t x)
{
    for (unsigned b = 0; b < 4; ++b)
        p[b] = (unsigned char)(x >> (24 - 8 * b));
}

/* pub_seed (48) || address (32) || value (48) spans exactly two blocks.
 * Compute distinct message states once, then fork counter 1 and 2. Their
 * final block holds counter || padding || length=1056. Keep 32+16 bytes.
 * All inputs are staged before output, including cross-lane aliases. */
static void xof128x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx, const uint32_t prefix[8])
{
    uint32_t state[8][4], words[16][4];
    unsigned char result[4][SPX_N];
    if (prefix) {
        for (unsigned w = 0; w < 8; ++w)
            for (unsigned lane = 0; lane < 4; ++lane)
                state[w][lane] = prefix[w];
    } else {
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 8; ++w)
            state[w][lane] = sm3_iv[w];
        for (unsigned w = 0; w < 12; ++w)
            words[w][lane] = load_be32(ctx->pub_seed + 4*w);
        for (unsigned w = 0; w < 4; ++w)
            words[12+w][lane] = load_be32((const unsigned char *)addr[lane] + 4*w);
    }
    pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 4; ++w)
            words[w][lane] = load_be32((const unsigned char *)addr[lane] + 16 + 4*w);
        for (unsigned w = 0; w < 12; ++w)
            words[4+w][lane] = load_be32(value[lane] + 4*w);
    }
    pqf_sm3_compress4(state, words);
    for (unsigned pair = 0; pair < 2; ++pair) {
        uint32_t tails[8][4], padding[16][4] = {{0}};
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned message = 2*pair + lane/2;
            for (unsigned w = 0; w < 8; ++w)
                tails[w][lane] = state[w][message];
            padding[0][lane] = 1 + lane%2;
            padding[1][lane] = 0x80000000;
            padding[15][lane] = 1056;
        }
        pqf_sm3_compress4(tails, padding);
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned message = 2*pair + lane/2;
            unsigned count = lane%2 ? 4 : 8;
            for (unsigned w = 0; w < count; ++w)
                store_be32(result[message] + 32*(lane%2) + 4*w, tails[w][lane]);
        }
    }
    memcpy(out, result, sizeof(result));
}

static void prf_prepared(unsigned char out[4][SPX_N], const spx_ctx *ctx,
                         const uint32_t addr[4][8], unsigned count,
                         const uint32_t prefix[8])
{
    unsigned char result[4][SPX_N];
    if (count == 4) {
        unsigned char value[4][SPX_N];
        for (unsigned lane = 0; lane < 4; ++lane)
            memcpy(value[lane], ctx->sk_seed, SPX_N);
        xof128x4(result, addr, value, ctx, prefix);
    } else {
        for (unsigned lane = 0; lane < count; ++lane)
            prf_addr(result[lane], ctx, addr[lane]);
    }
    memcpy(out, result, count*SPX_N);
}

static void thash_prepared(unsigned char out[4][SPX_N],
                           const unsigned char in[4][SPX_N], const spx_ctx *ctx,
                           const uint32_t addr[4][8], unsigned count,
                           const uint32_t prefix[8])
{
    unsigned char result[4][SPX_N];
    if (count == 4) {
        xof128x4(result, addr, in, ctx, prefix);
    } else {
        for (unsigned lane = 0; lane < count; ++lane) {
            uint32_t local_addr[8];
            memcpy(local_addr, addr[lane], sizeof(local_addr));
            thash(result[lane], in[lane], 1, ctx, local_addr);
        }
    }
    memcpy(out, result, count*SPX_N);
}

void cedrusc_prf_batch(unsigned char out[4][SPX_N], const spx_ctx *ctx,
                       const uint32_t addr[4][8], unsigned count)
{
    if (count == 0) return;
    prf_prepared(out, ctx, addr, count, NULL);
}

void cedrusc_thash_batch(unsigned char out[4][SPX_N],
                         const unsigned char in[4][SPX_N], const spx_ctx *ctx,
                         const uint32_t addr[4][8], unsigned count)
{
    if (count == 0) return;
    thash_prepared(out, in, ctx, addr, count, NULL);
}

/* Chain, hash, keypair and type changes only touch bytes >= 19.
 * Layer and tree (address bytes 0..15) remain identical within a leaf. */
_Static_assert(SPX_OFFSET_TYPE >= 16 && SPX_OFFSET_KP_ADDR1 >= 16 &&
               SPX_OFFSET_KP_ADDR2 >= 16 && SPX_OFFSET_CHAIN_ADDR >= 16 &&
               SPX_OFFSET_HASH_ADDR >= 16, "Invariant address prefix");
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
static void leaf_prefix(uint32_t prefix[8], const spx_ctx *ctx,
                         const uint32_t addr[8])
{
    unsigned char block[64];
    memcpy(block,ctx->pub_seed,48);
    memcpy(block+48,addr,16);
    memcpy(prefix,sm3_iv,sizeof(sm3_iv));
    pqf_sm3_compress(prefix,block,1);
}

static void leaf_core(unsigned char *dest, const spx_ctx *ctx,
                       uint32_t leaf_idx, struct leaf_info_x1 *info,
                       unsigned char *endpoints)
{
    unsigned char pk_buffer[SPX_WOTS_BYTES];
    uint32_t prefix[8] = {0};
    const uint32_t mask = leaf_idx == info->wots_sign_leaf ? 0 : UINT32_MAX;
    set_keypair_addr(info->leaf_addr, leaf_idx);
    set_keypair_addr(info->pk_addr, leaf_idx);
    leaf_prefix(prefix, ctx, info->leaf_addr);

    for (unsigned base = 0; base < SPX_WOTS_LEN; base += 4) {
        const unsigned count = SPX_WOTS_LEN-base < 4 ? SPX_WOTS_LEN-base : 4;
        uint32_t addr[4][8], capture[4], top[4];
        unsigned char value[4][SPX_N];
        for (unsigned lane = 0; lane < count; ++lane) {
            memcpy(addr[lane], info->leaf_addr, sizeof(addr[lane]));
            capture[lane] = info->wots_steps[base+lane] | mask;
            top[lane] = wots_w[base+lane] - 1;
            set_chain_addr(addr[lane], base+lane);
            set_hash_addr(addr[lane], 0);
            set_type(addr[lane], SPX_ADDR_TYPE_WOTSPRF);
        }
        prf_prepared(value, ctx, addr, count, prefix);
        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {
            unsigned active = 0, index[4];
            for (unsigned lane = 0; lane < count; ++lane)
                if (k <= top[lane] && k == capture[lane])
                    memcpy(info->wots_sig + (base+lane)*SPX_N, value[lane], SPX_N);
            for (unsigned lane = 0; lane < count; ++lane)
                if (k < top[lane]) {
                    set_hash_addr(addr[lane], k);
                    index[active++] = lane;
                }
            if (active == 0) break;
            if (active == count) {
                thash_prepared(value, value, ctx, addr, count, prefix);
            } else {
                /* Finished lanes keep their endpoint and last hash address.
                 * Compact only live lanes; partial batches use typed fallback. */
                uint32_t live_addr[4][8];
                unsigned char live_value[4][SPX_N];
                for (unsigned j = 0; j < active; ++j) {
                    memcpy(live_addr[j], addr[index[j]], sizeof(live_addr[j]));
                    memcpy(live_value[j], value[index[j]], SPX_N);
                }
                thash_prepared(live_value, live_value, ctx, live_addr, active, prefix);
                for (unsigned j = 0; j < active; ++j)
                    memcpy(value[index[j]], live_value[j], SPX_N);
            }
        }
        for (unsigned lane = 0; lane < count; ++lane)
            memcpy(pk_buffer + (base+lane)*SPX_N, value[lane], SPX_N);
        /* Keep the observable final leaf address, including untouched bytes. */
        memcpy(info->leaf_addr, addr[count-1], sizeof(info->leaf_addr));
    }
    if (endpoints) memcpy(endpoints, pk_buffer, sizeof(pk_buffer));
    thash(dest, pk_buffer, SPX_WOTS_LEN, ctx, info->pk_addr);
}

void wots_gen_leafx1(unsigned char *dest, const spx_ctx *ctx,
                     uint32_t leaf_idx, void *v_info)
{
    leaf_core(dest, ctx, leaf_idx, v_info, NULL);
}

#ifdef CEDRUSC_TEST_HOOKS
void cedrusc_wots_leaf_capture(unsigned char *dest, const spx_ctx *ctx,
                               uint32_t leaf_idx, struct leaf_info_x1 *info,
                               unsigned char endpoints[SPX_WOTS_BYTES])
{
    leaf_core(dest, ctx, leaf_idx, info, endpoints);
}
#endif
