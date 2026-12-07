#include <stdint.h>
#include <string.h>
#include "utils.h"
#include "hash.h"
#include "thash.h"
#include "gwots.h"
#include "gwotsx1.h"
#include "address.h"
#include "params.h"
#include "batch.h"

void gwots_gen_leafx1(unsigned char *dest, const spx_ctx *ctx,
                     uint32_t leaf_idx, void *v_info)
{
    struct leaf_info_x1 *info = v_info;
    unsigned char pk[SPX_GWOTS_BYTES];
    uint32_t addresses[4][8];
    unsigned char *outputs[4];
    const unsigned char *inputs[4];
    const uint32_t mask = leaf_idx == info->gwots_sign_leaf ? 0 : UINT32_MAX;
    set_keypair_addr(info->leaf_addr, leaf_idx);
    set_keypair_addr(info->pk_addr, leaf_idx);
    /* Chains with the same radix advance together; signature capture remains
     * at the original step before its corresponding hash. */
    for (unsigned int first = 0; first < SPX_GWOTS_LEN;) {
        unsigned int end;
        uint32_t w;
        if (first < SPX_GWOTS_W1_LEN) {
            end = SPX_GWOTS_W1_LEN;
            w = SPX_GWOTS_W1;
        } else if (first < SPX_GWOTS_LEN1) {
            end = SPX_GWOTS_LEN1;
            w = SPX_GWOTS_W2;
        } else {
            end = SPX_GWOTS_LEN;
            w = SPX_GWOTS_CHECKSUM_W;
        }
        unsigned int count = end - first;
        if (count > 4) count = 4;
        for (unsigned int lane = 0; lane < count; ++lane) {
            memcpy(addresses[lane], info->leaf_addr, 32);
            set_chain_addr(addresses[lane], first + lane);
            set_hash_addr(addresses[lane], 0);
            set_type(addresses[lane], SPX_ADDR_TYPE_GWOTSPRF);
            outputs[lane] = pk + (first + lane) * SPX_N;
            inputs[lane] = outputs[lane];
        }
        pqf_prf_batch(outputs, ctx, addresses, count);
        for (unsigned int lane = 0; lane < count; ++lane)
            set_type(addresses[lane], SPX_ADDR_TYPE_GWOTS);
        for (uint32_t k = 0;; ++k) {
            for (unsigned int lane = 0; lane < count; ++lane)
                if (k == (info->gwots_steps[first + lane] | mask))
                    memcpy(info->gwots_sig + (first + lane) * SPX_N,
                           outputs[lane], SPX_N);
            if (k == w - 1) break;
            for (unsigned int lane = 0; lane < count; ++lane)
                set_hash_addr(addresses[lane], k);
            pqf_thash_batch(outputs, inputs, 1, ctx, addresses, count);
        }
        memcpy(info->leaf_addr, addresses[count - 1], 32);
        first += count;
    }
    thash(dest, pk, SPX_GWOTS_LEN, ctx, info->pk_addr);
}
