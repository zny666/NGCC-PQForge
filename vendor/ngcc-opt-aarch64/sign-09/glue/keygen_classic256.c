/* SPDX-License-Identifier: MIT */
#define sig_keygen sig_keygen_predecessor
#include "../../../ngcc/sign-09/Implementations/Digital_Signature-DOVE-x86-reference_implementation/API_PKC/Implementations/Reference_Implementation/DOVE_classic_ref/SIG_AlgorithmInstance.c"
#undef sig_keygen
#if DOVE_PARAM_SET == DOVE256
#include "keygen_pi3.inc"
#endif
/* Reuse the Pi2 bytes already serialized in the public key. */
int sig_keygen(
	unsigned char *pk, unsigned long long *pk_len_bytes,
	unsigned char *sk, unsigned long long *sk_len_bytes)
{
    uint8_t seed_sk[DOVE_SK_SEED_BYTES];
    get_random_number(&drng_algorithm, seed_sk, (unsigned long long)DOVE_SK_SEED_BYTES*8 );
    uint8_t seed_pk[DOVE_PK_SEED_BYTES];
    gf256_matrix_t *T = matrix_create(DOVE_V, DOVE_O);
    if (!T) return -1;
    derive_seedpk_T(seed_pk, T, seed_sk);



        // sign_fprintstr(stdout, "seed_sk = ", seed_sk, DOVE_SK_SEED_BYTES);
        // sign_fprintstr(stdout, "seed_pk = ", seed_pk, DOVE_PK_SEED_BYTES);

    gf256_matrix_t *Ak[DOVE_L];
    gf256_matrix_t *Bk[DOVE_L]; // O×V
    gf256_matrix_t *Ck[DOVE_L]; // V×O
    gf256_matrix_t *Tt = matrix_create(DOVE_O, DOVE_V);
    matrix_transpose(Tt, T);

    for (int k = 0; k < DOVE_L; k++) {
        Ak[k] = matrix_create(DOVE_V, DOVE_V);
        generate_Ak(Ak[k], seed_pk, k);
        Bk[k] = matrix_create(DOVE_O, DOVE_V);
        matrix_mul(Bk[k], Tt, Ak[k]);
        Ck[k] = matrix_create(DOVE_V, DOVE_O);
        matrix_mul(Ck[k], Ak[k], T);
    }

    // ============= 组装公钥 pk = (seed_pk | L*Ak | M*Pi2 | M*Pi3) =============
    uint8_t *pk_ptr = pk;
    memcpy(pk_ptr, seed_pk, DOVE_PK_SEED_BYTES);
    pk_ptr += DOVE_PK_SEED_BYTES;

    // 写 L 个 Ak（上三角紧凑）
    for (int k = 0; k < DOVE_L; k++) {
        matrix_dump_upper(Ak[k], pk_ptr);
        pk_ptr += AK_COMPACT_BYTES;
    }

    // 中转缓冲，用于计算 Pi3
    gf256_matrix_t *Pi2 = matrix_create(DOVE_V, DOVE_O);
    gf256_matrix_t *tmp1 = matrix_create(DOVE_O, DOVE_O);
    gf256_matrix_t *tmp2 = matrix_create(DOVE_O, DOVE_O);
    gf256_matrix_t *Pi3 = matrix_create(DOVE_O, DOVE_O);
#if DOVE_PARAM_SET == DOVE256
    uint8x16_t *tt_tables=malloc(DOVE_PI3_TABLE_VECTORS*sizeof(uint8x16_t));
    uint8x16_t *bk_tables=malloc(DOVE_PI3_TABLE_VECTORS*sizeof(uint8x16_t));
    int cached_k1=-1;
    if (tt_tables && bk_tables) dove_pi3_prepare(tt_tables,Tt);
#endif

    // 写 M 个 Pi2
    for (int i = 0; i < DOVE_M; i++) {
        generate_Pi2(Pi2, seed_pk, i);
        matrix_dump(Pi2, pk_ptr);
        pk_ptr += DOVE_V * DOVE_O;
    }

    // 写 M 个 Pi3（上三角）
    for (int i = 0; i < DOVE_M; i++) {
        matrix_fill(Pi2, pk + PK_PI2_OFFSET + (size_t)i * DOVE_V * DOVE_O);

        int k1 = i / DOVE_L;
        int k2 = i % DOVE_L;

#if DOVE_PARAM_SET == DOVE256
        if (tt_tables && bk_tables) {
            if (cached_k1 != k1) {
                dove_pi3_prepare(bk_tables,Bk[k1]);
                cached_k1=k1;
            }
            dove_pi3_pair(Pi3,bk_tables,Ck[k2],tt_tables,Pi2);
        } else
#endif
        {
            matrix_mul(tmp1, Bk[k1], Ck[k2]);
            matrix_mul(tmp2, Tt, Pi2);
            matrix_add(Pi3, tmp1, tmp2);
        }
        matrix_upper(Pi3);
        matrix_dump_upper(Pi3, pk_ptr);
        pk_ptr += UPPER_SIZE(DOVE_O);
    }

    // ============= 组装私钥 sk = (seed_sk | seed_pk | T | L*Ak | L*Bk | L*Ck | M*Pi2) =============
    uint8_t *sk_ptr = sk;
    memcpy(sk_ptr, seed_sk, DOVE_SK_SEED_BYTES);
    sk_ptr += DOVE_SK_SEED_BYTES;
    memcpy(sk_ptr, seed_pk, DOVE_PK_SEED_BYTES);
    sk_ptr += DOVE_PK_SEED_BYTES;
    matrix_dump(T, sk_ptr);
    sk_ptr += DOVE_V * DOVE_O;

    // 写 L 个 Ak（上三角紧凑）
    for (int k = 0; k < DOVE_L; k++) {
        matrix_dump_upper(Ak[k], sk_ptr);
        sk_ptr += AK_COMPACT_BYTES;
    }
    // 写 L 个 Bk
    for (int k = 0; k < DOVE_L; k++) {
        matrix_dump(Bk[k], sk_ptr);
        sk_ptr += DOVE_O * DOVE_V;
    }
    // 写 L 个 Ck
    for (int k = 0; k < DOVE_L; k++) {
        matrix_dump(Ck[k], sk_ptr);
        sk_ptr += DOVE_V * DOVE_O;
    }
    // 写 M 个 Pi2
    for (int i = 0; i < DOVE_M; i++) {
        matrix_fill(Pi2, pk + PK_PI2_OFFSET + (size_t)i * DOVE_V * DOVE_O);
        matrix_dump(Pi2, sk_ptr);
        sk_ptr += DOVE_V * DOVE_O;
    }

    // 释放资源
#if DOVE_PARAM_SET == DOVE256
    free(tt_tables);
    free(bk_tables);
#endif
    matrix_free(T);
    matrix_free(Tt);
    matrix_free(Pi2);
    matrix_free(tmp1);
    matrix_free(tmp2);
    matrix_free(Pi3);
    for (int k = 0; k < DOVE_L; k++) {
        matrix_free(Ak[k]);
        matrix_free(Bk[k]);
        matrix_free(Ck[k]);
    }

    *pk_len_bytes = sig_get_pk_len_bytes();
    *sk_len_bytes = sig_get_sk_len_bytes();

    return 0;
}
