"""Cache the fixed seed/address words during full N20 leaf chain rounds."""
import shutil
import sys
from next_pair import H, R, run, save, sha

args = sys.argv[1:]
name = "cedrus160s" if args == ["cedrus160s"] else "cedrus160f"
assert args in ([], ["--resume-shape"], ["cedrus160s"])
variant = name[6:]
source = R / "vendor/ngcc-opt-aarch64/sign-03/private" / variant / "cedrusc_batch.c"
text = source.read_text()
helper = r'''
_Static_assert(SPX_OFFSET_HASH_ADDR == 31, "Cached hash byte position");
static void leaf_words(uint32_t words[16][4], const spx_ctx *ctx,
                        const uint32_t addr[4][8])
{
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<5;++w)
            words[w][lane]=load_be32(ctx->pub_seed+4*w);
        for (unsigned w=0;w<8;++w)
            words[5+w][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
    }
}

/* The persistent first block retains seed/address words across chain steps.
 * Stage all value words and output; the compressor leaves input words intact. */
static void hash72_cachedx4(unsigned char out[4][SPX_N],
                            const unsigned char value[4][SPX_N],
                            uint32_t words[16][4])
{
    uint32_t state[8][4],tail[16][4]={{0}};
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<8;++w)
            state[w][lane]=sm3_iv[w];
        for (unsigned w=0;w<3;++w)
            words[13+w][lane]=load_be32(value[lane]+4*w);
        for (unsigned w=0;w<2;++w)
            tail[w][lane]=load_be32(value[lane]+12+4*w);
        tail[2][lane]=0x80000000;
        tail[15][lane]=576;
    }
    pqf_sm3_compress4(state,words);
    pqf_sm3_compress4(state,tail);
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<5;++w)
            store_be32(result[lane]+4*w,state[w][lane]);
    memcpy(out,result,sizeof(result));
}

#ifdef CEDRUSC_TEST_HOOKS
void cedrusc_cached_thash_hook(unsigned char out[4][SPX_N],
                               const unsigned char in[4][SPX_N],
                               const spx_ctx *ctx, const uint32_t addr[4][8])
{
    uint32_t words[16][4];
    leaf_words(words,ctx,addr);
    hash72_cachedx4(out,in,words);
}
#endif

'''
assert text.count("static void prf_prepared") == 1
text = text.replace("static void prf_prepared", helper + "static void prf_prepared")
before = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
after = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        uint32_t cached_words[16][4];
        if (count==4) leaf_words(cached_words,ctx,addr);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
assert text.count(before) == 1
text = text.replace(before, after)
before = """            if (active == count) {
                thash_prepared(value, value, ctx, addr, count, prefix);
            } else {"""
after = """            if (active == count) {
                if (count==4) {
                    for (unsigned lane=0;lane<4;++lane)
                        cached_words[12][lane]=(cached_words[12][lane]&0xffffff00U)|k;
                    hash72_cachedx4(value,value,cached_words);
                } else {
                    thash_prepared(value, value, ctx, addr, count, prefix);
                }
            } else {"""
assert text.count(before) == 1
text = text.replace(before, after)
dest = H / (name + "-cached-words-draft")
resume = sys.argv[1:] == ["--resume-shape"]
if resume:
    assert dest.is_dir()
    preserved = dest / "initial-shape-attempt"
    preserved.mkdir()
    for filename in ("shape-compile.command.json", "shape-compile.log",
                     "cedrusc_batch.c", "cedrusc_batch.h"):
        shutil.copy2(dest / filename, preserved / filename)
else:
    dest.mkdir()
(dest / "cedrusc_batch.c").write_text(text)
(dest / "cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
headers = R / "vendor/ngcc/sign-03/Implementations/Reference_Implementation" / ("CEDRUSC-" + variant)
shape_tag = "shape-compile-resumed" if resume else "shape-compile"
run(dest, shape_tag, ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / "cedrusc_batch.c",
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    kernel_sha256=sha(dest / "cedrusc_batch.c"),
    parameter_header=str(headers / "params" / ("params-cedrusc-sm3-" + variant + ".h")),
    parameter_header_sha256=sha(headers / "params" / ("params-cedrusc-sm3-" + variant + ".h")),
    descriptor_unchanged=True, shared_assembly_unchanged=True,
    shape_compile_tag=shape_tag, initial_shape_attempt_preserved=resume,
    changed_scope="Cache seed/address word layout for full four-chain leaf steps; update the hash byte and value words. Public batches, PRF and partial scheduling retain installed paths.",
    prerequisite="Independent cached-kernel guards/aliases and captured full leaves, exact installed source, full API/KAT, three-way timing, parent/main and prior raw gates."))
print("CEDRUS CACHED WORDS DRAFT COMPILED", flush=True)
