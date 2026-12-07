/* SPDX-License-Identifier: MIT */
void matrix_mul_col_vec(uint8_t *out, const gf256_matrix_t *a, const uint8_t *v) {
  for (size_t i = 0; i < a->rows; ++i)
    out[i] = dove_dot(a->data + i*a->cols, v, a->cols);
}
uint8_t quadratic_form(const uint8_t *v, const gf256_matrix_t *a) {
  uint8_t tmp[256];
  matrix_mul_col_vec(tmp, a, v);
  return dove_dot(v, tmp, a->rows);
}
