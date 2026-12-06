"""Reuse the installed leaf seed prefix for its final single N64 chain."""
import re
from next_pair import H, R, run, save, sha

source = R / "vendor/ngcc-opt-aarch64/sign-03/private/512s/cedrusc_batch.c"
text = source.read_text()
helper = r'''/* Fixed N64 singleton: reuse seed state, compress the independent
 * address/value block once, then fork both counters without heap buffers. */
static void xof160x1(unsigned char out[SPX_N], const uint32_t addr[8],
                     const unsigned char value[SPX_N], const uint32_t prefix[8])
{
    unsigned char block[64],result[SPX_N];
    uint32_t middle[8],state[8][4],words[16][4]={{0}};
    memcpy(middle,prefix,sizeof(middle));
    memcpy(block,addr,32);
    memcpy(block+32,value,32);
    pqf_sm3_compress(middle,block,1);
    for (unsigned lane=0;lane<4;++lane) {
        for (unsigned w=0;w<8;++w) {
            state[w][lane]=middle[w];
            words[w][lane]=load_be32(value+32+4*w);
        }
        words[8][lane]=1+lane%2;
        words[9][lane]=0x80000000;
        words[15][lane]=1312;
    }
    pqf_sm3_compress4(state,words);
    for (unsigned lane=0;lane<2;++lane)
        for (unsigned w=0;w<8;++w)
            store_be32(result+32*lane+4*w,state[w][lane]);
    memcpy(out,result,sizeof(result));
}

'''
assert text.count("static void prf_prepared") == 1
text = text.replace("static void prf_prepared", helper + "static void prf_prepared")
before = """    } else {
        for (unsigned lane = 0; lane < count; ++lane)
            prf_addr(result[lane], ctx, addr[lane]);"""
after = """    } else if (count == 1) {
        xof160x1(result[0],addr[0],ctx->sk_seed,prefix);
    } else {
        for (unsigned lane = 0; lane < count; ++lane)
            prf_addr(result[lane], ctx, addr[lane]);"""
assert text.count(before) == 1
text = text.replace(before, after)
before = """    } else {
        for (unsigned lane = 0; lane < count; ++lane) {
            uint32_t local_addr[8];"""
after = """    } else if (count == 1) {
        xof160x1(result[0],addr[0],in[0],prefix);
    } else {
        for (unsigned lane = 0; lane < count; ++lane) {
            uint32_t local_addr[8];"""
assert text.count(before) == 1
text = text.replace(before, after)
assert text.count("if (count == 4) seed_prefix(prefix, ctx);") == 2
text = text.replace("if (count == 4) seed_prefix(prefix, ctx);",
                    "if (count == 4 || count == 1) seed_prefix(prefix, ctx);")
headers = R / "vendor/ngcc/sign-03/Implementations/Reference_Implementation/CEDRUSC-512s"
params = headers / "params/params-cedrusc-sm3-512s.h"
lengths = [int(v.strip()) for v in re.search(
    r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}", params.read_text())[1].split(",")]
assert lengths == [32] * 101
text = text.replace("void pqf_sm3_compress(",
                    '_Static_assert(SPX_BOTTOM_TREE_HEIGHT == 9, "Bottom address width");\n'
                    "void pqf_sm3_compress(", 1)
dest = H / "cedrus512s-singleton-draft"
dest.mkdir()
(dest / "cedrusc_batch.c").write_text(text)
(dest / "cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / "cedrusc_batch.c",
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    kernel_sha256=sha(dest / "cedrusc_batch.c"),
    parameter_header=str(params), parameter_header_sha256=sha(params),
    N=64, chains=len(lengths), chain_lengths=lengths,
    effective_chain_lengths=lengths, bottom_tree_height=9,
    changed_scope="Only count one reuses the prepared seed prefix and fixed counter tail; preserve count two/three/four and the installed uniform-chain scheduler.",
    shared_assembly_unchanged=True, descriptor_unchanged=True,
    prerequisite="Independent guarded model/captured leaves; locate and preserve the currently installed FORS result raw evidence; full API/KAT, three-way timing and parent/main gates."))
print("CEDRUS N64 SINGLETON DRAFT COMPILED", flush=True)
