#include <stdint.h>
#include <string.h>

#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "cedrusc_batch.h"

_Static_assert(SPX_N == 20 && SPX_ADDR_BYTES == 32, "CEDRUSC-160f shape");
_Static_assert(SPX_WOTS_LEN == 40 && SPX_MAX_WOTS_W == 16, "WOTS shape");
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

/* Fixed N=20 input: pub_seed (20) || raw address (32) || value (20).
 * Two ordinary-SM3 blocks, no XOF counter. Stage all input before output;
 * the truncated 20-byte digest matches thash/prf exactly. */
static void hash72x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx)
{
    unsigned char blocks[4][128] = {{0}}, result[4][SPX_N];
    uint32_t state[8][4], words[16][4];
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(blocks[lane], ctx->pub_seed, 20);
        memcpy(blocks[lane]+20, addr[lane], 32);
        memcpy(blocks[lane]+52, value[lane], 20);
        blocks[lane][72] = 0x80;
        store_be32(blocks[lane]+124, 576);
        for (unsigned w = 0; w < 8; ++w)
            state[w][lane] = sm3_iv[w];
    }
    for (unsigned offset = 0; offset < 128; offset += 64) {
        for (unsigned w = 0; w < 16; ++w)
            for (unsigned lane = 0; lane < 4; ++lane)
                words[w][lane] = load_be32(blocks[lane]+offset+4*w);
        pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned w = 0; w < 5; ++w)
            store_be32(result[lane]+4*w, state[w][lane]);
    memcpy(out, result, sizeof(result));
}


_Static_assert(SPX_OFFSET_HASH_ADDR == 31, "Cached hash byte position");
static void leaf_words(uint32_t words[16][4], const spx_ctx *ctx,
                        const uint32_t addr[4][8])
{
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<5;++w)
            words[w][lane]=load_be32(ctx->pub_seed+4*w);
        for (unsigned w=0;w<8;++w)
            words[5+w][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
    }
}

/* The persistent first block retains seed/address words across chain steps.
 * Stage all value words and output; the compressor leaves input words intact. */
static void hash72_cachedx4(unsigned char out[4][SPX_N],
                            const unsigned char value[4][SPX_N],
                            uint32_t words[16][4])
{
    uint32_t state[8][4],tail[16][4]={{0}};
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<8;++w)
            state[w][lane]=sm3_iv[w];
        for (unsigned w=0;w<3;++w)
            words[13+w][lane]=load_be32(value[lane]+4*w);
        for (unsigned w=0;w<2;++w)
            tail[w][lane]=load_be32(value[lane]+12+4*w);
        tail[2][lane]=0x80000000;
        tail[15][lane]=576;
    }
    pqf_sm3_compress4(state,words);
    pqf_sm3_compress4(state,tail);
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<5;++w)
            store_be32(result[lane]+4*w,state[w][lane]);
    memcpy(out,result,sizeof(result));
}

#ifdef CEDRUSC_TEST_HOOKS
void cedrusc_cached_thash_hook(unsigned char out[4][SPX_N],
                               const unsigned char in[4][SPX_N],
                               const spx_ctx *ctx, const uint32_t addr[4][8])
{
    uint32_t words[16][4];
    leaf_words(words,ctx,addr);
    hash72_cachedx4(out,in,words);
}
#endif

static void prf_prepared(unsigned char out[4][SPX_N], const spx_ctx *ctx,
                         const uint32_t addr[4][8], unsigned count,
                         const uint32_t unused_prefix[8])
{
    (void)unused_prefix;
    unsigned char result[4][SPX_N];
    if (count == 4) {
        unsigned char value[4][SPX_N];
        for (unsigned lane = 0; lane < 4; ++lane)
            memcpy(value[lane], ctx->sk_seed, SPX_N);
        hash72x4(result, addr, value, ctx);
    } else {
        for (unsigned lane = 0; lane < count; ++lane)
            prf_addr(result[lane], ctx, addr[lane]);
    }
    memcpy(out, result, count*SPX_N);
}

static void thash_prepared(unsigned char out[4][SPX_N],
                           const unsigned char in[4][SPX_N], const spx_ctx *ctx,
                           const uint32_t addr[4][8], unsigned count,
                           const uint32_t unused_prefix[8])
{
    (void)unused_prefix;
    unsigned char result[4][SPX_N];
    if (count == 4) {
        hash72x4(result, addr, in, ctx);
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
    uint32_t prefix[8] = {0};
    if (count == 0) return;
    prf_prepared(out, ctx, addr, count, prefix);
}

void cedrusc_thash_batch(unsigned char out[4][SPX_N],
                         const unsigned char in[4][SPX_N], const spx_ctx *ctx,
                         const uint32_t addr[4][8], unsigned count)
{
    uint32_t prefix[8] = {0};
    if (count == 0) return;
    thash_prepared(out, in, ctx, addr, count, prefix);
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
        uint32_t cached_words[16][4];
        if (count==4) leaf_words(cached_words,ctx,addr);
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
                if (count==4) {
                    for (unsigned lane=0;lane<4;++lane)
                        cached_words[12][lane]=(cached_words[12][lane]&0xffffff00U)|k;
                    hash72_cachedx4(value,value,cached_words);
                } else {
                    thash_prepared(value, value, ctx, addr, count, prefix);
                }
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
