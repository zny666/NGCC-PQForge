"""Prepare direct word packing for the fixed 72-byte SM3 kernel."""
from next_pair import H,R,run,save,sha

source=H/"cedrus160-draft/cedrusc_batch.c"
text=source.read_text()
start=text.index("/* Fixed N=20 input:")
end=text.index("static void prf_prepared")
replacement=r'''/* Fixed 72-byte ordinary-SM3 input: pub_seed[20] || address[32] ||
 * value[20]. Pack the first 64 bytes and the 8-byte remainder directly
 * into four-lane words; consume every input before staged output stores. */
static void hash72x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx)
{
    uint32_t state[8][4], words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 8; ++w) {
            state[w][lane] = sm3_iv[w];
            words[w+5][lane] = load_be32((const unsigned char *)addr[lane]+4*w);
        }
        for (unsigned w = 0; w < 5; ++w)
            words[w][lane] = load_be32(ctx->pub_seed+4*w);
        for (unsigned w = 0; w < 3; ++w)
            words[w+13][lane] = load_be32(value[lane]+4*w);
    }
    pqf_sm3_compress4(state, words);
    memset(words, 0, sizeof(words));
    for (unsigned lane = 0; lane < 4; ++lane) {
        words[0][lane] = load_be32(value[lane]+12);
        words[1][lane] = load_be32(value[lane]+16);
        words[2][lane] = 0x80000000;
        words[15][lane] = 576;
    }
    pqf_sm3_compress4(state, words);
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned w = 0; w < 5; ++w)
            store_be32(result[lane]+4*w, state[w][lane]);
    memcpy(out, result, sizeof(result));
}

'''
out=H/"cedrus160-packed-draft"
out.mkdir()
(out/"cedrusc_batch.c").write_text(text[:start]+replacement+text[end:])
(out/"cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation/CEDRUSC-160f"
run(out,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
    "-I"+str(headers),"-I"+str(out),"-c",out/"cedrusc_batch.c","-o",out/"kernel.o"])
save(out/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source),source_sha256=sha(source),
    kernel_sha256=sha(out/"cedrusc_batch.c"),changed_scope="N=20 block word packing only; unchanged scheduler and SM3 compressor.",
    prerequisites="Accept r29 and verify actual workspace first. Then freeze current N20 baseline, run component model, alias/ABI, full API/KAT and three-way timing."))
print("160F PACKING DRAFT COMPILED",flush=True)
