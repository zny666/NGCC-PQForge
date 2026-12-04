#define vdoo_sign pqf_ref_vdoo_sign
#include "../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/vdoo_sign.c"
#undef vdoo_sign
#include "field_bridge.h"

static void substitute(uint8_t *a, uint8_t *b, const uint8_t *y, const uint8_t *t,
                       int eq_start, int oil_start, int oils, int fixed, const sk_t *sk)
{
    uint8_t columns[VDOO_O2][VDOO_M_BYTE];
    uint8_t constant[VDOO_M_BYTE] = {0};
    uint8_t tables[VDOO_N][32];
    uint8_t partial[VDOO_M_BYTE];
    const uint8_t *sources[VDOO_N];
    memset(columns, 0, sizeof(columns));
    for (int i = 0; i < fixed; ++i)
        pqf_table(tables[i], gfv_get_ele(y, i));
    for (int i = 0; i < fixed; ++i) {
        for (int k = 0; k < oils; ++k) {
            size_t idx = (size_t)i * VDOO_N + oil_start + k - i * (i + 1) / 2;
            pqf_vdoo_madd(columns[k], sk->F + idx * VDOO_M_BYTE, tables[i], VDOO_M_BYTE);
        }
        for (int k = i; k < fixed; ++k) {
            size_t idx = (size_t)i * VDOO_N + k - i * (i + 1) / 2;
            sources[k - i] = sk->F + idx * VDOO_M_BYTE;
        }
        memset(partial, 0, sizeof(partial));
        pqf_vdoo_reduce(partial, sources, tables[i], fixed - i, VDOO_M_BYTE);
        pqf_vdoo_madd(constant, partial, tables[i], VDOO_M_BYTE);
    }
    for (int j = 0; j < oils; ++j) {
        for (int k = 0; k < oils; ++k)
            a[j * oils + k] = gfv_get_ele(columns[k], eq_start + j);
        b[j] = gfv_get_ele(t, eq_start + j) ^ gfv_get_ele(constant, eq_start + j);
    }
}

static int eliminate(uint8_t *y, int offset, const uint8_t *a, const uint8_t *b, int n)
{
    uint8_t m[n][n + 1], table[32];
    for (int r = 0; r < n; ++r) {
        memcpy(m[r], a + r * n, n);
        m[r][n] = b[r];
    }
    for (int i = 0; i < n; ++i) {
        /* Preserve reference pivot behavior, including adding ALL later rows. */
        if (!m[i][i])
            for (int j = i + 1; j < n; ++j)
                for (int k = i; k <= n; ++k) m[i][k] ^= m[j][k];
        if (!m[i][i]) return -1;
        pqf_table(table, gfv_inv(m[i][i]));
        pqf_row_scale(m[i] + i, m[i] + i, table, n + 1 - i);
        for (int j = 0; j < n; ++j) {
            if (j == i) continue;
            pqf_table(table, m[j][i]);
            pqf_row_madd(m[j] + i, m[i] + i, table, n + 1 - i);
        }
    }
    for (int i = 0; i < n; ++i) gfv_set_ele(y, offset + i, m[i][n]);
    return 0;
}

static int inverse(uint8_t *y, const sk_t *sk, const uint8_t *t)
{
    uint8_t a1[VDOO_O1 * VDOO_O1], b1[VDOO_O1];
    uint8_t a2[VDOO_O2 * VDOO_O2], b2[VDOO_O2];
    for (int attempt = 0; attempt < 100; ++attempt) {
        memset(y, 0, VDOO_N_BYTE);
        for (int i = 0; i < VDOO_V1; ++i) {
            uint8_t val;
            get_randombytes(&val, 1);
#if VDOO_Q == 16
            val &= 15;
#endif
            gfv_set_ele(y, i, val);
        }
        int ok = 1;
        for (int i = 0; i < VDOO_D && ok; ++i)
            if (solve_diagonal_eq(y, i, t, sk)) ok = 0;
        if (!ok) continue;
        substitute(a1, b1, y, t, VDOO_D, VDOO_V2, VDOO_O1, VDOO_V2, sk);
        if (eliminate(y, VDOO_V2, a1, b1, VDOO_O1)) continue;
        substitute(a2, b2, y, t, VDOO_D + VDOO_O1, VDOO_V3, VDOO_O2, VDOO_V3, sk);
        if (eliminate(y, VDOO_V3, a2, b2, VDOO_O2)) continue;
        return 0;
    }
    return -1;
}

int vdoo_sign(uint8_t *signature, const sk_t *sk, const uint8_t *digest)
{
    uint8_t salt[SALT_BYTES], digest_salt[HASH_LEN + SALT_BYTES];
    uint8_t d[VDOO_M_BYTE], t[VDOO_M_BYTE], y[VDOO_N_BYTE], s[VDOO_N_BYTE];
    for (int attempt = 0; attempt < 100; ++attempt) {
        get_randombytes(salt, SALT_BYTES);
        memcpy(digest_salt, digest, HASH_LEN);
        memcpy(digest_salt + HASH_LEN, salt, SALT_BYTES);
        hash_msg(d, VDOO_M_BYTE, digest_salt, sizeof(digest_salt));
        pqf_matvec(t, sk->invS, d, VDOO_M, VDOO_M, VDOO_M_BYTE);
        if (inverse(y, sk, t)) continue;
        pqf_matvec(s, sk->invT, y, VDOO_N, VDOO_N, VDOO_N_BYTE);
        memcpy(signature, s, VDOO_N_BYTE);
        memcpy(signature + VDOO_N_BYTE, salt, SALT_BYTES);
        return 0;
    }
    return -1;
}
