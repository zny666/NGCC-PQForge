#ifndef CEDRUSC_BATCH_H
#define CEDRUSC_BATCH_H

#include "context.h"
#include "wotsx1.h"

/* Internal bounded APIs: count in [0,4], raw address bytes are not normalized.
 * Outputs are staged; inputs may alias outputs, including across lanes.
 * Output lanes themselves must not overlap. No input/address/context mutation. */
void cedrusc_prf_batch(unsigned char out[4][SPX_N], const spx_ctx *ctx,
                       const uint32_t addr[4][8], unsigned count);
void cedrusc_thash_batch(unsigned char out[4][SPX_N],
                         const unsigned char in[4][SPX_N], const spx_ctx *ctx,
                         const uint32_t addr[4][8], unsigned count);

#ifdef CEDRUSC_TEST_HOOKS
void cedrusc_wots_leaf_capture(unsigned char *dest, const spx_ctx *ctx,
                               uint32_t leaf_idx, struct leaf_info_x1 *info,
                               unsigned char endpoints[SPX_WOTS_BYTES]);
#endif
#endif
