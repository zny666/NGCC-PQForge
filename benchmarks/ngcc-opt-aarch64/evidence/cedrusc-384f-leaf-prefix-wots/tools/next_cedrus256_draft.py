"""Prepare a bounded 256-bit WOTS batch source for a later isolated trial."""
from pathlib import Path
from next_pair import R, H, sha, save

source=R/"vendor/ngcc-opt-aarch64/sign-03/private/512f"
out=H/"cedrus256-draft"
out.mkdir(exist_ok=True)
text=(source/"cedrusc_batch.c").read_text()
start=text.index('_Static_assert(SPX_N')
end=text.index('static void prf_prepared')
new=r'''_Static_assert(SPX_N == 32 && SPX_ADDR_BYTES == 32, "CEDRUSC-256 shape");
_Static_assert(SPX_WOTS_LEN == 64 && SPX_MAX_WOTS_W == 16, "WOTS shape");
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

/* N=32 uses ordinary SM3 rather than counter-mode XOF. The complete
 * 96-byte input is pub_seed || raw_address || chain_value. Its two
 * blocks have fixed padding, hi=0 and lo=768, exactly as sm3hash. */
static void hash96x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx)
{
    uint32_t state[8][4], words[16][4];
    unsigned char result[4][SPX_N];
    for (unsigned w = 0; w < 8; ++w)
        for (unsigned lane = 0; lane < 4; ++lane) {
            state[w][lane] = sm3_iv[w];
            words[w][lane] = load_be32(ctx->pub_seed + 4*w);
            words[w+8][lane] = load_be32((const unsigned char *)addr[lane] + 4*w);
        }
    pqf_sm3_compress4(state, words);
    memset(words, 0, sizeof(words));
    for (unsigned lane = 0; lane < 4; ++lane) {
        for (unsigned w = 0; w < 8; ++w)
            words[w][lane] = load_be32(value[lane] + 4*w);
        words[8][lane] = 0x80000000;
        words[15][lane] = 768;
    }
    pqf_sm3_compress4(state, words);
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned w = 0; w < 8; ++w)
            store_be32(result[lane] + 4*w, state[w][lane]);
    memcpy(out, result, sizeof(result));
}

'''
text=text[:start]+new+text[end:]
text=text.replace("const uint32_t prefix[8])","const uint32_t unused_prefix[8])")
# Keep the accepted leaf scheduler and typed scalar partial-lane path intact.
text=text.replace("    unsigned char result[4][SPX_N];\n    if (count == 4)", "    (void)unused_prefix;\n    unsigned char result[4][SPX_N];\n    if (count == 4)")
text=text.replace("xof160x4(result, addr, value, prefix);","hash96x4(result, addr, value, ctx);")
text=text.replace("xof160x4(result, addr, in, prefix);","hash96x4(result, addr, in, ctx);")
text=text.replace("uint32_t prefix[8];","uint32_t prefix[8] = {0};")
text=text.replace("    if (count == 4) seed_prefix(prefix, ctx);\n","")
text=text.replace("    seed_prefix(prefix, ctx);\n","")
assert "xof160" not in text and "seed_prefix" not in text
(out/"cedrusc_batch.c").write_text(text)
(out/"cedrusc_batch.h").write_bytes((source/"cedrusc_batch.h").read_bytes())
save(out/"draft-origin.json",dict(status="DRAFT_NOT_BUILT",scheduler_origin=str(source),
    scheduler_sha256=sha(source/"cedrusc_batch.c"),
    changed_scope="N=32 ordinary SM3 four-message kernel; original scheduler retained",
    intended_profiles=["CEDRUSC-256f"],
    deferred_profile="CEDRUSC-256s has 42 chains and max W=64; adapt its dimensions and model separately.",
    required_validation="Independent SM3 model, full WOTS endpoints/signature/address parity, partial-lane guards and aliasing, full API/DRNG/KAT, three-way formal timing, compiler closure and actual workspace rebuild"))
print("DRAFT PREPARED",out)
