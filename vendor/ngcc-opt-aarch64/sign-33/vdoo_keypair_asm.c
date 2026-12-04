#define generate_keypair pqf_ref_generate_keypair
#include "../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/vdoo_keypair.c"
#undef generate_keypair
#include "field_bridge.h"

static void apply_s_tiled(uint8_t *p, const uint8_t *ft, const uint8_t *s)
{
    /* Reference key generation already owns static, non-reentrant scratch.
     * Cache S maps, not a converted copy of the full coefficient map. */
    static uint8_t tables[VDOO_M][VDOO_M][32];
    uint8_t panel[VDOO_M][64], result[64];
    const uint8_t *sources[VDOO_M];
    for (unsigned r = 0; r < VDOO_M; ++r)
        for (unsigned c = 0; c < VDOO_M; ++c)
            pqf_table(tables[r][c], gfv_get_ele(s + c * VDOO_M_BYTE, r));
    memset(p, 0, PK_BYTES);
    for (size_t base = 0; base < SUM_K(VDOO_N); base += 64) {
        size_t count = SUM_K(VDOO_N) - base;
        if (count > 64) count = 64;
        for (unsigned c = 0; c < VDOO_M; ++c) {
            sources[c] = panel[c];
            for (size_t k = 0; k < count; ++k)
                panel[c][k] = gfv_get_ele(ft + (base + k) * VDOO_M_BYTE, c);
        }
        for (unsigned r = 0; r < VDOO_M; ++r) {
            memset(result, 0, count);
            pqf_vdoo_reduce(result, sources, &tables[r][0][0], VDOO_M, count);
            for (size_t k = 0; k < count; ++k)
                gfv_set_ele(p + (base + k) * VDOO_M_BYTE, r, result[k]);
        }
    }
    memset(tables, 0, sizeof(tables));
    memset(panel, 0, sizeof(panel));
    memset(result, 0, sizeof(result));
}

int generate_keypair(pk_t *pk, sk_t *sk, const unsigned char *seed)
{
    if (!pk || !sk || !seed) return -1;
    unsigned char S[VDOO_M_BYTE * VDOO_M];
    unsigned char T[VDOO_N_BYTE * VDOO_N];
    /* Retain reference static scratch ownership and byte clearing. */
    static unsigned char FT[PK_BYTES];
    generate_private_key(sk, seed, S, T);
    apply_T_to_F(FT, sk->F, T);
    apply_s_tiled(pk->pk, FT, S);
    memset(FT, 0, PK_BYTES);
    memset(S, 0, sizeof(S));
    memset(T, 0, sizeof(T));
    return 0;
}
