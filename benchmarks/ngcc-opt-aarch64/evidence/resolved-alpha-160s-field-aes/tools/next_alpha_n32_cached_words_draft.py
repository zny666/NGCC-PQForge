"""Cache the N32 seed/address block across full four-chain rounds."""
import json
import re
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("alpha256f", "alpha256s")
source = R / "vendor/ngcc-opt-aarch64/sign-04/private" / name[5:] / (name + "_batch.c")
text = source.read_text()
helper = r'''
_Static_assert(SPX_N == 32 && SPX_OFFSET_HASH_ADDR == 31, "N32 cached layout");
static void leaf_words(uint32_t words[16][4], const unsigned char *pub_seed,
                        const uint32_t addr[4][8])
{
    for (unsigned lane=0;lane<4;++lane)
        for (unsigned w=0;w<8;++w) {
            words[w][lane]=load_be32(pub_seed+4*w);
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

#ifdef ALPHA_N20_CACHE_TEST_HOOKS
void CACHE_PREFIX_cached_thash_hook(unsigned char out[4][SPX_N],
                                    const unsigned char in[4][SPX_N],
                                    const unsigned char *pub_seed,
                                    const uint32_t addr[4][8])
{
    uint32_t words[16][4];
    leaf_words(words,pub_seed,addr);
    hash96_cachedx4(out,in,words);
}
#endif

'''.replace("CACHE_PREFIX", name)
needle = "void " + name + "_prf_batch"
assert text.count(needle) == 1
text = text.replace(needle, helper + needle)
before = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
after = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        uint32_t cached_words[16][4];
        if (count==4) leaf_words(cached_words,pub_seed,addr);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
assert text.count(before) == 1
text = text.replace(before, after)
before = f"""            if (active == count) {{
                {name}_thash_batch(value, value, pub_seed, addr, count);
            }} else {{"""
after = f"""            if (active == count) {{
                if (count==4) {{
                    for (unsigned lane=0;lane<4;++lane)
                        cached_words[15][lane]=(cached_words[15][lane]&0xffffff00U)|k;
                    hash96_cachedx4(value,value,cached_words);
                }} else {{
                    {name}_thash_batch(value, value, pub_seed, addr, count);
                }}
            }} else {{"""
assert text.count(before) == 1
text = text.replace(before, after)
text += f"""
#ifdef ALPHA_N20_CACHE_TEST_HOOKS
void {name}_leaf_capture(unsigned char *dest, const unsigned char *secret,
                         const unsigned char *pub_seed, uint32_t index,
                         struct leaf_info_x1 *info, unsigned char *endpoints)
{{
    leaf_core(dest,secret,pub_seed,index,info,endpoints);
}}
#endif
"""
headers = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation" / ("CEDRUSALPHA-" + name[5:])
params = headers / "params" / ("params-cedrusa-sm3-" + name[5:] + ".h")
lengths = [int(v.strip()) for v in re.search(
    r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}", params.read_text())[1].split(",")]
dest = H / (name + "-cached-words-draft")
dest.mkdir()
(dest / (name + "_batch.c")).write_text(text)
(dest / (name + "_batch.h")).write_bytes(source.with_suffix(".h").read_bytes())
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (name + "_batch.c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    kernel_sha256=sha(dest / (name + "_batch.c")),
    parameter_header=str(params), parameter_header_sha256=sha(params),
    effective_chain_lengths=lengths[::-1], chains=len(lengths), N=32,
    descriptor_unchanged=True, shared_assembly_unchanged=True,
    changed_scope="Cache the fixed 64-byte seed/address block across full four-chain steps; update the hash byte. Public batches, PRF and partial paths retain accepted code.",
    prerequisite="Independent guards/aliases and captured endpoints, exact accepted source, full API/KAT, three-way timing and parent/main/prior raw gates."))
print("ALPHA N32 CACHED WORDS DRAFT COMPILED", name, flush=True)
