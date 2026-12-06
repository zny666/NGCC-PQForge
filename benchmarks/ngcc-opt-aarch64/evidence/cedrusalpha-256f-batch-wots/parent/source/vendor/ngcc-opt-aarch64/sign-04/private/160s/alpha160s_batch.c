#include <stdint.h>
#include <string.h>
#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "wotsx1.h"
#include "alpha160s_batch.h"

_Static_assert(SPX_N == 20 && SPX_ADDR_BYTES == 32, "Alpha160 input shape");
_Static_assert(SPX_WOTS_LEN == 30 && SPX_MAX_WOTS_W == 49, "Alpha160s reversed chains");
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

/* Alpha PRF is sk_seed[20] || address[32], without a public seed.
 * Its 52-byte message and standard SM3 padding occupy one block. */
static void hash52x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8], const unsigned char *secret)
{
    uint32_t state[8][4],words[16][4]={{0}};
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<8;++w) {
            state[w][lane]=sm3_iv[w];
            words[w+5][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
        }
        for (unsigned w=0;w<5;++w) words[w][lane]=load_be32(secret+4*w);
        words[13][lane]=0x80000000;
        words[15][lane]=416;
    }
    pqf_sm3_compress4(state,words);
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<5;++w) store_be32(result[lane]+4*w,state[w][lane]);
    memcpy(out,result,sizeof(result));
}

/* Fixed 72-byte ordinary-SM3 input: pub_seed[20] || address[32] ||
 * value[20]. Pack the first 64 bytes and the 8-byte remainder directly
 * into four-lane words; consume every input before staged output stores. */
static void hash72x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const unsigned char *pub_seed)
{
    uint32_t state[8][4], words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 8; ++w) {
            state[w][lane] = sm3_iv[w];
            words[w+5][lane] = load_be32((const unsigned char *)addr[lane]+4*w);
        }
        for (unsigned w = 0; w < 5; ++w)
            words[w][lane] = load_be32(pub_seed+4*w);
        for (unsigned w = 0; w < 3; ++w)
            words[w+13][lane] = load_be32(value[lane]+4*w);
    }
    pqf_sm3_compress4(state, words);
    memset(words, 0, sizeof(words));
    for (unsigned lane = 0; lane < 4; ++lane) {
        words[0][lane] = load_be32(value[lane]+12);
        words[1][lane] = load_be32(value[lane]+16);
        words[2][lane] = 0x80000000;
        words[15][lane] = 576;
    }
    pqf_sm3_compress4(state, words);
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned w = 0; w < 5; ++w)
            store_be32(result[lane]+4*w, state[w][lane]);
    memcpy(out, result, sizeof(result));
}

void alpha160s_prf_batch(unsigned char out[4][SPX_N],
                        const unsigned char *secret, const uint32_t addr[4][8],
                        unsigned count)
{
    unsigned char result[4][SPX_N];
    if (!count) return;
    if (count==4) hash52x4(result,addr,secret);
    else for (unsigned lane=0;lane<count;++lane) prf_addr(result[lane],secret,addr[lane]);
    memcpy(out,result,count*SPX_N);
}

void alpha160s_thash_batch(unsigned char out[4][SPX_N],
                          const unsigned char in[4][SPX_N],
                          const unsigned char *pub_seed, const uint32_t addr[4][8],
                          unsigned count)
{
    unsigned char result[4][SPX_N];
    if (!count) return;
    if (count==4) hash72x4(result,addr,in,pub_seed);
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
        alpha160s_prf_batch(value, sk_seed, addr, count);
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
                alpha160s_thash_batch(value, value, pub_seed, addr, count);
            } else {
                /* Finished lanes keep their endpoint and last hash address.
                 * Compact only live lanes; partial batches use typed fallback. */
                uint32_t live_addr[4][8];
                unsigned char live_value[4][SPX_N];
                for (unsigned j = 0; j < active; ++j) {
                    memcpy(live_addr[j], addr[index[j]], sizeof(live_addr[j]));
                    memcpy(live_value[j], value[index[j]], SPX_N);
                }
                alpha160s_thash_batch(live_value, live_value, pub_seed, live_addr, active);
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

