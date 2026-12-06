"""Cache the N48 address suffix on an independently proved leaf-prefix draft."""
import json
import re
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("alpha384f", "alpha384s")
source = H / (name + "-prefix-draft") / (name + "_batch.c")
proof_path = source.parent / "draft-model-verification.json"
proof = json.loads(proof_path.read_text())
assert proof["status"] == "PASS" and proof["source_sha256"] == sha(source)
assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
assert proof["constants_sha256"] == sha(H / "alpha_draft_constants.c")
headers = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation" / ("CEDRUSALPHA-" + name[5:])
params = headers / "params" / ("params-cedrusa-sm3-" + name[5:] + ".h")
lengths = [int(v.strip()) for v in re.search(
    r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}", params.read_text())[1].split(",")][::-1]
if name == "alpha384f":
    assert lengths == [29] * 19 + [30] * 61
else:
    assert proof["effective_chain_lengths"] == lengths
text = source.read_text()
begin = text.index("static void xof128x4(")
end = text.index("\nstatic void prf_prepared(", begin)
original = text[begin:end]
tail = "    pqf_sm3_compress4(state, words);\n" + original[original.index("    for (unsigned pair = 0; pair < 2; ++pair)"):]
assert tail.startswith("    pqf_sm3_compress4(state, words);\n    for (unsigned pair")
helper = r'''
_Static_assert(SPX_N == 48 && SPX_OFFSET_HASH_ADDR == 31,
               "N48 cached address suffix");
static void suffix_words(uint32_t words[16][4], const uint32_t addr[4][8])
{
    for (unsigned w=0;w<4;++w)
        for (unsigned lane=0;lane<4;++lane)
            words[w][lane]=load_be32((const unsigned char *)addr[lane]+16+4*w);
}
static void xof128_cachedx4(unsigned char out[4][SPX_N],
                           uint32_t words[16][4],
                           const unsigned char value[4][SPX_N],
                           const uint32_t prefix[8])
{
    uint32_t state[8][4];
    unsigned char result[4][SPX_N];
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<8;++w) state[w][lane]=prefix[w];
        for (unsigned w=0;w<12;++w)
            words[4+w][lane]=load_be32(value[lane]+4*w);
    }
''' + tail
text = text[:end] + "\n" + helper + text[end:]
before = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
after = """        for (unsigned lane = 0; lane < count; ++lane)
            set_type(addr[lane], SPX_ADDR_TYPE_WOTS);
        uint32_t cached_words[16][4];
        if (count==4) suffix_words(cached_words,addr);
        for (unsigned k = 0; k < SPX_MAX_WOTS_W; ++k) {"""
assert text.count(before) == 1
text = text.replace(before, after)
before = """            if (active == count) {
                thash_prepared(value, value, pub_seed, addr, count, public_prefix);
            } else {"""
after = """            if (active == count) {
                if (count==4) {
                    for (unsigned lane=0;lane<4;++lane)
                        cached_words[3][lane]=(cached_words[3][lane]&0xffffff00U)|k;
                    xof128_cachedx4(value,cached_words,value,public_prefix);
                } else {
                    thash_prepared(value, value, pub_seed, addr, count, public_prefix);
                }
            } else {"""
assert text.count(before) == 1
text = text.replace(before, after)
text += r'''
#ifdef ALPHA384_TEST_HOOKS
/* The internal leaf path shares address bytes 0..15 across all four lanes. */
void CACHE_PREFIX_cached_thash_hook(unsigned char out[4][SPX_N],
                                    const unsigned char in[4][SPX_N],
                                    const unsigned char *pub_seed,
                                    const uint32_t addr[4][8])
{
    uint32_t prefix[8], words[16][4];
    leaf_prefix(prefix,pub_seed,addr[0]);
    suffix_words(words,addr);
    xof128_cachedx4(out,words,in,prefix);
}
#endif
'''.replace("CACHE_PREFIX", name)
dest = H / (name + "-cached-words-draft")
dest.mkdir()
(dest / (name + "_batch.c")).write_text(text)
(dest / (name + "_batch.h")).write_bytes(source.with_suffix(".h").read_bytes())
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (name + "_batch.c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source), kernel_sha256=sha(dest / (name + "_batch.c")),
    base_proof_sha256=sha(proof_path), parameter_header=str(params),
    parameter_header_sha256=sha(params), effective_chain_lengths=lengths, N=48,
    descriptor_unchanged=True, shared_assembly_unchanged=True,
    transformation_sha256=sha(H / "next_alpha_n48_cached_words_draft.py"),
    changed_scope="Cache address bytes 16..31 in full four-chain iterations, update the hash byte, and retain the proved leaf-prefix, public and partial paths.",
    prerequisite="r47/r49 prefix actual-main and prior raw PASS with exact source; independent guarded/captured and cached hook proofs; full API/KAT, three-way timing, parent/main gates."))
print("ALPHA N48 CACHED WORDS DRAFT COMPILED", name, flush=True)
