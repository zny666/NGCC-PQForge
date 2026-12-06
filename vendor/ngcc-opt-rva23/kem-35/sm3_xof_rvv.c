/* RVV SM3 XOF overlay for Scloud+: the portable adapter remains intact; only
 * the per-row seed XOF is replaced. Row messages (seed||row_le32||ct_be32)
 * fit one SM3 block, and counter blocks are independent, so eight consecutive
 * counters compress in parallel (asm/sm3.S, e32 8 lanes, zvbb rotations).
 * Output bytes identical to pseudoXOF_from_counter in ref/sm3_reference.c. */
#define sm3_bounded_xof_seed_row pqf_unused_sm3_seed_row_scalar
#include "hash_sm3_portable.c"
#undef sm3_bounded_xof_seed_row

void pqf_scloud_rvv_sm3_compress8(uint32_t state[8][8],
                                  const uint32_t block[16][8]);

int sm3_bounded_xof_seed_row(uint8_t *out, size_t outlen, const uint8_t *seed,
                             uint32_t row)
{
    static const uint32_t iv[8] = {
        0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
    };
    enum { MSG = scloudplus_seedA_bytes + 4 };
    _Static_assert(MSG + 4 <= 55, "One-block SM3 row expansion");
    _Static_assert(MSG % 4 == 0, "Counter occupies a whole message word");

    uint8_t b[64] = {0};
    memcpy(b, seed, scloudplus_seedA_bytes);
    for (int j = 0; j < 4; j++)
        b[scloudplus_seedA_bytes + j] = (uint8_t)(row >> (8 * j));
    b[MSG + 4] = 0x80;
    const uint32_t bitlen = (uint32_t)((MSG + 4) * 8);
    b[62] = (uint8_t)(bitlen >> 8);
    b[63] = (uint8_t)bitlen;

    uint32_t block[16][8] __attribute__((aligned(32)));
    uint32_t state[8][8] __attribute__((aligned(32)));
    for (int w = 0; w < 16; w++) {
        const uint32_t v = ((uint32_t)b[4 * w] << 24) |
                           ((uint32_t)b[4 * w + 1] << 16) |
                           ((uint32_t)b[4 * w + 2] << 8) | (uint32_t)b[4 * w + 3];
        for (int lane = 0; lane < 8; lane++)
            block[w][lane] = v;
    }
    const int ctword = MSG / 4;

    size_t produced = 0;
    uint32_t ct = 1;
    while (produced < outlen) {
        for (int lane = 0; lane < 8; lane++)
            block[ctword][lane] = ct + (uint32_t)lane;
        for (int w = 0; w < 8; w++)
            for (int lane = 0; lane < 8; lane++)
                state[w][lane] = iv[w];
        pqf_scloud_rvv_sm3_compress8(state, block);
        for (int lane = 0; lane < 8 && produced < outlen; lane++) {
            uint8_t dg[32];
            for (int w = 0; w < 8; w++) {
                dg[4 * w] = (uint8_t)(state[w][lane] >> 24);
                dg[4 * w + 1] = (uint8_t)(state[w][lane] >> 16);
                dg[4 * w + 2] = (uint8_t)(state[w][lane] >> 8);
                dg[4 * w + 3] = (uint8_t)state[w][lane];
            }
            size_t take = outlen - produced;
            if (take > sizeof(dg))
                take = sizeof(dg);
            memcpy(out + produced, dg, take);
            produced += take;
        }
        ct += 8;
    }
    return 0;
}