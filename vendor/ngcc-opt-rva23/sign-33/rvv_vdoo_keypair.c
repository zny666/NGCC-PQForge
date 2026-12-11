/* VDOO public key: tiled S-application.
 *
 * The reference apply_S_to_FT is a triple loop over monomials x rows x cols
 * doing one secret-indexed multiply per element: SUM_K(N)*M*M scalar Karatsuba
 * circuits (46M for vdoo_128, 407M for vdoo_256, 3.8G for vdoo_512), which is
 * 73-98% of the whole keygen+sign+verify flow.
 *
 * P[k][row] = XOR_col S[col][row] * FT[k][col]. Transposing a tile of monomials
 * into panel[col][j] makes the monomial dimension contiguous, so each (row,col)
 * becomes one vector madd over the whole tile instead of one scalar circuit per
 * monomial. Vectorising over rows instead (S is already row-major in `row`) was
 * measured slower: the tile is 128 monomials wide but only M=70/95/195 rows, so
 * the panel form issues fewer, fuller vector iterations.
 *
 * Everything else - private key generation, T-application, scratch ownership and
 * the order/extent of every memset - is the reference's, included verbatim below
 * with the replaced entry points renamed.
 */
#define generate_keypair pqf_ref_generate_keypair
#define generate_public_key pqf_ref_generate_public_key
#define apply_S_to_FT pqf_ref_apply_S_to_FT
#include "vdoo_keypair.c"
#undef generate_keypair
#undef generate_public_key
#undef apply_S_to_FT

#include "vdoo_rvv.h"

#if VDOO_Q == 16
#define PQF_ROW_MADD pqf_gf16v_madd_u8_rvv
#else
#define PQF_ROW_MADD pqf_gf256v_madd_rvv
#endif

/* 128 bytes fills one LMUL=4 vector group at VLEN=256 and keeps the panel
 * inside L1 for every parameter (M is 70/95/195). */
#define PQF_TILE 128

static void pqf_apply_S_tiled(unsigned char *P, const unsigned char *FT, const unsigned char *S)
{
    static uint8_t panel[VDOO_M][PQF_TILE];
    static uint8_t result[PQF_TILE];
    const int nb_monoms = SUM_K(VDOO_N);

    memset(P, 0, PK_BYTES);
    for (int base = 0; base < nb_monoms; base += PQF_TILE) {
        int count = nb_monoms - base;
        if (count > PQF_TILE) count = PQF_TILE;

        for (int col = 0; col < VDOO_M; col++)
            for (int j = 0; j < count; j++)
                panel[col][j] = gfv_get_ele(FT + (size_t)(base + j) * VDOO_M_BYTE, col);
        for (int row = 0; row < VDOO_M; row++) {
            memset(result, 0, count);
            for (int col = 0; col < VDOO_M; col++)
                PQF_ROW_MADD(result, panel[col],
                             gfv_get_ele(S + (size_t)col * VDOO_M_BYTE, row), count);
            for (int j = 0; j < count; j++)
                gfv_set_ele(P + (size_t)(base + j) * VDOO_M_BYTE, row, result[j]);
        }
    }
    memset(panel, 0, sizeof(panel));
    memset(result, 0, sizeof(result));
}

int generate_keypair(pk_t *pk, sk_t *sk, const unsigned char *sk_seed)
{
    if (!pk || !sk || !sk_seed)
        return -1;

    unsigned char S[VDOO_M_BYTE * VDOO_M];
    unsigned char T[VDOO_N_BYTE * VDOO_N];
    static unsigned char FT[PK_BYTES];

    generate_private_key(sk, sk_seed, S, T);
    apply_T_to_F(FT, sk->F, T);
    pqf_apply_S_tiled(pk->pk, FT, S);

    memset(FT, 0, PK_BYTES);
    memset(S, 0, VDOO_M_BYTE * VDOO_M);
    memset(T, 0, VDOO_N_BYTE * VDOO_N);
    return 0;
}
