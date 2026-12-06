"""Draft N64 address-word caching on the independently proved seed-prefix kernel."""
import json
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("alpha512f", "alpha512s")
source = H / (name + "-draft") / (name + "_batch.c")
proof = json.loads((source.parent / "draft-model-verification.json").read_text())
base_origin = json.loads((source.parent / "draft-origin.json").read_text())
assert proof["status"] == "PASS" and proof["source_sha256"] == sha(source)
assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
assert proof["model_sha256"] == sha(H / "next_alpha_n64_model.py")
headers = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation" / ("CEDRUSALPHA-" + name[5:])
text = source.read_text()
begin = text.index("static void xof160x4(")
end = text.index("\nstatic void prf_prepared(", begin)
cached = text[begin:end]
before = """const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const unsigned char *pub_seed, const uint32_t prefix[8], unsigned active_count)"""
after = """uint32_t words[16][4],
                     const unsigned char value[4][SPX_N],
                     const uint32_t prefix[8])"""
assert cached.count(before) == 1
cached = cached.replace("xof160x4(", "xof160_cachedx4(").replace(before, after)
before = """    uint32_t local_prefix[8];
    if (!prefix) {
        seed_prefix(local_prefix,pub_seed);
        prefix=local_prefix;
    }
    uint32_t state[8][4], words[16][4];"""
assert cached.count(before) == 1
cached = cached.replace(before, "    uint32_t state[8][4];")
before = "            words[w][lane] = load_be32((const unsigned char *)addr[lane] + 4*w);\n"
assert cached.count(before) == 1
cached = cached.replace(before, "")
cached = cached.replace("(active_count+1)/2", "2").replace("active_count*SPX_N", "4*SPX_N")
helper = r'''
_Static_assert(SPX_N == 64 && SPX_OFFSET_HASH_ADDR == 31, "N64 cached address");
static void address_words(uint32_t words[16][4], const uint32_t addr[4][8])
{
    for (unsigned w=0;w<8;++w)
        for (unsigned lane=0;lane<4;++lane)
            words[w][lane]=load_be32((const unsigned char *)addr[lane]+4*w);
}
'''
hook = r'''
#ifdef ALPHA512_TEST_HOOKS
void CACHE_PREFIX_cached_thash_hook(unsigned char out[4][SPX_N],
                                    const unsigned char in[4][SPX_N],
                                    const unsigned char *pub_seed,
                                    const uint32_t addr[4][8])
{
    uint32_t prefix[8], words[16][4];
    seed_prefix(prefix,pub_seed);
    address_words(words,addr);
    xof160_cachedx4(out,words,in,prefix);
}
#endif
'''.replace("CACHE_PREFIX", name)
text = text[:end] + "\n" + helper + cached + hook + text[end:]
before = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
after = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        uint32_t cached_words[16][4];
        if (count==4) address_words(cached_words,addr);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
assert text.count(before) == 1
text = text.replace(before, after)
before = """            if (active == count) {
                thash_prepared(value, value, pub_seed, addr, count, public_prefix);
            } else {"""
after = """            if (active == count) {
                if (count==4) {
                    for (unsigned lane=0;lane<4;++lane)
                        cached_words[7][lane]=(cached_words[7][lane]&0xffffff00U)|k;
                    xof160_cachedx4(value,cached_words,value,public_prefix);
                } else {
                    thash_prepared(value, value, pub_seed, addr, count, public_prefix);
                }
            } else {"""
assert text.count(before) == 1
text = text.replace(before, after)
dest = H / (name + "-cached-words-draft")
dest.mkdir()
(dest / (name + "_batch.c")).write_text(text)
(dest / (name + "_batch.h")).write_bytes(source.with_suffix(".h").read_bytes())
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (name + "_batch.c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source), kernel_sha256=sha(dest / (name + "_batch.c")),
    base_proof_sha256=sha(source.parent / "draft-model-verification.json"),
    parameter_header=base_origin["parameter_header"],
    parameter_header_sha256=base_origin["parameter_header_sha256"],
    effective_chain_lengths=base_origin["effective_chain_lengths"],
    bottom_tree_height=base_origin["bottom_tree_height"], N=64,
    descriptor_unchanged=True, shared_assembly_unchanged=True,
    changed_scope="Cache the address32 words across complete four-chain steps, updating the hash byte; retain seed-prefix, public and partial paths.",
    prerequisite="r54/r55 actual-main and prior raw PASS, matching source, independent guarded/captured proof, full API/KAT, three-way timing and parent/main/prior raw gates."))
print("ALPHA N64 CACHED WORDS DRAFT COMPILED", name, flush=True)
