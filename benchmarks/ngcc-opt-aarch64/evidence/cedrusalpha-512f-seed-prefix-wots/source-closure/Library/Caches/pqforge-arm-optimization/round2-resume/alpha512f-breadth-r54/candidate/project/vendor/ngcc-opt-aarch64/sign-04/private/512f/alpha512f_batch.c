#include <stdint.h>
#include <string.h>
#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "wotsx1.h"
#include "alpha512f_batch.h"

_Static_assert(SPX_N == 64 && SPX_ADDR_BYTES == 32, "Alpha512f input shape");
_Static_assert(SPX_WOTS_LEN == 109 && SPX_MAX_WOTS_W == 28, "Alpha512f reversed chains");
_Static_assert(SPX_BOTTOM_TREE_HEIGHT == 6, "Bottom address width");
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


void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
static void seed_prefix(uint32_t prefix[8], const unsigned char *seed)
{
    memcpy(prefix,sm3_iv,sizeof(sm3_iv));
    pqf_sm3_compress(prefix,seed,1);
}

/* The first full block is the shared 64-byte seed. Each counter tail
 * consists of the complete address, counter, padding and length 800. */
static void prf96x4(unsigned char out[4][SPX_N],
                    const uint32_t addr[4][8], const unsigned char *secret,
                    const uint32_t prefix[8], unsigned active_count)
{
    uint32_t local_prefix[8];
    unsigned char result[4][SPX_N];
    if (!prefix) {
        seed_prefix(local_prefix,secret);
        prefix=local_prefix;
    }
    for (unsigned pair=0;pair<(active_count+1)/2;++pair) {
        uint32_t state[8][4],words[16][4]={{0}};
        for (unsigned lane=0;lane<4;++lane) {
            unsigned message=2*pair+lane/2;
            for (unsigned w=0;w<8;++w) {
                state[w][lane]=prefix[w];
                words[w][lane]=load_be32((const unsigned char *)addr[message]+4*w);
            }
            words[8][lane]=1+lane%2;
            words[9][lane]=0x80000000;
            words[15][lane]=800;
        }
        pqf_sm3_compress4(state,words);
        for (unsigned lane=0;lane<4;++lane) {
            unsigned message=2*pair+lane/2;
            for (unsigned w=0;w<8;++w)
                store_be32(result[message]+32*(lane%2)+4*w,state[w][lane]);
        }
    }
    memcpy(out,result,active_count*SPX_N);
}

/* After the seed prefix, the distinct full block holds address32/value32.
 * Counter tails hold the remaining value32 and encode length 1312. */
static void xof160x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const unsigned char *pub_seed, const uint32_t prefix[8], unsigned active_count)
{
    uint32_t local_prefix[8];
    if (!prefix) {
        seed_prefix(local_prefix,pub_seed);
        prefix=local_prefix;
    }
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

static void prf_prepared(unsigned char out[4][SPX_N],
                        const unsigned char *secret, const uint32_t addr[4][8],
                        unsigned count, const uint32_t prefix[8])
{
    unsigned char result[4][SPX_N];
    if (!count) return;
    if (count==4) prf96x4(result,addr,secret,prefix,4);
    else if (count>1) {
        uint32_t addresses[4][8]={{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        prf96x4(result,addresses,secret,prefix,count);
    }
    else for (unsigned lane=0;lane<count;++lane) prf_addr(result[lane],secret,addr[lane]);
    memcpy(out,result,count*SPX_N);
}

static void thash_prepared(unsigned char out[4][SPX_N],
                          const unsigned char in[4][SPX_N],
                          const unsigned char *pub_seed, const uint32_t addr[4][8],
                          unsigned count, const uint32_t prefix[8])
{
    unsigned char result[4][SPX_N];
    if (!count) return;
    if (count==4) xof160x4(result,addr,in,pub_seed,prefix,4);
    else if (count>1) {
        uint32_t addresses[4][8]={{0}};
        unsigned char value[4][SPX_N]={{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        memcpy(value,in,count*SPX_N);
        xof160x4(result,addresses,value,pub_seed,prefix,count);
    }
    else for (unsigned lane=0;lane<count;++lane) {
        uint32_t local_addr[8];
        memcpy(local_addr,addr[lane],sizeof(local_addr));
        thash(result[lane],in[lane],1,pub_seed,local_addr);
    }
    memcpy(out,result,count*SPX_N);
}


void alpha512f_prf_batch(unsigned char out[4][SPX_N],
                        const unsigned char *secret, const uint32_t addr[4][8],
                        unsigned count)
{
    prf_prepared(out,secret,addr,count,NULL);
}

void alpha512f_thash_batch(unsigned char out[4][SPX_N],
                          const unsigned char in[4][SPX_N],
                          const unsigned char *pub_seed, const uint32_t addr[4][8],
                          unsigned count)
{
    thash_prepared(out,in,pub_seed,addr,count,NULL);
}

/* This seed-only prefix is independent of every address byte. */
static void leaf_prefix(uint32_t prefix[8], const unsigned char *seed,
                         const uint32_t addr[8])
{
    (void)addr;
    seed_prefix(prefix,seed);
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
    uint32_t secret_prefix[8], public_prefix[8];
    leaf_prefix(secret_prefix,sk_seed,info->leaf_addr);
    leaf_prefix(public_prefix,pub_seed,info->leaf_addr);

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
        prf_prepared(value, sk_seed, addr, count, secret_prefix);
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
                thash_prepared(value, value, pub_seed, addr, count, public_prefix);
            } else {
                /* Finished lanes keep their endpoint and last hash address.
                 * Compact only live lanes; partial groups stage inactive lanes locally. */
                uint32_t live_addr[4][8];
                unsigned char live_value[4][SPX_N];
                for (unsigned j = 0; j < active; ++j) {
                    memcpy(live_addr[j], addr[index[j]], sizeof(live_addr[j]));
                    memcpy(live_value[j], value[index[j]], SPX_N);
                }
                thash_prepared(live_value, live_value, pub_seed, live_addr, active, public_prefix);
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


#ifdef ALPHA512_TEST_HOOKS
void alpha512f_leaf_capture(unsigned char *dest, const unsigned char *sk_seed,
                            const unsigned char *pub_seed, uint32_t index,
                            struct leaf_info_x1 *info, unsigned char *endpoints)
{
    leaf_core(dest,sk_seed,pub_seed,index,info,endpoints);
}
#endif
