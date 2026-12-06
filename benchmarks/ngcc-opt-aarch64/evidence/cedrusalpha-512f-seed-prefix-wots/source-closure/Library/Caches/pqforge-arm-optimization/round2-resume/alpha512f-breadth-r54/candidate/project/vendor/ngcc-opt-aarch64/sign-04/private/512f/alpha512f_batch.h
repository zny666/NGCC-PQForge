#ifndef ALPHA512F_BATCH_H
#define ALPHA512F_BATCH_H
#include "params.h"
/* count 0..4; staged output supports input/output and cross-lane aliasing. */
void alpha512f_prf_batch(unsigned char out[4][SPX_N], const unsigned char *secret,
                        const uint32_t addr[4][8], unsigned count);
void alpha512f_thash_batch(unsigned char out[4][SPX_N], const unsigned char in[4][SPX_N],
                          const unsigned char *pub_seed, const uint32_t addr[4][8], unsigned count);
#endif
