"""Prepare N48 Alpha PRF/XOF batching with exact reversed chain dimensions."""
import re
from next_pair import H,R,run,sha,save

source=H/"alpha256f-draft/alpha256f_batch.c"
cedrus=H/"cedrus384f-draft/cedrusc_batch.c"
headers=R/"vendor/ngcc/sign-04/Implementations/Reference_Implementation/CEDRUSALPHA-384f"
params=headers/"params/params-cedrusa-sm3-384f.h"
lengths=[int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",params.read_text())[1].split(",")]
assert lengths==[30]*61+[29]*19
dest=H/"alpha384f-draft"
dest.mkdir()
text=source.read_text().replace("alpha256f","alpha384f").replace("Alpha256f","Alpha384f")
text=text.replace("SPX_N == 32","SPX_N == 48")
text=text.replace("SPX_WOTS_LEN == 63 && SPX_MAX_WOTS_W == 18",
                  "SPX_WOTS_LEN == 80 && SPX_MAX_WOTS_W == 30")
begin=text.index("/* Alpha256 PRF")
end=text.index("void alpha384f_prf_batch")
prf=r'''/* key[48] || address[32] || counter[4]: first block shared per
 * message, tail counter fork after the final 16 address bytes. */
static void prf80x4(unsigned char out[4][SPX_N],
                    const uint32_t addr[4][8], const unsigned char *secret)
{
    uint32_t state[8][4],words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<8;++w) state[w][lane]=sm3_iv[w];
        for (unsigned w=0;w<12;++w) words[w][lane]=load_be32(secret+4*w);
        for (unsigned w=0;w<4;++w)
            words[12+w][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
    }
    pqf_sm3_compress4(state,words);
    for (unsigned pair=0;pair<2;++pair) {
        uint32_t tails[8][4],padding[16][4]={{0}};
        for (unsigned lane=0;lane<4;++lane) {
            unsigned message=2*pair+lane/2;
            for (unsigned w=0;w<8;++w) tails[w][lane]=state[w][message];
            for (unsigned w=0;w<4;++w)
                padding[w][lane]=load_be32((const unsigned char *)addr[message]+16+4*w);
            padding[4][lane]=1+lane%2;
            padding[5][lane]=0x80000000;
            padding[15][lane]=672;
        }
        pqf_sm3_compress4(tails,padding);
        for (unsigned lane=0;lane<4;++lane) {
            unsigned message=2*pair+lane/2;
            unsigned count=lane%2?4:8;
            for (unsigned w=0;w<count;++w)
                store_be32(result[message]+32*(lane%2)+4*w,tails[w][lane]);
        }
    }
    memcpy(out,result,sizeof(result));
}

'''
thash=cedrus.read_text()
thash=thash[thash.index("/* pub_seed (48)"):thash.index("static void prf_prepared")]
thash=thash.replace("const spx_ctx *ctx)","const unsigned char *pub_seed)")
thash=thash.replace("ctx->pub_seed","pub_seed")
text=text[:begin]+prf+thash+text[end:]
text=text.replace("hash64x4(result,addr,secret);","prf80x4(result,addr,secret);")
text=text.replace("hash96x4(result,addr,in,pub_seed);","xof128x4(result,addr,in,pub_seed);")
text+=r'''
#ifdef ALPHA384_TEST_HOOKS
void alpha384f_leaf_capture(unsigned char *dest, const unsigned char *sk_seed,
                            const unsigned char *pub_seed, uint32_t index,
                            struct leaf_info_x1 *info, unsigned char *endpoints)
{
    leaf_core(dest,sk_seed,pub_seed,index,info,endpoints);
}
#endif
'''
(dest/"alpha384f_batch.c").write_text(text)
(dest/"alpha384f_batch.h").write_text(source.with_suffix(".h").read_text().replace(
    "alpha256f","alpha384f").replace("ALPHA256F","ALPHA384F"))
run(dest,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
    "-I"+str(headers),"-I"+str(dest),"-c",dest/"alpha384f_batch.c","-o",dest/"kernel.o"])
save(dest/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source),source_sha256=sha(source),thash_source_sha256=sha(cedrus),
    kernel_sha256=sha(dest/"alpha384f_batch.c"),parameter_header_sha256=sha(params),
    N=48,chains=80,effective_chain_lengths=lengths[::-1],
    changed_scope="80-byte secret/address PRF and 128-byte thash with counter fork; 48-byte output; reversed chain scheduler retained.",
    validation_required="Independent counter XOF and full leaf capture; page extents and aliases; full API/KAT; three-way timing and ordinary rebuilds before publication."))
print("ALPHA384F DRAFT COMPILED",flush=True)
