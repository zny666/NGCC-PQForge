"""Draft N20 Alpha WOTS batching with its distinct PRF and reversed chain order."""
import re
from next_pair import H,R,sha,save,run

source=H/"cedrus160-packed-draft/cedrusc_batch.c"
original=source.read_text()
kernel=original[original.index("/* Fixed 72-byte ordinary-SM3 input:"):original.index("static void prf_prepared")]
kernel=kernel.replace("const spx_ctx *ctx","const unsigned char *pub_seed").replace("ctx->pub_seed","pub_seed")
prefix=r'''#include <stdint.h>
#include <string.h>
#include "address.h"
#include "hash.h"
#include "thash.h"
#include "wots.h"
#include "wotsx1.h"
#include "alpha160_batch.h"

_Static_assert(SPX_N == 20 && SPX_ADDR_BYTES == 32, "Alpha160 input shape");
_Static_assert(SPX_WOTS_LEN == 40 && SPX_MAX_WOTS_W == 18, "Alpha160 reversed chains");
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

'''
batch=r'''void alpha160_prf_batch(unsigned char out[4][SPX_N],
                        const unsigned char *secret, const uint32_t addr[4][8],
                        unsigned count)
{
    unsigned char result[4][SPX_N];
    if (!count) return;
    if (count==4) hash52x4(result,addr,secret);
    else for (unsigned lane=0;lane<count;++lane) prf_addr(result[lane],secret,addr[lane]);
    memcpy(out,result,count*SPX_N);
}

void alpha160_thash_batch(unsigned char out[4][SPX_N],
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

'''
scheduler=original[original.index("static void leaf_core"):original.index("#ifdef CEDRUSC_TEST_HOOKS")]
scheduler=scheduler.replace("const spx_ctx *ctx","const unsigned char *sk_seed,\n                       const unsigned char *pub_seed")
scheduler=scheduler.replace("    uint32_t prefix[8] = {0};\n","")
scheduler=scheduler.replace("top[lane] = wots_w[base+lane] - 1;","top[lane] = wots_w[SPX_WOTS_LEN-1-(base+lane)] - 1;")
scheduler=scheduler.replace("prf_prepared(value, ctx, addr, count, prefix);","alpha160_prf_batch(value, sk_seed, addr, count);")
scheduler=scheduler.replace("thash_prepared(value, value, ctx, addr, count, prefix);","alpha160_thash_batch(value, value, pub_seed, addr, count);")
scheduler=scheduler.replace("thash_prepared(live_value, live_value, ctx, live_addr, active, prefix);","alpha160_thash_batch(live_value, live_value, pub_seed, live_addr, active);")
scheduler=scheduler.replace("SPX_WOTS_LEN, ctx, info->pk_addr","SPX_WOTS_LEN, pub_seed, info->pk_addr")
scheduler=scheduler.replace("leaf_core(dest, ctx, leaf_idx, v_info, NULL);","leaf_core(dest, sk_seed, pub_seed, leaf_idx, v_info, NULL);")
assert "ctx" not in scheduler and "prefix" not in scheduler and "prepared" not in scheduler
out=H/"alpha160-draft"
out.mkdir()
(out/"alpha160_batch.c").write_text(prefix+kernel+batch+scheduler)
(out/"alpha160_batch.h").write_text(r'''#ifndef ALPHA160_BATCH_H
#define ALPHA160_BATCH_H
#include "params.h"
/* count 0..4; staged output supports input/output and cross-lane aliasing. */
void alpha160_prf_batch(unsigned char out[4][SPX_N], const unsigned char *secret,
                        const uint32_t addr[4][8], unsigned count);
void alpha160_thash_batch(unsigned char out[4][SPX_N], const unsigned char in[4][SPX_N],
                          const unsigned char *pub_seed, const uint32_t addr[4][8], unsigned count);
#endif
''')
headers=R/"vendor/ngcc/sign-04/Implementations/Reference_Implementation/CEDRUSALPHA-160f"
params=headers/"params/params-cedrusa-sm3-160f.h"
chain_lengths=[int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",params.read_text())[1].split(",")]
assert chain_lengths==[18]*35+[17]*5
run(out,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
    "-I"+str(headers),"-I"+str(out),"-c",out/"alpha160_batch.c","-o",out/"kernel.o"])
save(out/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source),source_sha256=sha(source),parameter_header_sha256=sha(params),
    kernel_sha256=sha(out/"alpha160_batch.c"),N=20,chains=40,
    effective_chain_lengths=chain_lengths[::-1],
    changed_scope="Private Alpha160f scheduler: one-block 52-byte PRF, two-block 72-byte thash, reverse wots_w indexing retained.",
    required_validation="Distinct five-argument leaf ABI and independent Alpha PRF/root model; partial live lanes at steps 16/17; guards/aliases, full API/DRNG/KAT, three-way timing and parent/main rebuilds."))
print("ALPHA160F DRAFT COMPILED",flush=True)
