"""Cache N64 address words on an independently proved Cedrus kernel."""
import json
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("cedrus512f", "cedrus512s")
suffix = "partial-draft" if name == "cedrus512f" else "singleton-draft"
source = H / (name + "-" + suffix) / "cedrusc_batch.c"
proof_path = source.parent / "draft-model-verification.json"
proof = json.loads(proof_path.read_text())
origin = json.loads((source.parent / "draft-origin.json").read_text())
assert proof["status"] == "PASS" and proof["source_sha256"] == sha(source)
assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
assert proof["model_sha256"] == sha(H / "next_cedrus_n64_model.py")
assert proof["constants_sha256"] == sha(H / "cedrus384_constants.c")
headers = R / "vendor/ngcc/sign-03/Implementations/Reference_Implementation" / ("CEDRUSC-" + name[6:])
text = source.read_text()
begin = text.index("static void xof160x4(")
end = text.index("\nstatic void ", begin + 1)
cached = text[begin:end]
before = """const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const uint32_t prefix[8]"""
assert cached.count(before) == 1
cached = cached.replace(before, """uint32_t words[16][4],
                     const unsigned char value[4][SPX_N],
                     const uint32_t prefix[8]""")
cached = cached.replace("xof160x4(", "xof160_cachedx4(")
if name == "cedrus512f":
    assert cached.count(", unsigned active_count") == 1
    cached = cached.replace(", unsigned active_count", "")
    cached = cached.replace("(active_count+1)/2", "2").replace("active_count*SPX_N", "4*SPX_N")
assert cached.count("uint32_t state[8][4], words[16][4];") == 1
cached = cached.replace("uint32_t state[8][4], words[16][4];", "uint32_t state[8][4];")
before = "            words[w][lane] = load_be32((const unsigned char *)addr[lane] + 4*w);\n"
assert cached.count(before) == 1
cached = cached.replace(before, "")
helper = r'''
_Static_assert(SPX_N == 64 && SPX_OFFSET_HASH_ADDR == 31, "N64 cached address");
static void address_words(uint32_t words[16][4], const uint32_t addr[4][8])
{
    for (unsigned w=0;w<8;++w)
        for (unsigned lane=0;lane<4;++lane)
            words[w][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
}
'''
text = text[:end] + "\n" + helper + cached + text[end:]
before = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
after = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        uint32_t cached_words[16][4];
        if (count==4) address_words(cached_words,addr);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
if name == "cedrus512s":
    before = before.replace("k < SPX_MAX_WOTS_W", "")
    after = after.replace("k < SPX_MAX_WOTS_W", "")
assert text.count(before) == 1
text = text.replace(before, after)
before = """            if (active == count) {
                thash_prepared(value, value, ctx, addr, count, prefix);
            } else {"""
after = """            if (active == count) {
                if (count==4) {
                    for (unsigned lane=0;lane<4;++lane)
                        cached_words[7][lane]=(cached_words[7][lane]&0xffffff00U)|k;
                    xof160_cachedx4(value,cached_words,value,prefix);
                } else {
                    thash_prepared(value, value, ctx, addr, count, prefix);
                }
            } else {"""
if name == "cedrus512s":
    before = """            thash_prepared(value, value, ctx, addr, count, prefix);
"""
    after = """            if (count==4) {
                for (unsigned lane=0;lane<4;++lane)
                    cached_words[7][lane]=(cached_words[7][lane]&0xffffff00U)|k;
                xof160_cachedx4(value,cached_words,value,prefix);
            } else {
                thash_prepared(value, value, ctx, addr, count, prefix);
            }
"""
assert text.count(before) == 1
text = text.replace(before, after)
text += r'''
#ifdef CEDRUSC_TEST_HOOKS
void cedrusc_cached_thash_hook(unsigned char out[4][SPX_N],
                               const unsigned char in[4][SPX_N],
                               const spx_ctx *ctx,
                               const uint32_t addr[4][8])
{
    uint32_t prefix[8], words[16][4];
    seed_prefix(prefix,ctx);
    address_words(words,addr);
    xof160_cachedx4(out,words,in,prefix);
}
#endif
'''
dest = H / (name + "-cached-words-draft")
dest.mkdir()
(dest / "cedrusc_batch.c").write_text(text)
(dest / "cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / "cedrusc_batch.c",
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source), kernel_sha256=sha(dest / "cedrusc_batch.c"),
    base_proof_sha256=sha(proof_path), parameter_header=origin["parameter_header"],
    parameter_header_sha256=origin["parameter_header_sha256"],
    effective_chain_lengths=origin["effective_chain_lengths"],
    bottom_tree_height=origin["bottom_tree_height"], N=64,
    descriptor_unchanged=True, shared_assembly_unchanged=True,
    transformation_sha256=sha(H / "next_cedrus_n64_cached_words_draft.py"),
    changed_scope="Cache address32 words across full four-chain steps and update the hash byte; retain seed-prefix, public and partial/singleton paths.",
    prerequisite="r56/r57 actual-main and prior raw PASS with exact source; independent public/captured/cached proof; full API/KAT, three-way timing and parent/main gates."))
print("CEDRUS N64 CACHED WORDS DRAFT COMPILED", name, flush=True)
