"""Stage active N48 messages locally and omit unused counter pairs."""
import json
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert name in ("cedrus384s", "alpha384s")
alpha = name.startswith("alpha")
stem = "alpha384s_batch" if alpha else "cedrusc_batch"
source = H / (name + "-prefix-draft") / (stem + ".c")
proof = json.loads((source.parent / "draft-model-verification.json").read_text())
assert proof["status"] == "PASS" and proof["source_sha256"] == sha(source)
origin = json.loads((source.parent / "draft-origin.json").read_text())
text = source.read_text()

if alpha:
    before = "const unsigned char *secret, const uint32_t prefix[8])"
    after = "const unsigned char *secret, const uint32_t prefix[8], unsigned active_count)"
    assert text.count(before) == 1
    text = text.replace(before, after)
    before = "const unsigned char *pub_seed, const uint32_t prefix[8])"
else:
    before = "const spx_ctx *ctx, const uint32_t prefix[8])"
after = before[:-1] + ", unsigned active_count)"
assert text.count(before) == 1
text = text.replace(before, after)

for before in ("for (unsigned pair = 0; pair < 2; ++pair)",
               "for (unsigned pair=0;pair<2;++pair)"):
    text = text.replace(before, "for (unsigned pair = 0; pair < (active_count+1)/2; ++pair)")
for before in ("memcpy(out, result, sizeof(result));", "memcpy(out,result,sizeof(result));"):
    text = text.replace(before, "memcpy(out,result,active_count*SPX_N);")

if alpha:
    before = "    if (count==4) prf80x4(result,addr,secret,prefix);\n"
    after = """    if (count==4) prf80x4(result,addr,secret,prefix,4);
    else if (count>1) {
        uint32_t addresses[4][8] = {{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        prf80x4(result,addresses,secret,prefix,count);
    }
"""
    assert text.count(before) == 1
    text = text.replace(before, after)
    before = "    if (count==4) xof128x4(result,addr,in,pub_seed,prefix);\n"
    after = """    if (count==4) xof128x4(result,addr,in,pub_seed,prefix,4);
    else if (count>1) {
        uint32_t addresses[4][8] = {{0}};
        unsigned char value[4][SPX_N] = {{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        memcpy(value,in,count*SPX_N);
        xof128x4(result,addresses,value,pub_seed,prefix,count);
    }
"""
    assert text.count(before) == 1
    text = text.replace(before, after)
else:
    before = """    if (count == 4) {
        unsigned char value[4][SPX_N];
        for (unsigned lane = 0; lane < 4; ++lane)
            memcpy(value[lane], ctx->sk_seed, SPX_N);
        xof128x4(result, addr, value, ctx, prefix);"""
    after = """    if (count > 1) {
        uint32_t addresses[4][8] = {{0}};
        unsigned char value[4][SPX_N];
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        for (unsigned lane = 0; lane < 4; ++lane)
            memcpy(value[lane], ctx->sk_seed, SPX_N);
        xof128x4(result, addresses, value, ctx, prefix, count);"""
    assert text.count(before) == 1
    text = text.replace(before, after)
    before = """    if (count == 4) {
        xof128x4(result, addr, in, ctx, prefix);"""
    after = """    if (count == 4) {
        xof128x4(result, addr, in, ctx, prefix, 4);
    } else if (count > 1) {
        uint32_t addresses[4][8] = {{0}};
        unsigned char value[4][SPX_N] = {{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        memcpy(value,in,count*SPX_N);
        xof128x4(result, addresses, value, ctx, prefix, count);"""
    assert text.count(before) == 1
    text = text.replace(before, after)

text = text.replace("partial batches use typed fallback",
                    "partial groups stage inactive lanes locally")
dest = H / (name + "-partial-prefix-draft")
dest.mkdir()
(dest / (stem + ".c")).write_text(text)
(dest / (stem + ".h")).write_bytes(source.with_suffix(".h").read_bytes())
headers = R / "vendor/ngcc" / ("sign-04" if alpha else "sign-03") / "Implementations/Reference_Implementation" / (
    ("CEDRUSALPHA-" if alpha else "CEDRUSC-") + "384s")
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (stem + ".c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(origin,
    status="DRAFT_COMPILED_NOT_VERIFIED", source=str(source),
    source_sha256=sha(source), kernel_sha256=sha(dest / (stem + ".c")),
    changed_scope="Two/three active messages use locally staged four-lane SM3; compute only necessary counter pairs and copy only active outputs.",
    prerequisite="Accepted matching prefix kernel with actual-workspace PASS and prior raw preservation; independent guard/alias/leaf proof, full API/KAT, three-way timing and parent/main gates."))
print("N48 S PARTIAL PREFIX DRAFT COMPILED", name, flush=True)
