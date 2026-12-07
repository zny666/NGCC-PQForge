#define generate_M_invM pqf_ref_generate_M_invM
#define generate_private_key pqf_ref_generate_private_key
#define generate_keypair pqf_ref_generate_keypair
#include "../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/vdoo_keypair.c"
#undef generate_keypair
#undef generate_M_invM
#undef generate_private_key
#include "field_bridge.h"
#include "triangular_keygen.inc"

static void apply_s_tiled(uint8_t *p, const uint8_t *ft, const uint8_t *s)
{
    /* Reference key generation already owns static, non-reentrant scratch.
     * Cache S maps, not a converted copy of the full coefficient map. */
    static uint8_t tables[VDOO_M][VDOO_M][32];
#if VDOO_Q == 256
    enum { TILE = 256 };
#else
    enum { TILE = 64 };
#endif
    uint8_t panel[VDOO_M][TILE], result[TILE];
#if VDOO_Q == 256
    uint8_t results[4][TILE];
#endif
    const uint8_t *sources[VDOO_M];
    for (unsigned r = 0; r < VDOO_M; ++r)
        for (unsigned c = 0; c < VDOO_M; ++c) {
#if VDOO_Q == 256
            /* Cache tables in the four-output reduction's native order.
             * Remaining rows keep the single-output table order. */
            size_t index = r < (VDOO_M / 4) * 4 ?
                (size_t)(r / 4) * VDOO_M * 4 + c * 4 + r % 4 :
                (size_t)r * VDOO_M + c;
            pqf_table(&tables[0][0][0] + index * 32,
                      gfv_get_ele(s + c * VDOO_M_BYTE, r));
#else
            pqf_table(tables[r][c], gfv_get_ele(s + c * VDOO_M_BYTE, r));
#endif
        }
    memset(p, 0, PK_BYTES);
    for (size_t base = 0; base < SUM_K(VDOO_N); base += TILE) {
        size_t count = SUM_K(VDOO_N) - base;
        if (count > TILE) count = TILE;
        for (unsigned c = 0; c < VDOO_M; ++c) {
            sources[c] = panel[c];
            for (size_t k = 0; k < count; ++k)
                panel[c][k] = gfv_get_ele(ft + (base + k) * VDOO_M_BYTE, c);
        }
        unsigned first = 0;
#if VDOO_Q == 256
        for (; first + 4 <= VDOO_M; first += 4) {
            uint8_t *out[4];
            size_t bulk = count & ~(size_t)31;
            for (unsigned lane = 0; lane < 4; ++lane) {
                memset(results[lane], 0, count);
                out[lane] = results[lane];
            }
            pqf_vdoo_reduce4(out, sources, &tables[first][0][0], VDOO_M, bulk);
            for (unsigned lane = 0; lane < 4; ++lane) {
                if (bulk != count) {
                    const uint8_t *tail[VDOO_M];
                    uint8_t single[VDOO_M][32];
                    for (unsigned c = 0; c < VDOO_M; ++c) {
                        tail[c] = panel[c] + bulk;
                        memcpy(single[c], &tables[first][0][0] + ((size_t)c * 4 + lane) * 32, 32);
                    }
                    pqf_vdoo_reduce(results[lane] + bulk, tail, &single[0][0],
                                    VDOO_M, count - bulk);
                }
                for (size_t k = 0; k < count; ++k)
                    gfv_set_ele(p + (base + k) * VDOO_M_BYTE, first + lane, results[lane][k]);
            }
        }
#endif
        for (unsigned r = first; r < VDOO_M; ++r) {
            memset(result, 0, count);
            pqf_vdoo_reduce(result, sources, &tables[r][0][0], VDOO_M, count);
            for (size_t k = 0; k < count; ++k)
                gfv_set_ele(p + (base + k) * VDOO_M_BYTE, r, result[k]);
        }
    }
    memset(tables, 0, sizeof(tables));
    memset(panel, 0, sizeof(panel));
    memset(result, 0, sizeof(result));
#if VDOO_Q == 256
    memset(results, 0, sizeof(results));
#endif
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
