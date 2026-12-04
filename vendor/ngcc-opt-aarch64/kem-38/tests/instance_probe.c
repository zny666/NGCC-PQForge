#include UVW_PROBE_SOURCE
int pqf_probe_rank(gf_elem_t *a, int rows, int cols) {
    return compute_rank(a, rows, cols);
}
int pqf_probe_inverse(gf_elem_t *out, const gf_elem_t *a, int n) {
    return gf_mat_inverse(out, a, n);
}
int pqf_probe_systematic(gf_elem_t *a, int rows, int cols) {
    return systematic_gaussian_elimination(a, rows, cols);
}
void pqf_probe_matrix(gf_elem_t *out, const gf_elem_t *a, const gf_elem_t *b,
                      int m, int k, int n) {
    matrix_mul(out, a, b, m, k, n);
}
