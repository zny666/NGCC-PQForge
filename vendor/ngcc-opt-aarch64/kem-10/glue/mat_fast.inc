/*
 * PQForge kem-10: matrix product with the GF(2^m) kernel inlined and one
 * accumulator row per output row.  Identical values to the reference
 * rbc_mat_mul (field addition/multiplication are associative), but the
 * per-term rbc_elt_mul + rbc_elt_add calls and the zeroed output pass are
 * removed from the inner loop.
 */

#define PQF_MAT_ROW_CAP 32

void rbc_mat_mul(rbc_mat o, const rbc_mat m1, const rbc_mat m2,
                 uint32_t rows1, uint32_t columns1_rows2, uint32_t columns2)
{
    if (columns2 > PQF_MAT_ROW_CAP) {
        rbc_mat_mul_ref(o, m1, m2, rows1, columns1_rows2, columns2);
        return;
    }

    rbc_elt acc[PQF_MAT_ROW_CAP];

    for (uint32_t i = 0; i < rows1; ++i) {
        for (uint32_t j = 0; j < columns2; ++j) {
            rbc_elt_set_zero(acc[j]);
        }
        for (uint32_t k = 0; k < columns1_rows2; ++k) {
            const uint64_t *a = m1[i][k];
            rbc_vec row = m2[k];
            for (uint32_t j = 0; j < columns2; ++j) {
                pqf_mul_acc(acc[j], a, row[j]);
            }
        }
        for (uint32_t j = 0; j < columns2; ++j) {
            pqf_copy(o[i][j], acc[j]);
        }
    }
}
