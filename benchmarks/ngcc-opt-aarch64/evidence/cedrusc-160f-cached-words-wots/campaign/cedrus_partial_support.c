#include <stdint.h>
#include <string.h>
#include "params.h"
#include "context.h"
#include "auxfunc.h"

/* Only supplies the draft's scalar fallback and WOTS parameter constant.
 * The draft compressor and full leaf routine are linked unchanged. */
const unsigned int wots_w[] = SPX_WOTS_W_ARRAY;

void prf_addr(unsigned char *out, const spx_ctx *ctx, const uint32_t addr[8])
{
    unsigned char message[2*SPX_N+32], result[32];
    memcpy(message,ctx->pub_seed,SPX_N);
    memcpy(message+SPX_N,addr,32);
    memcpy(message+SPX_N+32,ctx->sk_seed,SPX_N);
    sm3hash(256,message,sizeof(message)*8,result);
    memcpy(out,result,SPX_N);
}

void thash(unsigned char *out, const unsigned char *in, unsigned int inblocks,
           const spx_ctx *ctx, uint32_t addr[8])
{
    unsigned char message[SPX_N+32+inblocks*SPX_N], result[32];
    memcpy(message,ctx->pub_seed,SPX_N);
    memcpy(message+SPX_N,addr,32);
    memcpy(message+SPX_N+32,in,inblocks*SPX_N);
    sm3hash(256,message,sizeof(message)*8,result);
    memcpy(out,result,SPX_N);
}
