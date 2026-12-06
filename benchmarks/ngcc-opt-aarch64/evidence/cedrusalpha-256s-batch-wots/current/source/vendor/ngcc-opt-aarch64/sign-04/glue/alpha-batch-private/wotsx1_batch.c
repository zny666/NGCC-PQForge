#include <stdint.h>
#include <string.h>
#include "params.h"
#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "wotsx1.h"
#include "auxfunc.h"
#include "alpha_batch.h"

#if defined(__aarch64__) && !defined(PQF_ALPHA_SCALAR_ONLY)
#define PQF_ALPHA_VECTOR 1
void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

static uint32_t load_be(const unsigned char *p)
{
    return (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16 |
           (uint32_t)p[2]<<8 | p[3];
}

static void store_be(unsigned char *p, uint32_t x)
{
    for (unsigned i = 0; i < 4; ++i) p[i] = x >> (24-8*i);
}

static void compress_rows(uint32_t state[8][4],
                          const unsigned char rows[4][160], unsigned offset)
{
    uint32_t words[16][4];
    for (unsigned k = 0; k < 16; ++k)
        for (unsigned lane = 0; lane < 4; ++lane)
            words[k][lane] = load_be(rows[lane] + offset + 4*k);
    pqf_sm3_compress4(state, words);
}
#endif

int pqf_alpha_xof64(unsigned char out[4][64],
                    const unsigned char msg[4][160],
                    unsigned count, unsigned bytes)
{
    unsigned char staged[4][160] = {{0}};
    unsigned char result[4][64];
    if (count > 4 || (bytes != 96 && bytes != 160)) return 0;
    if (!count) return 1;
    for (unsigned lane = 0; lane < count; ++lane)
        memcpy(staged[lane], msg[lane], bytes);
#ifdef PQF_ALPHA_VECTOR
    if (count > 1) {
        static const uint32_t iv[8] = {
            0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
            0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e
        };
        uint32_t prefix[8][4];
        for (unsigned k = 0; k < 8; ++k)
            for (unsigned lane = 0; lane < 4; ++lane)
                prefix[k][lane] = iv[k];
        /* Each lane is a different chain message, including all full blocks. */
        for (unsigned off = 0; off < bytes/64*64; off += 64)
            compress_rows(prefix, staged, off);
        /* Two messages, each with counters 1 and 2, fill four tail lanes. */
        for (unsigned base = 0; base < count; base += 2) {
            unsigned char tails[4][160] = {{0}};
            uint32_t state[8][4];
            unsigned active = count-base < 2 ? count-base : 2;
            for (unsigned lane = 0; lane < 4; ++lane) {
                unsigned source = base + lane/2;
                if (source >= count) source = base;
                for (unsigned k = 0; k < 8; ++k)
                    state[k][lane] = prefix[k][source];
                memcpy(tails[lane], staged[source] + bytes/64*64, 32);
                store_be(tails[lane]+32, lane%2+1);
                tails[lane][36] = 0x80;
                /* ICCS hi is zero for these bounded lengths; lo includes counter. */
                store_be(tails[lane]+60, bytes*8+32);
            }
            compress_rows(state, tails, 0);
            for (unsigned lane = 0; lane < active*2; ++lane)
                for (unsigned k = 0; k < 8; ++k)
                    store_be(result[base+lane/2]+(lane%2)*32+k*4,
                             state[k][lane]);
        }
    } else
#endif
    {
        for (unsigned lane = 0; lane < count; ++lane)
            if (pseudoXOF(512, staged[lane], bytes*8, result[lane]) != 0)
                return 0;
    }
    for (unsigned lane = 0; lane < count; ++lane)
        memcpy(out[lane], result[lane], 64);
    return 1;
}

static void scalar_leaf(unsigned char *dest, const unsigned char *sk_seed,
                        const unsigned char *pub_seed, uint32_t leaf_idx,
                        struct leaf_info_x1 *info)
{
    unsigned char pk[SPX_WOTS_BYTES];
    uint32_t mask = leaf_idx == info->wots_sign_leaf ? 0 : UINT32_MAX;
    set_keypair_addr(info->leaf_addr, leaf_idx);
    set_keypair_addr(info->pk_addr, leaf_idx);
    for (unsigned i = 0; i < SPX_WOTS_LEN; ++i) {
        unsigned char *p = pk+i*SPX_N;
        uint32_t capture = info->wots_steps[i] | mask;
        set_chain_addr(info->leaf_addr, i);
        set_hash_addr(info->leaf_addr, 0);
        set_type(info->leaf_addr, SPX_ADDR_TYPE_WOTSPRF);
        prf_addr(p, sk_seed, info->leaf_addr);
        set_type(info->leaf_addr, SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0;; ++k) {
            if (k == capture) memcpy(info->wots_sig+i*SPX_N, p, SPX_N);
            if (k == wots_w[SPX_WOTS_LEN-1-i]-1) break;
            set_hash_addr(info->leaf_addr, k);
            thash(p, p, 1, pub_seed, info->leaf_addr);
        }
    }
    thash(dest, pk, SPX_WOTS_LEN, pub_seed, info->pk_addr);
}

void wots_gen_leafx1(unsigned char *dest, const unsigned char *sk_seed,
                     const unsigned char *pub_seed, uint32_t leaf_idx,
                     void *v_info)
{
    struct leaf_info_x1 *info = v_info;
#if !defined(PQF_ALPHA_VECTOR) || SPX_N != 64 || SPX_WOTS_LEN != 101 || SPX_ADDR_BYTES != 32
    scalar_leaf(dest, sk_seed, pub_seed, leaf_idx, info);
#else
    unsigned char pk[SPX_WOTS_BYTES];
    uint32_t mask = leaf_idx == info->wots_sign_leaf ? 0 : UINT32_MAX;
    for (unsigned i = 0; i < SPX_WOTS_LEN; ++i) {
        if (wots_w[i] < 2 || wots_w[i] > SPX_MAX_WOTS_W) {
            scalar_leaf(dest, sk_seed, pub_seed, leaf_idx, info);
            return;
        }
    }
    set_keypair_addr(info->leaf_addr, leaf_idx);
    set_keypair_addr(info->pk_addr, leaf_idx);
    for (unsigned base = 0; base < SPX_WOTS_LEN; base += 4) {
        unsigned count = SPX_WOTS_LEN-base < 4 ? SPX_WOTS_LEN-base : 4;
        uint32_t addr[4][8], limit[4], capture[4];
        unsigned char msg[4][160] = {{0}}, value[4][64];
        for (unsigned lane = 0; lane < count; ++lane) {
            unsigned i = base+lane;
            memcpy(addr[lane], info->leaf_addr, 32);
            set_chain_addr(addr[lane], i);
            set_hash_addr(addr[lane], 0);
            set_type(addr[lane], SPX_ADDR_TYPE_WOTSPRF);
            limit[lane] = wots_w[SPX_WOTS_LEN-1-i]-1;
            capture[lane] = info->wots_steps[i] | mask;
            memcpy(msg[lane], sk_seed, 64);
            memcpy(msg[lane]+64, addr[lane], 32);
        }
        /* A singleton keeps the public scalar PRF path, including its contract. */
        if (count == 1) prf_addr(value[0], sk_seed, addr[0]);
        else (void)pqf_alpha_xof64(value, msg, count, 96);
        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {
            unsigned active = 0, map[4];
            unsigned char next[4][64];
            for (unsigned lane = 0; lane < count; ++lane) {
                if (k > limit[lane]) continue;
                if (k == capture[lane])
                    memcpy(info->wots_sig+(base+lane)*64, value[lane], 64);
                if (k == limit[lane]) continue;
                set_hash_addr(addr[lane], k);
                map[active] = lane;
                memcpy(msg[active], pub_seed, 64);
                memcpy(msg[active]+64, addr[lane], 32);
                memcpy(msg[active]+96, value[lane], 64);
                ++active;
            }
            if (!active) break;
            if (active == 1) {
                unsigned lane = map[0];
                thash(value[lane], value[lane], 1, pub_seed, addr[lane]);
            } else {
                (void)pqf_alpha_xof64(next, msg, active, 160);
                for (unsigned lane = 0; lane < active; ++lane)
                    memcpy(value[map[lane]], next[lane], 64);
            }
        }
        for (unsigned lane = 0; lane < count; ++lane)
            memcpy(pk+(base+lane)*64, value[lane], 64);
        /* Preserve the scalar caller-visible last chain/hash/type bytes. */
        memcpy(info->leaf_addr, addr[count-1], 32);
    }
    thash(dest, pk, SPX_WOTS_LEN, pub_seed, info->pk_addr);
#endif
}
