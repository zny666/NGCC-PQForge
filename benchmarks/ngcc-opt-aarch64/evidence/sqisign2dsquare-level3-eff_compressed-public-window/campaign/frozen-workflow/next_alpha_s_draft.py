"""Adapt accepted Alpha batching to exact 160s and 256s input and chain shapes."""
import re
from next_pair import H,R,run,save,sha

source=R/"vendor/ngcc-opt-aarch64/sign-04/private/160f/alpha160_batch.c"
accepted=source.read_text()
for variant,n,chains,max_w in (("160s",20,30,49),("256s",32,48,46)):
    text=accepted.replace("SPX_WOTS_LEN == 40 && SPX_MAX_WOTS_W == 18",
                          f"SPX_WOTS_LEN == {chains} && SPX_MAX_WOTS_W == {max_w}")
    text=text.replace('"Alpha160 reversed chains"',f'"Alpha{variant} reversed chains"')
    if n==32:
        text=text.replace('SPX_N == 20 && SPX_ADDR_BYTES == 32, "Alpha160 input shape"',
                          'SPX_N == 32 && SPX_ADDR_BYTES == 32, "Alpha256s input shape"')
        start=text.index("/* Alpha PRF")
        end=text.index("void alpha160_prf_batch")
        prf=r'''/* Alpha256 PRF: key[32] || address[32], standard SM3, no XOF.
 * Process one full message block and one fixed padding block. */
static void hash64x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8], const unsigned char *secret)
{
    uint32_t state[8][4],words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<8;++w) {
            state[w][lane]=sm3_iv[w];
            words[w][lane]=load_be32(secret+4*w);
            words[w+8][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
        }
    pqf_sm3_compress4(state,words);
    memset(words,0,sizeof(words));
    for (unsigned lane=0;lane<4;++lane) {
        words[0][lane]=0x80000000;
        words[15][lane]=512;
    }
    pqf_sm3_compress4(state,words);
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<8;++w) store_be32(result[lane]+4*w,state[w][lane]);
    memcpy(out,result,sizeof(result));
}

'''
        cedrus=(R/"vendor/ngcc-opt-aarch64/sign-03/private/256f/cedrusc_batch.c").read_text()
        kernel=cedrus[cedrus.index("/* N=32 uses ordinary SM3"):cedrus.index("static void prf_prepared")]
        kernel=kernel.replace("const spx_ctx *ctx","const unsigned char *pub_seed").replace("ctx->pub_seed","pub_seed")
        text=text[:start]+prf+kernel+text[end:]
        text=text.replace("hash52x4(","hash64x4(").replace("hash72x4(","hash96x4(")
    text=text.replace("alpha160_",f"alpha{variant}_")
    dest=H/f"alpha{variant}-draft"
    dest.mkdir()
    (dest/f"alpha{variant}_batch.c").write_text(text)
    header=(source.with_suffix(".h")).read_text().replace("alpha160_",f"alpha{variant}_").replace("ALPHA160_BATCH_H",f"ALPHA{variant.upper()}_BATCH_H")
    (dest/f"alpha{variant}_batch.h").write_text(header)
    headers=R/"vendor/ngcc/sign-04/Implementations/Reference_Implementation"/f"CEDRUSALPHA-{variant}"
    params=headers/"params"/f"params-cedrusa-sm3-{variant}.h"
    w=[int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",params.read_text())[1].split(",")]
    assert w==([49,49]+[48]*28 if n==20 else [46]*7+[45]*41)
    run(dest,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
        "-I"+str(headers),"-I"+str(dest),"-c",dest/f"alpha{variant}_batch.c","-o",dest/"kernel.o"])
    save(dest/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
        source=str(source),source_sha256=sha(source),parameter_header_sha256=sha(params),
        kernel_sha256=sha(dest/f"alpha{variant}_batch.c"),N=n,chains=chains,
        effective_chain_lengths=w[::-1],
        changed_scope="Exact selected s-profile dimensions and fixed ordinary-SM3 input packing; reversed chain scheduler retained.",
        validation_required="Independent PRF/thash/full-leaf model, nonuniform chain ends and tail batches, full API/KAT, three-way timing, parent and main rebuilds."))
    print("ALPHA S DRAFT COMPILED",variant,flush=True)
