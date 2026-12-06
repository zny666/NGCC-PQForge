"""Reuse N20 leaf seed/address words on an accepted Alpha kernel."""
import json
import re
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert name in ("alpha160f", "alpha160s")
prefix = "alpha160" if name == "alpha160f" else name
source = R / "vendor/ngcc-opt-aarch64/sign-04/private" / name[5:] / (prefix + "_batch.c")
text = source.read_text()
shared = H / "cedrus160f-cached-words-draft/cedrusc_batch.c"
proof = json.loads((shared.parent / "cached-model-verification.json").read_text())
assert proof["status"] == "PASS" and proof["cached_kernel_guard_alias_cases"] == 40
assert proof["source_sha256"] == sha(shared)
helper_text = shared.read_text()
begin = helper_text.index("_Static_assert(SPX_OFFSET_HASH_ADDR")
end = helper_text.index("static void prf_prepared", begin)
helper = helper_text[begin:end].replace("const spx_ctx *ctx", "const unsigned char *pub_seed")
helper = helper.replace("ctx->pub_seed", "pub_seed").replace("leaf_words(words,ctx,addr)", "leaf_words(words,pub_seed,addr)")
helper = helper.replace("cedrusc_cached_thash_hook", prefix + "_cached_thash_hook")
helper = helper.replace("CEDRUSC_TEST_HOOKS", "ALPHA_N20_CACHE_TEST_HOOKS")
needle = "void " + prefix + "_prf_batch"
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
                {prefix}_thash_batch(value, value, pub_seed, addr, count);
            }} else {{"""
after = f"""            if (active == count) {{
                if (count==4) {{
                    for (unsigned lane=0;lane<4;++lane)
                        cached_words[12][lane]=(cached_words[12][lane]&0xffffff00U)|k;
                    hash72_cachedx4(value,value,cached_words);
                }} else {{
                    {prefix}_thash_batch(value, value, pub_seed, addr, count);
                }}
            }} else {{"""
assert text.count(before) == 1
text = text.replace(before, after)
text += f"""
#ifdef ALPHA_N20_CACHE_TEST_HOOKS
void {prefix}_leaf_capture(unsigned char *dest, const unsigned char *secret,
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
(dest / (prefix + "_batch.c")).write_text(text)
(dest / (prefix + "_batch.h")).write_bytes(source.with_suffix(".h").read_bytes())
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (prefix + "_batch.c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    kernel_sha256=sha(dest / (prefix + "_batch.c")),
    helper_source=str(shared), helper_source_sha256=sha(shared),
    parameter_header=str(params), parameter_header_sha256=sha(params),
    effective_chain_lengths=lengths[::-1], chains=len(lengths),
    N=20, descriptor_unchanged=True, shared_assembly_unchanged=True,
    changed_scope="Cache public seed/address words for full four-chain rounds; retain the accepted public batch, PRF and partial paths.",
    prerequisite="Exact accepted source, independent cached-kernel guards/aliases and captured endpoints; full API/KAT, three-way timing and parent/main gates."))
print("ALPHA CACHED WORDS DRAFT COMPILED", name, flush=True)
