"""Prepare an isolated N48 counter-XOF batch; retain accepted WOTS scheduling."""
import re
from next_pair import H,R,run,save,sha

source=R/"vendor/ngcc-opt-aarch64/sign-03/private/512f/cedrusc_batch.c"
headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation/CEDRUSC-384f"
params=headers/"params/params-cedrusc-sm3-384f.h"
lengths=[int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",params.read_text())[1].split(",")]
assert lengths==[32]*76
dest=H/"cedrus384f-draft"
dest.mkdir()
text=source.read_text()
begin=text.index("_Static_assert(SPX_N")
end=text.index("static void prf_prepared")
kernel=r'''_Static_assert(SPX_N == 48 && SPX_ADDR_BYTES == 32, "CEDRUSC-384f shape");
_Static_assert(SPX_WOTS_LEN == 76 && SPX_MAX_WOTS_W == 32, "WOTS shape");
_Static_assert(sizeof(unsigned int) == sizeof(uint32_t), "SM3 word ABI");

void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

static const uint32_t sm3_iv[8] = {
    0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
    0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
};

static uint32_t load_be32(const unsigned char *p)
{
    return (uint32_t)p[0] << 24 | (uint32_t)p[1] << 16 |
           (uint32_t)p[2] << 8 | p[3];
}

static void store_be32(unsigned char *p, uint32_t x)
{
    for (unsigned b = 0; b < 4; ++b)
        p[b] = (unsigned char)(x >> (24 - 8 * b));
}

/* pub_seed (48) || address (32) || value (48) spans exactly two blocks.
 * Compute distinct message states once, then fork counter 1 and 2. Their
 * final block holds counter || padding || length=1056. Keep 32+16 bytes.
 * All inputs are staged before output, including cross-lane aliases. */
static void xof128x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx)
{
    uint32_t state[8][4], words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 8; ++w)
            state[w][lane] = sm3_iv[w];
        for (unsigned w = 0; w < 12; ++w)
            words[w][lane] = load_be32(ctx->pub_seed + 4*w);
        for (unsigned w = 0; w < 4; ++w)
            words[12+w][lane] = load_be32((const unsigned char *)addr[lane] + 4*w);
    }
    pqf_sm3_compress4(state, words);
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 4; ++w)
            words[w][lane] = load_be32((const unsigned char *)addr[lane] + 16 + 4*w);
        for (unsigned w = 0; w < 12; ++w)
            words[4+w][lane] = load_be32(value[lane] + 4*w);
    }
    pqf_sm3_compress4(state, words);
    for (unsigned pair = 0; pair < 2; ++pair) {
        uint32_t tails[8][4], padding[16][4] = {{0}};
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned message = 2*pair + lane/2;
            for (unsigned w = 0; w < 8; ++w)
                tails[w][lane] = state[w][message];
            padding[0][lane] = 1 + lane%2;
            padding[1][lane] = 0x80000000;
            padding[15][lane] = 1056;
        }
        pqf_sm3_compress4(tails, padding);
        for (unsigned lane = 0; lane < 4; ++lane) {
            unsigned message = 2*pair + lane/2;
            unsigned count = lane%2 ? 4 : 8;
            for (unsigned w = 0; w < count; ++w)
                store_be32(result[message] + 32*(lane%2) + 4*w, tails[w][lane]);
        }
    }
    memcpy(out, result, sizeof(result));
}

'''
text=text[:begin]+kernel+text[end:]
text=text.replace("const uint32_t prefix[8])","const uint32_t unused_prefix[8])")
text=text.replace("    unsigned char result[4][SPX_N];\n    if (count == 4)",
                  "    (void)unused_prefix;\n    unsigned char result[4][SPX_N];\n    if (count == 4)")
text=text.replace("xof160x4(result, addr, value, prefix);","xof128x4(result, addr, value, ctx);")
text=text.replace("xof160x4(result, addr, in, prefix);","xof128x4(result, addr, in, ctx);")
text=text.replace("uint32_t prefix[8];","uint32_t prefix[8] = {0};")
text=text.replace("    if (count == 4) seed_prefix(prefix, ctx);\n","")
text=text.replace("    seed_prefix(prefix, ctx);\n","")
assert "seed_prefix" not in text and "xof160" not in text
(dest/"cedrusc_batch.c").write_text(text)
(dest/"cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
run(dest,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
    "-I"+str(headers),"-I"+str(dest),"-c",dest/"cedrusc_batch.c","-o",dest/"kernel.o"])
save(dest/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source),source_sha256=sha(source),kernel_sha256=sha(dest/"cedrusc_batch.c"),
    parameter_header=str(params),parameter_header_sha256=sha(params),N=48,
    chains=76,chain_lengths=lengths,shared_assembly_unchanged=True,
    scope="Fixed two-block message XOF with 1/2 counter fork and 48-byte truncation; accepted leaf scheduler and typed scalar partial batches.",
    prerequisite="Independent integer XOF and guarded draft proof; full API, generated KAT, three-way timing, ordinary parent and actual-workspace checks before publication."))
print("CEDRUS384F DRAFT COMPILED",flush=True)
