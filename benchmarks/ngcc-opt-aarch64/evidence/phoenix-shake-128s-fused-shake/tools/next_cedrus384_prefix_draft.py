"""Precompute the unchanged pub48/address16 prefix once per N48 WOTS leaf."""
import json
from next_pair import H,R,run,save,sha

source=H/"cedrus384f-draft/cedrusc_batch.c"
proof=json.loads((source.parent/"draft-model-verification.json").read_text())
assert proof["status"]=="PASS" and proof["source_sha256"]==sha(source)
headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation/CEDRUSC-384f"
offsets=headers/"sm3_offsets.h"
text=source.read_text()
signature="""                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx)
{"""
replacement="""                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx, const uint32_t prefix[8])
{"""
assert text.count(signature)==1
text=text.replace(signature,replacement)
begin=text.index("    for (unsigned lane = 0; lane < 4; ++lane) {",text.index("static void xof128x4"))
end=text.index("    for (unsigned lane = 0; lane < 4; ++lane) {",text.index("    pqf_sm3_compress4(state, words);",begin))
old=text[begin:end]
text=text[:begin]+"""    if (prefix) {
        for (unsigned w = 0; w < 8; ++w)
            for (unsigned lane = 0; lane < 4; ++lane)
                state[w][lane] = prefix[w];
    } else {
"""+old+"""    }
"""+text[end:]
text=text.replace("const uint32_t unused_prefix[8])","const uint32_t prefix[8])")
text=text.replace("    (void)unused_prefix;\n","")
text=text.replace("xof128x4(result, addr, value, ctx);","xof128x4(result, addr, value, ctx, prefix);")
text=text.replace("xof128x4(result, addr, in, ctx);","xof128x4(result, addr, in, ctx, prefix);")
prf="""    uint32_t prefix[8] = {0};
    if (count == 0) return;
    prf_prepared(out, ctx, addr, count, prefix);"""
assert text.count(prf)==1
text=text.replace(prf,"""    if (count == 0) return;
    prf_prepared(out, ctx, addr, count, NULL);""")
thash="""    uint32_t prefix[8] = {0};
    if (count == 0) return;
    thash_prepared(out, in, ctx, addr, count, prefix);"""
assert text.count(thash)==1
text=text.replace(thash,"""    if (count == 0) return;
    thash_prepared(out, in, ctx, addr, count, NULL);""")
prefix=r'''/* Chain, hash, keypair and type changes only touch bytes >= 19.
 * Layer and tree (address bytes 0..15) remain identical within a leaf. */
_Static_assert(SPX_OFFSET_TYPE >= 16 && SPX_OFFSET_KP_ADDR1 >= 16 &&
               SPX_OFFSET_KP_ADDR2 >= 16 && SPX_OFFSET_CHAIN_ADDR >= 16 &&
               SPX_OFFSET_HASH_ADDR >= 16, "Invariant address prefix");
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
static void leaf_prefix(uint32_t prefix[8], const spx_ctx *ctx,
                         const uint32_t addr[8])
{
    unsigned char block[64];
    memcpy(block,ctx->pub_seed,48);
    memcpy(block+48,addr,16);
    memcpy(prefix,sm3_iv,sizeof(sm3_iv));
    pqf_sm3_compress(prefix,block,1);
}

'''
text=text.replace("static void leaf_core",prefix+"static void leaf_core")
needle="    set_keypair_addr(info->pk_addr, leaf_idx);\n"
assert text.count(needle)==1
text=text.replace(needle,needle+"    leaf_prefix(prefix, ctx, info->leaf_addr);\n")
dest=H/"cedrus384f-prefix-draft"
dest.mkdir()
(dest/"cedrusc_batch.c").write_text(text)
(dest/"cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
run(dest,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
    "-I"+str(headers),"-I"+str(dest),"-c",dest/"cedrusc_batch.c","-o",dest/"kernel.o"])
save(dest/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source),source_sha256=sha(source),kernel_sha256=sha(dest/"cedrusc_batch.c"),
    offset_header_sha256=sha(offsets),descriptor_unchanged=True,shared_assembly_unchanged=True,
    changed_scope="Precompute only the leaf's invariant pub48/address16 block; public batches retain per-lane independent raw address prefixes.",
    prerequisite="Original r41 main-workspace PASS and raw preservation, same accepted source, draft proof, full API/KAT/timing/parent/main gates."))
print("CEDRUS384F PREFIX DRAFT COMPILED",flush=True)
