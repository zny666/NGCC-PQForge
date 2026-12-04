#include UVW_PROBE_SOURCE

int pqf_probe_roots(const void *poly, gf_elem_t *roots) {
    return find_roots_at_zero(poly, roots);
}
void pqf_probe_shift(const void *poly, void *out, gf_elem_t alpha) {
    init_comb_table();
    shift_and_update_poly(poly, out, alpha);
}
gf_elem_t pqf_probe_hasse(const void *poly, int alpha, int beta,
                         const gf_elem_t *xs, const gf_elem_t *ys) {
    init_comb_table();
    return hasse_derivative_fast(poly, alpha, beta, xs, ys);
}
