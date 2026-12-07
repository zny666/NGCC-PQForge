/* SPDX-License-Identifier: MIT
 * Output rows share each source load and nibble split. Tables use the
 * DOVE polynomial x^8+x^4+x^3+x+1, and are local to this invocation. */
#include "SIG_AlgorithmInstance.h"
static int dove_panel_overlap(const uint8_t *a, size_t na,
                              const uint8_t *b, size_t nb) {
  uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
  return x <= y ? y-x < na : x-y < nb;
}

void matrix_mul(gf256_matrix_t *C, const gf256_matrix_t *A,
                const gf256_matrix_t *B) {
#if DOVE_PARAM_SET == DOVE128
  matrix_mul_predecessor(C, A, B);
  return;
#endif
  size_t m = A->rows, k = A->cols, n = B->cols;
  if (k > SIZE_MAX / (16 * sizeof(uint8x16_t)) ||
      dove_panel_overlap(C->data,m*n,A->data,m*k) ||
      dove_panel_overlap(C->data,m*n,B->data,B->rows*n)) {
    matrix_mul_predecessor(C, A, B);
    return;
  }
  uint8x16_t *tabs = malloc(k * 16 * sizeof *tabs);
  if (!tabs) {
    matrix_mul_predecessor(C, A, B);
    return;
  }
  size_t stride=n;
  uint8_t *padded=NULL;
  const uint8_t *bdata=B->data;
  if (n%32) {
    if (n > SIZE_MAX-31 || k > SIZE_MAX/((n+31) & ~(size_t)31)) {
      free(padded); free(tabs); matrix_mul_predecessor(C,A,B); return;
    }
    stride=(n+31) & ~(size_t)31;
    padded=calloc(k ? k : 1,stride);
    if (!padded) { free(tabs); matrix_mul_predecessor(C,A,B); return; }
    for (size_t x=0;x<k;++x) memcpy(padded+x*stride,B->data+x*n,n);
    bdata=padded;
  }
  size_t i = 0;
  for (; i + 8 <= m; i += 8) {
    for (size_t x = 0; x < k; ++x)
      for (unsigned r = 0; r < 8; ++r)
        dove_tabs(tabs + 16*x + 2*r, tabs + 16*x + 2*r + 1,
                  A->data[(i+r)*k+x]);
    size_t j = 0;
    for (; j < n; j += 32) {
      size_t width = n-j < 32 ? n-j : 32;
      uint8x16_t acc[8][2];
      for (unsigned r = 0; r < 8; ++r)
        acc[r][0] = acc[r][1] = vdupq_n_u8(0);
      for (size_t x = 0; x < k; ++x) {
        const uint8_t *src = bdata+x*stride+j;
        uint8x16_t a = vld1q_u8(src);
        uint8x16_t b = vld1q_u8(src+16);
        uint8x16_t al = vandq_u8(a,vdupq_n_u8(15)), ah = vshrq_n_u8(a,4);
        uint8x16_t bl = vandq_u8(b,vdupq_n_u8(15)), bh = vshrq_n_u8(b,4);
        for (unsigned r = 0; r < 8; ++r) {
          uint8x16_t lo = tabs[16*x+2*r], hi = tabs[16*x+2*r+1];
          acc[r][0] = veorq_u8(acc[r][0],veorq_u8(vqtbl1q_u8(lo,al),vqtbl1q_u8(hi,ah)));
          acc[r][1] = veorq_u8(acc[r][1],veorq_u8(vqtbl1q_u8(lo,bl),vqtbl1q_u8(hi,bh)));
        }
      }
      for (unsigned r = 0; r < 8; ++r) {
        uint8_t *d = C->data+(i+r)*n+j;
        if (width == 32) {
          vst1q_u8(d,acc[r][0]);
          vst1q_u8(d+16,acc[r][1]);
        } else {
          uint8_t tail[32];
          vst1q_u8(tail,acc[r][0]);
          vst1q_u8(tail+16,acc[r][1]);
          memcpy(d,tail,width);
        }
      }
    }
  }
  for (; i < m; ++i)
    row_vec_mul_matrix(C->data+i*n,A->data+i*k,B);
  free(padded);
  free(tabs);
}
