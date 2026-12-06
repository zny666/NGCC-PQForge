"""Draft the fixed N=20 ordinary-SM3 WOTS variant without changing the workspace."""
from next_pair import R,H,sha,save

source=R/"vendor/ngcc-opt-aarch64/sign-03/private/256f/cedrusc_batch.c"
text=source.read_text()
text=text.replace('SPX_N == 32 && SPX_ADDR_BYTES == 32, "CEDRUSC-256 shape"',
                  'SPX_N == 20 && SPX_ADDR_BYTES == 32, "CEDRUSC-160f shape"')
text=text.replace('SPX_WOTS_LEN == 64 && SPX_MAX_WOTS_W == 16',
                  'SPX_WOTS_LEN == 40 && SPX_MAX_WOTS_W == 16')
start=text.index("/* N=32 uses ordinary SM3")
end=text.index("static void prf_prepared")
new=r'''/* Fixed N=20 input: pub_seed (20) || raw address (32) || value (20).
 * Two ordinary-SM3 blocks, no XOF counter. Stage all input before output;
 * the truncated 20-byte digest matches thash/prf exactly. */
static void hash72x4(unsigned char out[4][SPX_N],
                     const uint32_t addr[4][8],
                     const unsigned char value[4][SPX_N],
                     const spx_ctx *ctx)
{
    unsigned char blocks[4][128] = {{0}}, result[4][SPX_N];
    uint32_t state[8][4], words[16][4];
    for (unsigned lane = 0; lane < 4; ++lane) {
        memcpy(blocks[lane], ctx->pub_seed, 20);
        memcpy(blocks[lane]+20, addr[lane], 32);
        memcpy(blocks[lane]+52, value[lane], 20);
        blocks[lane][72] = 0x80;
        store_be32(blocks[lane]+124, 576);
        for (unsigned w = 0; w < 8; ++w)
            state[w][lane] = sm3_iv[w];
    }
    for (unsigned offset = 0; offset < 128; offset += 64) {
        for (unsigned w = 0; w < 16; ++w)
            for (unsigned lane = 0; lane < 4; ++lane)
                words[w][lane] = load_be32(blocks[lane]+offset+4*w);
        pqf_sm3_compress4(state, words);
    }
    for (unsigned lane = 0; lane < 4; ++lane)
        for (unsigned w = 0; w < 5; ++w)
            store_be32(result[lane]+4*w, state[w][lane]);
    memcpy(out, result, sizeof(result));
}

'''
text=text[:start]+new+text[end:]
text=text.replace("hash96x4(","hash72x4(")
assert "hash96" not in text and "SPX_N == 20" in text
out=H/"cedrus160-draft"
out.mkdir(exist_ok=True)
(out/"cedrusc_batch.c").write_text(text)
(out/"cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
save(out/"draft-origin.json",dict(status="DRAFT_NOT_BUILT",source=str(source),source_sha256=sha(source),
    intended_profiles=["CEDRUSC-160f"],changed_scope="N=20 fixed SM3 padding/truncation, 40 chains, accepted scheduler retained",
    prerequisites="Adapt the independent WOTS model and guarded component tests to N=20/40 chains, then full KAT/API/DRNG and three-way timing before promotion."))
print("160F DRAFT",out)
