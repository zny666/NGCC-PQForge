#include <stdint.h>
#include <string.h>

#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "cedrusc_batch.h"

_Static_assert(SPX_N == 64 && SPX_ADDR_BYTES == 32, "CEDRUSC-512 shape");
_Static_assert((SPX_WOTS_LEN == 101 || SPX_WOTS_LEN == 102) &&
               SPX_MAX_WOTS_W == 32, "WOTS shape");
_Static_assert(sizeof(unsigned int) == sizeof(uint32_t), "SM3 word ABI");

_Static_assert(SPX_BOTTOM_TREE_HEIGHT == 7, "Bottom address width");
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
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

static void seed_prefix(uint32_t prefix[8], const spx_ctx *ctx)
{
    memcpy(prefix, sm3_iv, sizeof(sm3_iv));
    pqf_sm3_compress(prefix, ctx->pub_seed, 1);
}

/* The first full block is shared pub_seed. The second differs across messages:
 * raw address (32 B) || first half of value (32 B). Counter digests then fork
 * from each distinct state. Lanes [m0/c1,m0/c2,m1/c1,m1/c2] contain useful work.
 * ICCS length encoding for this fixed shape is hi=0, lo=(160*8+32)=1312.
 * The remaining 32 B + counter + padding + length fits exactly one block. */
static void xof160x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const uint32_t prefix[8], unsigned active_count)
{
    uint32_t state[8][4], words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned w = 0; w < 8; ++w)
        for (unsigned lane = 0; lane < 4; ++lane) {
            state[w][lane] = prefix[w];
            words[w][lane] = load_be32((const unsigned char *)addr[lane] + 4*w);
            words[w+8][lane] = load_be32(value[lane] + 4*w);
        }
    pqf_sm3_compress4(state, words);
    for (unsigned pair = 0; pair < (active_count+1)/2; ++pair) {
        uint32_t tail_state[8][4], tail_words[16][4] = {{0}};
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned message = 2*pair + lane/2;
            for (unsigned w = 0; w < 8; ++w) {
                tail_state[w][lane] = state[w][message];
                tail_words[w][lane] = load_be32(value[message] + 32 + 4*w);
            }
            tail_words[8][lane] = 1 + lane%2;
            tail_words[9][lane] = 0x80000000;
            tail_words[15][lane] = 1312;
        }
        pqf_sm3_compress4(tail_state, tail_words);
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned message = 2*pair + lane/2;
            for (unsigned w = 0; w < 8; ++w)
                store_be32(result[message] + 32*(lane%2) + 4*w,
                           tail_state[w][lane]);
        }
    }
    memcpy(out,result,active_count*SPX_N);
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
        xof160x4(result, addr, value, prefix, 4);
    } else if (count > 1) {
        uint32_t addresses[4][8] = {{0}};
        unsigned char value[4][SPX_N];
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        for (unsigned lane=0;lane<4;++lane)
            memcpy(value[lane],ctx->sk_seed,SPX_N);
        xof160x4(result,addresses,value,prefix,count);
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
        xof160x4(result, addr, in, prefix, 4);
    } else if (count > 1) {
        uint32_t addresses[4][8] = {{0}};
        unsigned char value[4][SPX_N] = {{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        memcpy(value,in,count*SPX_N);
        xof160x4(result,addresses,value,prefix,count);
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
    uint32_t prefix[8];
    if (count == 0) return;
    if (count > 1) seed_prefix(prefix, ctx);
    prf_prepared(out, ctx, addr, count, prefix);
}

void cedrusc_thash_batch(unsigned char out[4][SPX_N],
                         const unsigned char in[4][SPX_N], const spx_ctx *ctx,
                         const uint32_t addr[4][8], unsigned count)
{
    uint32_t prefix[8];
    if (count == 0) return;
    if (count > 1) seed_prefix(prefix, ctx);
    thash_prepared(out, in, ctx, addr, count, prefix);
}

static void leaf_core(unsigned char *dest, const spx_ctx *ctx,
                       uint32_t leaf_idx, struct leaf_info_x1 *info,
                       unsigned char *endpoints)
{
    unsigned char pk_buffer[SPX_WOTS_BYTES];
    uint32_t prefix[8];
    const uint32_t mask = leaf_idx == info->wots_sign_leaf ? 0 : UINT32_MAX;
    set_keypair_addr(info->leaf_addr, leaf_idx);
    set_keypair_addr(info->pk_addr, leaf_idx);
    seed_prefix(prefix, ctx);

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
                 * Compact only live lanes; partial groups stage inactive lanes locally. */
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
