#include <stdint.h>
#include <string.h>
#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "wotsx1.h"
#include "alpha256s_batch.h"

_Static_assert(SPX_N == 32 && SPX_ADDR_BYTES == 32, "Alpha256s input shape");
_Static_assert(SPX_WOTS_LEN == 48 && SPX_MAX_WOTS_W == 46, "Alpha256s reversed chains");
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);
static const uint32_t sm3_iv[8] = {
    0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
    0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e
};
static uint32_t load_be32(const unsigned char *p)
{
    return (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16 | (uint32_t)p[2]<<8 | p[3];
}
static void store_be32(unsigned char *p, uint32_t x)
{
    for (unsigned b=0;b<4;++b) p[b]=(unsigned char)(x>>(24-8*b));
}

/* Alpha256 PRF: key[32] || address[32], standard SM3, no XOF.
 * Process one full message block and one fixed padding block. */
static void hash64x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8], const unsigned char *secret)
{
    uint32_t state[8][4],words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<8;++w) {
            state[w][lane]=sm3_iv[w];
            words[w][lane]=load_be32(secret+4*w);
            words[w+8][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
        }
    pqf_sm3_compress4(state,words);
    memset(words,0,sizeof(words));
    for (unsigned lane=0;lane<4;++lane) {
        words[0][lane]=0x80000000;
        words[15][lane]=512;
    }
    pqf_sm3_compress4(state,words);
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<8;++w) store_be32(result[lane]+4*w,state[w][lane]);
    memcpy(out,result,sizeof(result));
}

/* N=32 uses ordinary SM3 rather than counter-mode XOF. The complete
 * 96-byte input is pub_seed || raw_address || chain_value. Its two
 * blocks have fixed padding, hi=0 and lo=768, exactly as sm3hash. */
static void hash96x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const unsigned char *pub_seed)
{
    uint32_t state[8][4], words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned w = 0; w < 8; ++w)
        for (unsigned lane = 0; lane < 4; ++lane) {
            state[w][lane] = sm3_iv[w];
            words[w][lane] = load_be32(pub_seed + 4*w);
            words[w+8][lane] = load_be32((const unsigned char *)addr[lane] + 4*w);
        }
    pqf_sm3_compress4(state, words);
    memset(words, 0, sizeof(words));
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 8; ++w)
            words[w][lane] = load_be32(value[lane] + 4*w);
        words[8][lane] = 0x80000000;
        words[15][lane] = 768;
    }
    pqf_sm3_compress4(state, words);
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned w = 0; w < 8; ++w)
            store_be32(result[lane] + 4*w, state[w][lane]);
    memcpy(out, result, sizeof(result));
}

void alpha256s_prf_batch(unsigned char out[4][SPX_N],
                        const unsigned char *secret, const uint32_t addr[4][8],
                        unsigned count)
{
    unsigned char result[4][SPX_N];
    if (!count) return;
    if (count==4) hash64x4(result,addr,secret);
    else for (unsigned lane=0;lane<count;++lane) prf_addr(result[lane],secret,addr[lane]);
    memcpy(out,result,count*SPX_N);
}

void alpha256s_thash_batch(unsigned char out[4][SPX_N],
                          const unsigned char in[4][SPX_N],
                          const unsigned char *pub_seed, const uint32_t addr[4][8],
                          unsigned count)
{
    unsigned char result[4][SPX_N];
    if (!count) return;
    if (count==4) hash96x4(result,addr,in,pub_seed);
    else for (unsigned lane=0;lane<count;++lane) {
        uint32_t local_addr[8];
        memcpy(local_addr,addr[lane],sizeof(local_addr));
        thash(result[lane],in[lane],1,pub_seed,local_addr);
    }
    memcpy(out,result,count*SPX_N);
}

static void leaf_core(unsigned char *dest, const unsigned char *sk_seed,
                       const unsigned char *pub_seed,
                       uint32_t leaf_idx, struct leaf_info_x1 *info,
                       unsigned char *endpoints)
{
    unsigned char pk_buffer[SPX_WOTS_BYTES];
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
            top[lane] = wots_w[SPX_WOTS_LEN-1-(base+lane)] - 1;
            set_chain_addr(addr[lane], base+lane);
            set_hash_addr(addr[lane], 0);
            set_type(addr[lane], SPX_ADDR_TYPE_WOTSPRF);
        }
        alpha256s_prf_batch(value, sk_seed, addr, count);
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
                alpha256s_thash_batch(value, value, pub_seed, addr, count);
            } else {
                /* Finished lanes keep their endpoint and last hash address.
                 * Compact only live lanes; partial batches use typed fallback. */
                uint32_t live_addr[4][8];
                unsigned char live_value[4][SPX_N];
                for (unsigned j = 0; j < active; ++j) {
                    memcpy(live_addr[j], addr[index[j]], sizeof(live_addr[j]));
                    memcpy(live_value[j], value[index[j]], SPX_N);
                }
                alpha256s_thash_batch(live_value, live_value, pub_seed, live_addr, active);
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
    thash(dest, pk_buffer, SPX_WOTS_LEN, pub_seed, info->pk_addr);
}

void wots_gen_leafx1(unsigned char *dest, const unsigned char *sk_seed,
                       const unsigned char *pub_seed,
                     uint32_t leaf_idx, void *v_info)
{
    leaf_core(dest, sk_seed, pub_seed, leaf_idx, v_info, NULL);
}

