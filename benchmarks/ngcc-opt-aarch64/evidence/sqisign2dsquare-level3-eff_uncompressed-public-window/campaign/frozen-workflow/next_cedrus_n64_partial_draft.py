"""Refine an installed N64 CEDRUSC kernel's partial groups only."""
import re
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert name == "cedrus512f"
variant = name[6:]
source = R / "vendor/ngcc-opt-aarch64/sign-03/private" / variant / "cedrusc_batch.c"
text = source.read_text()
before = "const uint32_t prefix[8])\n{\n    uint32_t state[8][4], words[16][4];"
after = "const uint32_t prefix[8], unsigned active_count)\n{\n    uint32_t state[8][4], words[16][4];"
assert text.count(before) == 1
text = text.replace(before, after)
text = text.replace("pair < 2", "pair < (active_count+1)/2")
text = text.replace("memcpy(out, result, sizeof(result));",
                    "memcpy(out,result,active_count*SPX_N);")
before = "        xof160x4(result, addr, value, prefix);\n"
after = """        xof160x4(result, addr, value, prefix, 4);
    } else if (count > 1) {
        uint32_t addresses[4][8] = {{0}};
        unsigned char value[4][SPX_N];
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        for (unsigned lane=0;lane<4;++lane)
            memcpy(value[lane],ctx->sk_seed,SPX_N);
        xof160x4(result,addresses,value,prefix,count);
"""
assert text.count(before) == 1
text = text.replace(before, after)
before = "        xof160x4(result, addr, in, prefix);\n"
after = """        xof160x4(result, addr, in, prefix, 4);
    } else if (count > 1) {
        uint32_t addresses[4][8] = {{0}};
        unsigned char value[4][SPX_N] = {{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        memcpy(value,in,count*SPX_N);
        xof160x4(result,addresses,value,prefix,count);
"""
assert text.count(before) == 1
text = text.replace(before, after)
assert text.count("if (count == 4) seed_prefix(prefix, ctx);") == 2
text = text.replace("if (count == 4) seed_prefix(prefix, ctx);",
                    "if (count > 1) seed_prefix(prefix, ctx);")
text = text.replace("partial batches use typed fallback",
                    "partial groups stage inactive lanes locally")
headers = R / "vendor/ngcc/sign-03/Implementations/Reference_Implementation/CEDRUSC-512f"
params = headers / "params/params-cedrusc-sm3-512f.h"
lengths = [int(v.strip()) for v in re.search(
    r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}", params.read_text())[1].split(",")]
height = int(re.search(r"#define SPX_FULL_HEIGHT (\d+)", params.read_text())[1])
layers = int(re.search(r"#define SPX_D (\d+)", params.read_text())[1])
bottom = (height + layers - 1) // layers
assert lengths == [16] + [32] * 101
text = text.replace("void pqf_sm3_compress(",
                    f'_Static_assert(SPX_BOTTOM_TREE_HEIGHT == {bottom}, "Bottom address width");\n'
                    "void pqf_sm3_compress(", 1)
dest = H / (name + "-partial-draft")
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
    effective_chain_lengths=lengths, bottom_tree_height=bottom,
    changed_scope="Preserve the full four-message path; stage counts two/three locally and compute only necessary N64 counter pairs.",
    shared_assembly_unchanged=True, descriptor_unchanged=True,
    prerequisite="Same installed kernel, independent guarded model and captured leaves; full API/KAT, three-way timing, parent/main and prior raw gates."))
print("CEDRUS N64 PARTIAL DRAFT COMPILED", name, flush=True)
