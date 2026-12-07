#ifndef PQF_PHOENIX_BATCH_H
#define PQF_PHOENIX_BATCH_H
#include "context.h"
#include <stdint.h>
/* Each lane has an independent raw address and exact-size node buffer. */
void pqf_thash_batch(unsigned char **out, const unsigned char **in,
                     unsigned int blocks, const spx_ctx *ctx,
                     uint32_t addr[][8], unsigned int count);
void pqf_prf_batch(unsigned char **out, const spx_ctx *ctx,
                   uint32_t addr[][8], unsigned int count);
#endif
