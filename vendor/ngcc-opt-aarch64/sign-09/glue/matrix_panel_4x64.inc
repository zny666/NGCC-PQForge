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
  if (k > SIZE_MAX / (8 * sizeof(uint8x16_t)) ||
      dove_panel_overlap(C->data,m*n,A->data,m*k) ||
      dove_panel_overlap(C->data,m*n,B->data,B->rows*n)) {
    matrix_mul_predecessor(C, A, B);
    return;
  }
  uint8x16_t *tabs = malloc(k * 8 * sizeof *tabs);
  if (!tabs) {
    matrix_mul_predecessor(C, A, B);
    return;
  }
  size_t stride=n;
  uint8_t *padded=NULL;
  const uint8_t *bdata=B->data;
  if (n%64) {
    if (n > SIZE_MAX-63 || k > SIZE_MAX/((n+63) & ~(size_t)63)) {
      free(padded); free(tabs); matrix_mul_predecessor(C,A,B); return;
    }
    stride=(n+63) & ~(size_t)63;
    padded=calloc(k ? k : 1,stride);
    if (!padded) { free(tabs); matrix_mul_predecessor(C,A,B); return; }
    for (size_t x=0;x<k;++x) memcpy(padded+x*stride,B->data+x*n,n);
    bdata=padded;
  }
  size_t i = 0;
  for (; i + 4 <= m; i += 4) {
    for (size_t x = 0; x < k; ++x)
      for (unsigned r = 0; r < 4; ++r)
        dove_tabs(tabs + 8*x + 2*r, tabs + 8*x + 2*r + 1,
                  A->data[(i+r)*k+x]);
    size_t j = 0;
    for (; j < n; j += 64) {
      size_t width = n-j < 64 ? n-j : 64;
      uint8x16_t acc[4][4];
      for (unsigned r = 0; r < 4; ++r)
        acc[r][0] = acc[r][1] = acc[r][2] = acc[r][3] = vdupq_n_u8(0);
      for (size_t x = 0; x < k; ++x) {
        const uint8_t *src = bdata+x*stride+j;
        uint8x16_t a = vld1q_u8(src);
        uint8x16_t b = vld1q_u8(src+16);
        uint8x16_t c = vld1q_u8(src+32), d = vld1q_u8(src+48);
        uint8x16_t cl = vandq_u8(c,vdupq_n_u8(15)), ch = vshrq_n_u8(c,4);
        uint8x16_t dl = vandq_u8(d,vdupq_n_u8(15)), dh = vshrq_n_u8(d,4);
        uint8x16_t al = vandq_u8(a,vdupq_n_u8(15)), ah = vshrq_n_u8(a,4);
        uint8x16_t bl = vandq_u8(b,vdupq_n_u8(15)), bh = vshrq_n_u8(b,4);
        for (unsigned r = 0; r < 4; ++r) {
          uint8x16_t lo = tabs[8*x+2*r], hi = tabs[8*x+2*r+1];
          acc[r][0] = veorq_u8(acc[r][0],veorq_u8(vqtbl1q_u8(lo,al),vqtbl1q_u8(hi,ah)));
          acc[r][1] = veorq_u8(acc[r][1],veorq_u8(vqtbl1q_u8(lo,bl),vqtbl1q_u8(hi,bh)));
          acc[r][2] = veorq_u8(acc[r][2],veorq_u8(vqtbl1q_u8(lo,cl),vqtbl1q_u8(hi,ch)));
          acc[r][3] = veorq_u8(acc[r][3],veorq_u8(vqtbl1q_u8(lo,dl),vqtbl1q_u8(hi,dh)));
        }
      }
      for (unsigned r = 0; r < 4; ++r) {
        uint8_t *d = C->data+(i+r)*n+j;
        if (width == 64) {
          vst1q_u8(d,acc[r][0]);
          vst1q_u8(d+16,acc[r][1]);
          vst1q_u8(d+32,acc[r][2]);
          vst1q_u8(d+48,acc[r][3]);
        } else {
          uint8_t tail[64];
          vst1q_u8(tail,acc[r][0]);
          vst1q_u8(tail+16,acc[r][1]);
          vst1q_u8(tail+32,acc[r][2]);
          vst1q_u8(tail+48,acc[r][3]);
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
