#include <stdint.h>
#include <string.h>
#include "utils.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "wotsx1.h"
#include "address.h"
#include "params.h"
#include "batch8.h"

void wots_gen_leafx1(unsigned char *dest, const spx_ctx *ctx,
                     uint32_t leaf_idx, void *v_info)
{
    struct leaf_info_x1 *info = v_info;
    unsigned char pk[SPX_WOTS_BYTES];
    set_keypair_addr(info->leaf_addr, leaf_idx);
    set_keypair_addr(info->pk_addr, leaf_idx);
    for (unsigned base = 0; base < SPX_WOTS_LEN; base += 8) {
        uint32_t addr[8][8];
        unsigned char scratch[8][SPX_N];
        unsigned char *out[8];
        const unsigned char *in[8];
        unsigned active = SPX_WOTS_LEN-base < 8 ? SPX_WOTS_LEN-base : 8;
        unsigned maximum = 0;
        for (unsigned l = 0; l < 8; ++l) {
            unsigned i = base + (l < active ? l : 0);
            memcpy(addr[l], info->leaf_addr, 32);
            set_chain_addr(addr[l], i);
            set_hash_addr(addr[l], 0);
            set_type(addr[l], SPX_ADDR_TYPE_WOTSPRF);
            out[l] = l < active ? pk + i*SPX_N : scratch[l];
            in[l] = out[l];
            if (wots_w[i]-1 > maximum) maximum = wots_w[i]-1;
        }
        pqf_hash8(out, in, 1, ctx, addr, 1);
        for (unsigned l = 0; l < 8; ++l) set_type(addr[l], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k <= maximum; ++k) {
            for (unsigned l = 0; l < active; ++l) {
                unsigned i = base+l;
                if (leaf_idx == info->wots_sign_leaf && k == info->wots_steps[i])
                    memcpy(info->wots_sig + i*SPX_N, pk + i*SPX_N, SPX_N);
                /* Keep completed chains unchanged while the other lanes advance. */
                if (k == wots_w[i]-1) {
                    memcpy(scratch[l], pk + i*SPX_N, SPX_N);
                    out[l] = scratch[l];
                    in[l] = scratch[l];
                }
            }
            if (k == maximum) break;
            for (unsigned l = 0; l < 8; ++l) set_hash_addr(addr[l], k);
            pqf_hash8(out, in, 1, ctx, addr, 0);
        }
    }
    thash(dest, pk, SPX_WOTS_LEN, ctx, info->pk_addr);
}
