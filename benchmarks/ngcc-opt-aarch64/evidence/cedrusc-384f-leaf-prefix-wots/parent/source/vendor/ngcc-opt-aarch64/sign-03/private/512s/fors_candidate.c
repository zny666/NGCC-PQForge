#include <string.h>
#include "cedrusc_fors_prefix.h"

#ifndef PQF_REFERENCE_FORS
#error "Define PQF_REFERENCE_FORS to the pinned reference fors.c"
#endif

CEDRUSC_PRIVATE void cedrusc_reference_fors_sign(
    unsigned char *, unsigned char *, const unsigned char *,
    const spx_ctx *, const uint32_t[8]);
#define fors_sign cedrusc_reference_fors_sign
#include PQF_REFERENCE_FORS
#undef fors_sign

struct cedrusc_leaf_info {
    uint32_t leaf_addrx[8];
    struct cedrusc_prefix_scope scope;
};

static void cedrusc_leaf(unsigned char *leaf, const spx_ctx *ctx,
                          uint32_t idx, void *opaque)
{
    struct cedrusc_leaf_info *info = opaque;
    unsigned char buf[2 * SPX_N + SPX_ADDR_BYTES];
    set_tree_index(info->leaf_addrx, idx);
    set_type(info->leaf_addrx, SPX_ADDR_TYPE_FORSPRF);
    memcpy(buf, ctx->pub_seed, SPX_N);
    memcpy(buf + SPX_N, info->leaf_addrx, SPX_ADDR_BYTES);
    memcpy(buf + SPX_N + SPX_ADDR_BYTES, ctx->sk_seed, SPX_N);
    (void)cedrusc_scoped_xof(&info->scope, SPX_N * 8, buf, sizeof(buf) * 8, leaf);

    /* Rebuild from the real retained leaf, even if PRF left it untouched.
     * No cached secret/endpoint can replace this input after a failure. */
    set_type(info->leaf_addrx, SPX_ADDR_TYPE_FORSTREE);
    memcpy(buf, ctx->pub_seed, SPX_N);
    memcpy(buf + SPX_N, info->leaf_addrx, SPX_ADDR_BYTES);
    memcpy(buf + SPX_N + SPX_ADDR_BYTES, leaf, SPX_N);
    (void)cedrusc_scoped_xof(&info->scope, SPX_N * 8, buf, sizeof(buf) * 8, leaf);
}

void fors_sign(unsigned char *sig, unsigned char *pk, const unsigned char *m,
               const spx_ctx *ctx, const uint32_t fors_addr[8])
{
    uint32_t indices[SPX_FORS_TREES];
    unsigned char roots[SPX_FORS_TREES * SPX_N];
    uint32_t fors_tree_addr[8] = {0};
    struct cedrusc_leaf_info info = {0};
    uint32_t fors_pk_addr[8] = {0};
    copy_keypair_addr(fors_tree_addr, fors_addr);
    copy_keypair_addr(info.leaf_addrx, fors_addr);
    copy_keypair_addr(fors_pk_addr, fors_addr);
    set_type(fors_pk_addr, SPX_ADDR_TYPE_FORSPK);
    message_to_indices(indices, m);
    for (unsigned i = 0; i < SPX_FORS_TREES; ++i) {
        uint32_t offset = i * (1 << SPX_FORS_HEIGHT);
        set_tree_height(fors_tree_addr, 0);
        set_tree_index(fors_tree_addr, indices[i] + offset);
        set_type(fors_tree_addr, SPX_ADDR_TYPE_FORSPRF);
        prf_addr(sig, ctx, fors_tree_addr);
        set_type(fors_tree_addr, SPX_ADDR_TYPE_FORSTREE);
        sig += SPX_N;
        treehashx1(roots + i * SPX_N, sig, ctx, indices[i], offset,
                   SPX_FORS_HEIGHT, cedrusc_leaf, fors_tree_addr, &info);
        sig += SPX_N * SPX_FORS_HEIGHT;
    }
    thash(pk, roots, SPX_FORS_TREES, ctx, fors_pk_addr);
    volatile unsigned char *p = (volatile unsigned char *)&info.scope;
    for (unsigned i = 0; i < sizeof(info.scope); ++i) p[i] = 0;
}

_Static_assert(SPX_N == 64 && SPX_ADDR_BYTES == 32, "CEDRUSC-512 only");
_Static_assert((SPX_FORS_HEIGHT == 14 && SPX_FORS_TREES == 44) ||
               (SPX_FORS_HEIGHT == 11 && SPX_FORS_TREES == 59),
               "Only CEDRUSC-512s/f");
