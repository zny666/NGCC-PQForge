"""Prepare N64 Alpha seed-prefix batching with parameter-bound scheduling."""
import json
import re
import sys
from next_pair import H, R, run, save, sha

name = sys.argv[1]
assert name in ("alpha512f", "alpha512s")
variant = name[5:]
parameter = "CEDRUSALPHA-" + variant
headers = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation" / parameter
params = headers / "params" / ("params-cedrusa-sm3-" + variant + ".h")
lengths = [int(v.strip()) for v in re.search(
    r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}", params.read_text())[1].split(",")]
chains = int(re.search(r"#define SPX_WOTS_LEN (\d+)", params.read_text())[1])
maximum = int(re.search(r"#define SPX_MAX_WOTS_W (\d+)", params.read_text())[1])
height = int(re.search(r"#define SPX_FULL_HEIGHT (\d+)", params.read_text())[1])
layers = int(re.search(r"#define SPX_D (\d+)", params.read_text())[1])
bottom = (height + layers - 1) // layers
assert (chains, maximum) == ((109, 28) if variant == "512f" else (101, 36))
assert len(lengths) == chains and max(lengths) == maximum
source = H / "alpha384s-prefix-draft/alpha384s_batch.c"
proof = json.loads((source.parent / "draft-model-verification.json").read_text())
assert proof["status"] == "PASS" and proof["source_sha256"] == sha(source)
text = source.read_text()
begin = text.index("/* key[48]")
end = text.index("static void prf_prepared", begin)
cedrus = R / "vendor/ngcc-opt-aarch64/sign-03/private/512f/cedrusc_batch.c"
existing = cedrus.read_text()
xof_begin = existing.index("static void xof160x4")
xof_end = existing.index("static void prf_prepared", xof_begin)
xof = existing[xof_begin:xof_end]
old = "const uint32_t prefix[8])"
assert xof.count(old) == 1
xof = xof.replace(old, "const unsigned char *pub_seed, const uint32_t prefix[8], unsigned active_count)")
xof = xof.replace("    uint32_t state[8][4], words[16][4];", """    uint32_t local_prefix[8];
    if (!prefix) {
        seed_prefix(local_prefix,pub_seed);
        prefix=local_prefix;
    }
    uint32_t state[8][4], words[16][4];""")
xof = xof.replace("pair < 2", "pair < (active_count+1)/2")
xof = xof.replace("memcpy(out, result, sizeof(result));",
                  "memcpy(out,result,active_count*SPX_N);")
prf = r'''
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
static void seed_prefix(uint32_t prefix[8], const unsigned char *seed)
{
    memcpy(prefix,sm3_iv,sizeof(sm3_iv));
    pqf_sm3_compress(prefix,seed,1);
}

/* The first full block is the shared 64-byte seed. Each counter tail
 * consists of the complete address, counter, padding and length 800. */
static void prf96x4(unsigned char out[4][SPX_N],
                    const uint32_t addr[4][8], const unsigned char *secret,
                    const uint32_t prefix[8], unsigned active_count)
{
    uint32_t local_prefix[8];
    unsigned char result[4][SPX_N];
    if (!prefix) {
        seed_prefix(local_prefix,secret);
        prefix=local_prefix;
    }
    for (unsigned pair=0;pair<(active_count+1)/2;++pair) {
        uint32_t state[8][4],words[16][4]={{0}};
        for (unsigned lane=0;lane<4;++lane) {
            unsigned message=2*pair+lane/2;
            for (unsigned w=0;w<8;++w) {
                state[w][lane]=prefix[w];
                words[w][lane]=load_be32((const unsigned char *)addr[message]+4*w);
            }
            words[8][lane]=1+lane%2;
            words[9][lane]=0x80000000;
            words[15][lane]=800;
        }
        pqf_sm3_compress4(state,words);
        for (unsigned lane=0;lane<4;++lane) {
            unsigned message=2*pair+lane/2;
            for (unsigned w=0;w<8;++w)
                store_be32(result[message]+32*(lane%2)+4*w,state[w][lane]);
        }
    }
    memcpy(out,result,active_count*SPX_N);
}

/* After the seed prefix, the distinct full block holds address32/value32.
 * Counter tails hold the remaining value32 and encode length 1312. */
'''
text = text[:begin] + prf + xof + text[end:]
before = "    if (count==4) prf80x4(result,addr,secret,prefix);\n"
after = """    if (count==4) prf96x4(result,addr,secret,prefix,4);
    else if (count>1) {
        uint32_t addresses[4][8]={{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        prf96x4(result,addresses,secret,prefix,count);
    }
"""
assert text.count(before) == 1
text = text.replace(before, after)
before = "    if (count==4) xof128x4(result,addr,in,pub_seed,prefix);\n"
after = """    if (count==4) xof160x4(result,addr,in,pub_seed,prefix,4);
    else if (count>1) {
        uint32_t addresses[4][8]={{0}};
        unsigned char value[4][SPX_N]={{0}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        memcpy(value,in,count*SPX_N);
        xof160x4(result,addresses,value,pub_seed,prefix,count);
    }
"""
assert text.count(before) == 1
text = text.replace(before, after)
begin = text.index("/* The first 16 address bytes")
end = text.index("static void leaf_core", begin)
text = text[:begin] + r'''/* This seed-only prefix is independent of every address byte. */
static void leaf_prefix(uint32_t prefix[8], const unsigned char *seed,
                         const uint32_t addr[8])
{
    (void)addr;
    seed_prefix(prefix,seed);
}

''' + text[end:]
text = text.replace("alpha384s", name).replace("Alpha384s", "Alpha" + variant)
text = text.replace("ALPHA384_TEST_HOOKS", "ALPHA512_TEST_HOOKS")
text = text.replace("SPX_N == 48", "SPX_N == 64")
text = text.replace("SPX_WOTS_LEN == 88 && SPX_MAX_WOTS_W == 22",
                    f"SPX_WOTS_LEN == {chains} && SPX_MAX_WOTS_W == {maximum}")
text = text.replace('void pqf_sm3_compress4(',
                    f'_Static_assert(SPX_BOTTOM_TREE_HEIGHT == {bottom}, "Bottom address width");\n'
                    'void pqf_sm3_compress4(', 1)
text = text.replace("partial batches use typed fallback",
                    "partial groups stage inactive lanes locally")
dest = H / (name + "-draft")
dest.mkdir()
(dest / (name + "_batch.c")).write_text(text)
(dest / (name + "_batch.h")).write_text(
    source.with_suffix(".h").read_text().replace("alpha384s", name).replace(
        "ALPHA384S", name.upper()))
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (name + "_batch.c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    xof_source=str(cedrus), xof_source_sha256=sha(cedrus),
    kernel_sha256=sha(dest / (name + "_batch.c")),
    parameter_header=str(params), parameter_header_sha256=sha(params),
    N=64, chains=chains, chain_lengths=lengths,
    effective_chain_lengths=lengths[::-1], bottom_tree_height=bottom,
    shared_assembly_unchanged=True,
    scope="Cache complete seed64 prefix per leaf; batch distinct address/value blocks, paired counters and partial active groups.",
    prerequisite="Independent guarded model and captured leaves; full API/KAT, three-way timing, parent/main and prior raw gates."))
print("ALPHA N64 DRAFT COMPILED", name, flush=True)
