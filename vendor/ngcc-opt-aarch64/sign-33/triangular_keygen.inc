/* Triangular storage stays byte-for-byte identical to the reference.
 * Reorder each scalar dot product into contiguous row multiply-adds.
 * All tables use VDOO's tower basis through field_bridge.h. */
static void pqf_invert_lower(uint8_t *out, const uint8_t *a, int n)
{
    memset(out, 0, (size_t)n * (n + 1) / 2);
    for (int i = 0; i < n; ++i) {
        size_t row = (size_t)i * (i + 1) / 2;
        uint8_t diag = gfv_inv(a[row + i]), table[32];
        for (int k = 0; k < i; ++k) {
            pqf_table(table, a[row + k]);
            pqf_row_madd(out + row, out + (size_t)k * (k + 1) / 2, table, k + 1);
        }
        pqf_table(table, diag);
        pqf_row_scale(out + row, out + row, table, i);
        out[row + i] = diag;
    }
}

static void pqf_invert_upper(uint8_t *out, const uint8_t *a, int n)
{
    memset(out, 0, (size_t)n * (n + 1) / 2);
    for (int i = n - 1; i >= 0; --i) {
        size_t row = (size_t)i * (2 * n - i + 1) / 2;
        uint8_t diag = gfv_inv(a[row]), table[32];
        for (int k = i + 1; k < n; ++k) {
            pqf_table(table, a[row + k - i]);
            pqf_row_madd(out + row + k - i,
                         out + (size_t)k * (2 * n - k + 1) / 2, table, n - k);
        }
        pqf_table(table, diag);
        pqf_row_scale(out + row + 1, out + row + 1, table, n - i - 1);
        out[row] = diag;
    }
}

static void pqf_multiply_L_U(uint8_t *out, const uint8_t *l, const uint8_t *u,
                              int n, int stride)
{
    uint8_t row[n], table[32];
    memset(out, 0, (size_t)n * stride);
    for (int i = 0; i < n; ++i) {
        memset(row, 0, n);
        for (int k = 0; k <= i; ++k) {
            pqf_table(table, l[(size_t)i * (i + 1) / 2 + k]);
            pqf_row_madd(row + k, u + (size_t)k * (2 * n - k + 1) / 2, table, n - k);
        }
        for (int j = 0; j < n; ++j) gfv_set_ele(out + (size_t)j * stride, i, row[j]);
    }
    memset(row, 0, sizeof(row));
}

static void pqf_multiply_invU_invL(uint8_t *out, const uint8_t *u, const uint8_t *l,
                                  int n, int stride)
{
    uint8_t row[n], table[32];
    memset(out, 0, (size_t)n * stride);
    for (int i = 0; i < n; ++i) {
        memset(row, 0, n);
        for (int k = i; k < n; ++k) {
            pqf_table(table, u[(size_t)i * (2 * n - i + 1) / 2 + k - i]);
            pqf_row_madd(row, l + (size_t)k * (k + 1) / 2, table, k + 1);
        }
        for (int j = 0; j < n; ++j) gfv_set_ele(out + (size_t)j * stride, i, row[j]);
    }
    memset(row, 0, sizeof(row));
}
static void generate_M_invM(unsigned char *M, unsigned char *invM, int n, int n_byte)
{
#if VDOO_Q == 16
    pqf_ref_generate_M_invM(M, invM, n, n_byte);
    return;
#endif
    int nb_tri = SUM_K(n);

    unsigned char L[nb_tri];
    unsigned char U[nb_tri];

    // L (lower triangular matrix with diagonal elements != 0)
    //     [a 0 0]
    // L = [b c 0]
    //     [d e f]
    // stocked as an array: L = [a, b, c, d, e, f]
    int idx = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j <= i; j++) {
            uint8_t val;
            do
            {
                get_randombytes(&val, 1);
                if (VDOO_Q == 16)
                    val &= 0x0f;
            } while (i == j && val == 0);

            L[idx++] = val;
        }
    }

    // U (upper triangular matriw with diagonal elements != 0)
    //     [a' b' c']
    // U = [0  d' e']
    //     [0  0  f']
    // stocked as an array: U = [a', b', c', d', e', f']
    idx = 0;
    for (int i = 0; i < n; i++)
    {
        for (int j = i; j < n; j++)
        {
            uint8_t val;
            do
            {
                get_randombytes(&val, 1);
                if (VDOO_Q == 16)
                    val &= 0x0f;
            } while (i == j && val == 0);

            U[idx++] = val;
        }
    }

    // M = L * U (invertible matrix thanks to L and U structure)
    // Stocked in column-major, to use with batch operations :
    //     [x00 x01 x02]
    // M = [x10 x11 x12]
    //     [x20 x21 x22]
    // M = [x00, x10, x20, x01, x11, x21, x02, x12, x22]
    pqf_multiply_L_U(M, L, U, n, n_byte);

    // invL and invU
    unsigned char invL[nb_tri];
    unsigned char invU[nb_tri];

    pqf_invert_lower(invL, L, n);
    pqf_invert_upper(invU, U, n);

    // invM = invU * invL
    // stocked in column-major
    pqf_multiply_invU_invL(invM, invU, invL, n, n_byte);
}

static void generate_private_key(sk_t *sk, const unsigned char *sk_seed, unsigned char *S, unsigned char *T)
{
    memcpy(sk->sk_seed, sk_seed, LEN_SKSEED);

    // S and invS
    unsigned char invS[VDOO_M_BYTE * VDOO_M];
    generate_M_invM(S, invS, VDOO_M, VDOO_M_BYTE);

    // T and invT
    unsigned char invT[VDOO_N_BYTE * VDOO_N];
    generate_M_invM(T, invT, VDOO_N, VDOO_N_BYTE);

    // Only invS and invT are stocked, as T and S are only use to generate the central map
    memcpy(sk->invS, invS, VDOO_M_BYTE * VDOO_M);
    memcpy(sk->invT, invT, VDOO_N_BYTE * VDOO_N);

    generate_central_map(sk);

    memset(invS, 0, VDOO_M_BYTE * VDOO_M);
    memset(invT, 0, VDOO_N_BYTE * VDOO_N);
}
