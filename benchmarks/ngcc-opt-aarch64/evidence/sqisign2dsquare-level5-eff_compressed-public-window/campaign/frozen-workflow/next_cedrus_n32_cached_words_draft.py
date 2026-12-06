"""Cache the fixed N32 seed/address block in accepted Cedrus leaf kernels."""
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("cedrus256f", "cedrus256s")
variant = name[6:]
source = R / "vendor/ngcc-opt-aarch64/sign-03/private" / variant / "cedrusc_batch.c"
text = source.read_text()
helper = r'''
_Static_assert(SPX_N == 32 && SPX_OFFSET_HASH_ADDR == 31, "N32 cached layout");
static void leaf_words(uint32_t words[16][4], const spx_ctx *ctx,
                        const uint32_t addr[4][8])
{
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<8;++w) {
            words[w][lane]=load_be32(ctx->pub_seed+4*w);
            words[8+w][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
        }
}

static void hash96_cachedx4(unsigned char out[4][SPX_N],
                            const unsigned char value[4][SPX_N],
                            const uint32_t words[16][4])
{
    uint32_t state[8][4], tail[16][4]={{0}};
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<8;++w) {
            state[w][lane]=sm3_iv[w];
            tail[w][lane]=load_be32(value[lane]+4*w);
        }
        tail[8][lane]=0x80000000;
        tail[15][lane]=768;
    }
    pqf_sm3_compress4(state,words);
    pqf_sm3_compress4(state,tail);
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<8;++w)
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
    hash96_cachedx4(out,in,words);
}
#endif
'''
assert text.count("static void prf_prepared") == 1
text = text.replace("static void prf_prepared", helper + "\nstatic void prf_prepared")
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
                        cached_words[15][lane]=(cached_words[15][lane]&0xffffff00U)|k;
                    hash96_cachedx4(value,value,cached_words);
                } else {
                    thash_prepared(value, value, ctx, addr, count, prefix);
                }
            } else {"""
assert text.count(before) == 1
text = text.replace(before, after)
dest = H / (name + "-cached-words-draft")
dest.mkdir()
(dest / "cedrusc_batch.c").write_text(text)
(dest / "cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
headers = R / "vendor/ngcc/sign-03/Implementations/Reference_Implementation" / ("CEDRUSC-" + variant)
params = headers / "params" / ("params-cedrusc-sm3-" + variant + ".h")
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / "cedrusc_batch.c", "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source), kernel_sha256=sha(dest / "cedrusc_batch.c"),
    parameter_header=str(params), parameter_header_sha256=sha(params), N=32,
    descriptor_unchanged=True, shared_assembly_unchanged=True,
    changed_scope="Cache the fixed seed32/address32 words in complete four-chain steps; update the hash byte and value32; retain public, PRF and partial paths.",
    prerequisite="Independent guarded model/captured leaves, exact accepted source, full API/KAT, three-way timing and parent/main/prior raw gates."))
print("CEDRUS N32 CACHED WORDS DRAFT COMPILED", name, flush=True)
