#include "matrixmod.h"
static int pqf_scalar_row(Fq *,int,int);
static int pqf_scalar_back(Fq *,int,int);
#define pmod_mat_row_echelon_ct pqf_scalar_row
#define pmod_mat_back_substitution_ct pqf_scalar_back
#define pmod_mat_syst_ct pqf_scalar_syst
static void pqf_scalar_mul(Fq *, const Fq *, const Fq *, int);
static void pqf_scalar_vec(Fq *, const Fq *, const Fq *, int);
static void pqf_scalar_transpose_vec(Fq *, const Fq *, const Fq *, int);
static void pqf_scalar_combination(Fq *, const Fq *, const Fq *, int, int);
static void pqf_scalar_rect(Fq *, int, int, const Fq *, int, int, const Fq *, int, int);
static void pqf_scalar_diag(Fq *, const Fq *, const Fq *, const Fq *, int);
#define pmod_mat_mul pqf_scalar_mul
#define pmod_mat_vec_mul pqf_scalar_vec
#define pmod_mat_transpose_vec_mul pqf_scalar_transpose_vec
#define pmod_mat_linear_combination pqf_scalar_combination
#define pmod_mat_mul_rect pqf_scalar_rect
#define pmod_mat_diag_scale pqf_scalar_diag
#include <stdio.h>
#include <string.h>

#include "matrixmod.h"

void pmod_mat_print(const Fq *M, int M_r, int M_c)
{
  pmod_mat_fprint(stdout, M, M_r, M_c);
}

void pmod_mat_fprint(FILE *stream, const Fq *M, int M_r, int M_c)
{
  for (int r = 0; r < M_r; r++)
  {
    fprintf(stream, "[");
    for (int c = 0; c < M_c-1; c++)
      fprintf(stream, "%4i ", pmod_mat_entry(M, M_r, M_c, r, c));
    fprintf(stream, "%4i", pmod_mat_entry(M, M_r, M_c, r, M_c-1));
    fprintf(stream, "]\n");
  }
}

void pmod_mat_zero(Fq *A, int n)
{
  memset(A, 0, (size_t)n * n * sizeof(*A));
}

void pmod_mat_copy(Fq *dst, const Fq *src, int n)
{
  memcpy(dst, src, (size_t)n * n * sizeof(*dst));
}

void pmod_mat_identity(Fq *A, int n)
{
  pmod_mat_zero(A, n);

  for (int i = 0; i < n; i++)
    A[i * n + i] = 1;
}

void pmod_mat_transpose(
    Fq *AT,
    const Fq *A,
    int n)
{
  if (AT == A)
  {
    for (int r = 0; r < n; r++)
      for (int c = r + 1; c < n; c++)
      {
        Fq tmp = AT[r * n + c];
        AT[r * n + c] = AT[c * n + r];
        AT[c * n + r] = tmp;
      }

    return;
  }

  for (int r = 0; r < n; r++)
    for (int c = 0; c < n; c++)
      AT[c * n + r] = A[r * n + c];
}

void pmod_mat_mul(
    Fq *C,
    const Fq *A,
    const Fq *B,
    int n)
{
  Fq tmp[n * n];

  for (int r = 0; r < n; r++)
    for (int c = 0; c < n; c++)
    {
      uint64_t acc = 0;

      for (int k = 0; k < n; k++)
        acc += (uint64_t)A[r * n + k] * B[k * n + c];

      tmp[r * n + c] = (Fq)(acc % TRINE_q);
    }

  memcpy(C, tmp, sizeof(tmp));
}

void pmod_mat_mul_rect(
    Fq *C,
    int C_r,
    int C_c,
    const Fq *A,
    int A_r,
    int A_c,
    const Fq *B,
    int B_r,
    int B_c)
{
  (void)A_r;
  (void)B_r;

  Fq tmp[C_r*C_c];

  for (int c = 0; c < C_c; c++)
    for (int r = 0; r < C_r; r++)
    {
      uint64_t val = 0;

      for (int i = 0; i < A_c; i++)
        val = (val + (uint64_t)pmod_mat_entry(A, A_r, A_c, r, i) * (uint64_t)pmod_mat_entry(B, B_r, B_c, i, c));

      tmp[r*C_c + c] = val % TRINE_q;
    }

  for (int c = 0; c < C_c; c++)
    for (int r = 0; r < C_r; r++)
      pmod_mat_set_entry(C, C_r, C_c, r, c, tmp[r*C_c + c]);
}

void pmod_mat_vec_mul(
    Fq *out,
    const Fq *A,
    const Fq *v,
    int n)
{
  Fq tmp[n];

  for (int r = 0; r < n; r++)
  {
    uint64_t acc = 0;

    for (int c = 0; c < n; c++)
      acc += (uint64_t)A[r * n + c] * v[c];

    tmp[r] = (Fq)(acc % TRINE_q);
  }

  memcpy(out, tmp, sizeof(tmp));
}

void pmod_mat_transpose_vec_mul(
    Fq *out,
    const Fq *A,
    const Fq *v,
    int n)
{
  Fq tmp[n];

  for (int c = 0; c < n; c++)
  {
    uint64_t acc = 0;

    for (int r = 0; r < n; r++)
      acc += (uint64_t)A[r * n + c] * v[r];

    tmp[c] = (Fq)(acc % TRINE_q);
  }

  memcpy(out, tmp, sizeof(tmp));
}

void pmod_mat_set_col(
    Fq *A,
    int col,
    const Fq *v,
    int n)
{
  for (int r = 0; r < n; r++)
    A[r * n + col] = v[r];
}

void pmod_mat_get_col(
    Fq *v,
    const Fq *A,
    int col,
    int n)
{
  for (int r = 0; r < n; r++)
    v[r] = A[r * n + col];
}

void pmod_mat_linear_combination(
    Fq *out,
    const Fq *matrices,
    const Fq *coeffs,
    int count,
    int n)
{
  for (int pos = 0; pos < n * n; pos++)
  {
    uint64_t acc = 0;

    for (int i = 0; i < count; i++)
      acc += (uint64_t)coeffs[i] * matrices[i * n * n + pos];

    out[pos] = (Fq)(acc % TRINE_q);
  }
}

void pmod_mat_diag_scale(
    Fq *out,
    const Fq *left_diag,
    const Fq *A,
    const Fq *right_diag,
    int n)
{
  Fq tmp[n * n];

  for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
    {
      Fq x = GF_mul(left_diag[i], A[i * n + j]);
      tmp[i * n + j] = GF_mul(x, right_diag[j]);
    }

  memcpy(out, tmp, sizeof(tmp));
}

int pmod_mat_syst_ct(Fq *M, int M_r, int M_c)
{
  if (pmod_mat_row_echelon_ct(M, M_r, M_c) < 0)
    return -1;

  return pmod_mat_back_substitution_ct(M, M_r, M_c);
}

int pmod_mat_row_echelon_ct(Fq *M, int M_r, int M_c)
{
  for (int r = 0; r < M_r; r++)
  {
    // Add lower rows to the pivot row until the pivot becomes nonzero.
    for (int r2 = r + 1; r2 < M_r; r2++)
    {
      uint64_t pivot_entry = pmod_mat_entry(M, M_r, M_c, r, r);

      for (int c = r; c < M_c; c++)
      {
        uint64_t candidate_entry = pmod_mat_entry(M, M_r, M_c, r2, c);
        uint64_t current_entry = pmod_mat_entry(M, M_r, M_c, r, c);
        uint64_t updated_entry =
            (current_entry + candidate_entry * (pivot_entry == 0)) % TRINE_q;

        pmod_mat_set_entry(M, M_r, M_c, r, c, updated_entry);
      }
    }

    uint64_t pivot = pmod_mat_entry(M, M_r, M_c, r, r);

    if (pivot == 0)
      return -1;

    uint64_t pivot_inv = GF_inv((Fq)pivot);

    // Normalize the pivot row.
    for (int c = r; c < M_c; c++)
    {
      uint64_t row_entry = pmod_mat_entry(M, M_r, M_c, r, c);
      uint64_t normalized_entry = (row_entry * pivot_inv) % TRINE_q;

      pmod_mat_set_entry(M, M_r, M_c, r, c, normalized_entry);
    }

    // Eliminate entries below the pivot.
    for (int r2 = r + 1; r2 < M_r; r2++)
    {
      uint64_t factor = pmod_mat_entry(M, M_r, M_c, r2, r);

      for (int c = r; c < M_c; c++)
      {
        uint64_t pivot_row_entry =
            pmod_mat_entry(M, M_r, M_c, r, c);
        uint64_t target_row_entry =
            pmod_mat_entry(M, M_r, M_c, r2, c);

        int64_t reduced_entry =
            (int64_t)target_row_entry -
            (int64_t)((pivot_row_entry * factor) % TRINE_q);

        reduced_entry += TRINE_q * (reduced_entry < 0);

        pmod_mat_set_entry(
            M, M_r, M_c, r2, c, (Fq)reduced_entry);
      }
    }
  }

  return 0;
}

int pmod_mat_back_substitution_ct(Fq *M, int M_r, int M_c)
{
  for (int r = M_r - 1; r >= 0; r--)
  {
    for (int r2 = 0; r2 < r; r2++)
    {
      uint64_t factor = pmod_mat_entry(M, M_r, M_c, r2, r);

      uint64_t pivot_entry =
          pmod_mat_entry(M, M_r, M_c, r, r);
      uint64_t target_pivot_entry =
          pmod_mat_entry(M, M_r, M_c, r2, r);

      int64_t reduced_pivot_entry =
          (int64_t)target_pivot_entry -
          (int64_t)((pivot_entry * factor) % TRINE_q);

      reduced_pivot_entry += TRINE_q * (reduced_pivot_entry < 0);

      pmod_mat_set_entry(
          M, M_r, M_c, r2, r, (Fq)reduced_pivot_entry);

      for (int c = M_r; c < M_c; c++)
      {
        uint64_t pivot_row_entry =
            pmod_mat_entry(M, M_r, M_c, r, c);
        uint64_t target_row_entry =
            pmod_mat_entry(M, M_r, M_c, r2, c);

        int64_t reduced_entry =
            (int64_t)target_row_entry -
            (int64_t)((pivot_row_entry * factor) % TRINE_q);

        reduced_entry += TRINE_q * (reduced_entry < 0);

        pmod_mat_set_entry(
            M, M_r, M_c, r2, c, (Fq)reduced_entry);
      }
    }
  }

  return 0;
}

#undef pmod_mat_row_echelon_ct
#undef pmod_mat_back_substitution_ct
#undef pmod_mat_syst_ct
#undef pmod_mat_mul
#undef pmod_mat_vec_mul
#undef pmod_mat_transpose_vec_mul
#undef pmod_mat_linear_combination
#undef pmod_mat_mul_rect
#undef pmod_mat_diag_scale
#define pmod_mat_mul pqf_legacy40_mul
#define pmod_mat_vec_mul pqf_legacy40_vec
#define pmod_mat_transpose_vec_mul pqf_legacy40_transpose_vec
#define pmod_mat_linear_combination pqf_legacy40_combination
#include <stdint.h>

#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
#include <arm_neon.h>
_Static_assert(sizeof(Fq) == sizeof(uint16_t), "TRINE Fq ABI");

/* Fixed-length validation: no early exit on a noncanonical element. */
static int pqf_canonical(const Fq *p, size_t length)
{
    unsigned bad = 0;
    for (size_t i = 0; i < length; ++i)
        bad |= (unsigned)(p[i] > 4092);
    return bad == 0;
}

static int pqf_overlap(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x <= y ? y - x < an : x - y < bn;
}

/* Positive x<2^31: this reciprocal quotient underestimates x/q by at
 * most one. SQDMULH handles four lanes; one subtraction is sufficient. */
static uint32x4_t pqf_reduce4(uint32x4_t x)
{
    int32x4_t quotient=vqdmulhq_n_s32(vreinterpretq_s32_u32(x),2147483648ULL/4093);
    uint32x4_t r=vmlsq_n_u32(x,vreinterpretq_u32_s32(quotient),4093);
    uint32x4_t q=vdupq_n_u32(4093);
    return vsubq_u32(r,vandq_u32(vcgeq_u32(r,q),q));
}

static void pqf_store8(Fq *out, uint32x4_t lo, uint32x4_t hi)
{
    vst1q_u16(out, vcombine_u16(vmovn_u32(pqf_reduce4(lo)),
                               vmovn_u32(pqf_reduce4(hi))));
}
/* Fused checks stage every result until all input lanes are known canonical.
 * Unsigned speculative sums may wrap for invalid inputs; they are discarded
 * before the byte-identical scalar fallback reads the original operands. */
#endif

void pmod_mat_mul(Fq *C, const Fq *A, const Fq *B, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && pqf_canonical(A, 1600) && pqf_canonical(B, 1600)) {
        Fq tmp[1600];
        for (int r = 0; r < 40; ++r) {
            uint32x4_t lo[5], hi[5];
            #pragma unroll
            for (int j = 0; j < 5; ++j)
                lo[j] = hi[j] = vdupq_n_u32(0);
            for (int k = 0; k < 40; ++k) {
                uint16x4_t a = vdup_n_u16(A[r * 40 + k]);
                #pragma unroll
                for (int j = 0; j < 5; ++j) {
                    uint16x8_t b = vld1q_u16(B + k * 40 + j * 8);
                    lo[j] = vmlal_u16(lo[j], vget_low_u16(b), a);
                    hi[j] = vmlal_u16(hi[j], vget_high_u16(b), a);
                }
            }
            #pragma unroll
            for (int j = 0; j < 5; ++j)
                pqf_store8(tmp + r * 40 + j * 8, lo[j], hi[j]);
        }
        memcpy(C, tmp, sizeof(tmp));
        return;
    }
#endif
    pqf_scalar_mul(C, A, B, n);
}

void pmod_mat_vec_mul(Fq *out, const Fq *A, const Fq *v, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && pqf_canonical(v, 40)) {
        Fq tmp[40];
        uint16x8_t bad = vdupq_n_u16(0);
        for (int r = 0; r < 40; ++r) {
            uint32x4_t lo = vdupq_n_u32(0), hi = vdupq_n_u32(0);
            for (int c = 0; c < 40; c += 8) {
                uint16x8_t a = vld1q_u16(A + r * 40 + c);
                bad = vorrq_u16(bad, vcgtq_u16(a, vdupq_n_u16(4092)));
                uint16x8_t b = vld1q_u16(v + c);
                lo = vmlal_u16(lo, vget_low_u16(a), vget_low_u16(b));
                hi = vmlal_u16(hi, vget_high_u16(a), vget_high_u16(b));
            }
            uint32_t total = vaddvq_u32(vaddq_u32(lo, hi));
            tmp[r] = (Fq)vgetq_lane_u32(pqf_reduce4(vdupq_n_u32(total)), 0);
        }
        if (!vmaxvq_u16(bad)) {
            memcpy(out, tmp, sizeof(tmp));
            return;
        }
    }
#endif
    pqf_scalar_vec(out, A, v, n);
}

void pmod_mat_transpose_vec_mul(Fq *out, const Fq *A, const Fq *v, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && pqf_canonical(v, 40)) {
        Fq tmp[40];
        uint16x8_t bad = vdupq_n_u16(0);
        uint32x4_t lo[5], hi[5];
        #pragma unroll
        for (int j = 0; j < 5; ++j)
            lo[j] = hi[j] = vdupq_n_u32(0);
        for (int r = 0; r < 40; ++r) {
            uint16x4_t b = vdup_n_u16(v[r]);
            #pragma unroll
            for (int j = 0; j < 5; ++j) {
                uint16x8_t a = vld1q_u16(A + r * 40 + j * 8);
                bad = vorrq_u16(bad, vcgtq_u16(a, vdupq_n_u16(4092)));
                lo[j] = vmlal_u16(lo[j], vget_low_u16(a), b);
                hi[j] = vmlal_u16(hi[j], vget_high_u16(a), b);
            }
        }
        #pragma unroll
        for (int j = 0; j < 5; ++j)
            pqf_store8(tmp + j * 8, lo[j], hi[j]);
        if (!vmaxvq_u16(bad)) {
            memcpy(out, tmp, sizeof(tmp));
            return;
        }
    }
#endif
    pqf_scalar_transpose_vec(out, A, v, n);
}

void pmod_mat_linear_combination(Fq *out, const Fq *matrices,
                                 const Fq *coeffs, int count, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093 && (PARAMS == 2 || PARAMS == 5)
    if (n == 40 && count == 40
        && !pqf_overlap(out, 3200, matrices, 128000)
        && !pqf_overlap(out, 3200, coeffs, 80)
        && pqf_canonical(coeffs, 40)) {
        Fq tmp[1600];
        uint16x8_t bad = vdupq_n_u16(0);
        for (int pos = 0; pos < 1600; pos += 80) {
            uint32x4_t lo[10], hi[10];
            #pragma unroll
            for (int j = 0; j < 10; ++j)
                lo[j] = hi[j] = vdupq_n_u32(0);
            for (int i = 0; i < 40; ++i) {
                uint16x4_t b = vdup_n_u16(coeffs[i]);
                #pragma unroll
                for (int j = 0; j < 10; ++j) {
                    uint16x8_t a = vld1q_u16(matrices + i * 1600 + pos + j * 8);
                    bad = vorrq_u16(bad, vcgtq_u16(a, vdupq_n_u16(4092)));
                    lo[j] = vmlal_u16(lo[j], vget_low_u16(a), b);
                    hi[j] = vmlal_u16(hi[j], vget_high_u16(a), b);
                }
            }
            #pragma unroll
            for (int j = 0; j < 10; ++j)
                pqf_store8(tmp + pos + j * 8, lo[j], hi[j]);
        }
        if (!vmaxvq_u16(bad)) {
            memcpy(out, tmp, sizeof(tmp));
            return;
        }
    }
#endif
    pqf_scalar_combination(out, matrices, coeffs, count, n);
}

#undef pmod_mat_mul
#undef pmod_mat_vec_mul
#undef pmod_mat_transpose_vec_mul
#undef pmod_mat_linear_combination
#if defined(__aarch64__) && TRINE_q == 4093
#include <arm_neon.h>
_Static_assert(sizeof(Fq) == 2, "TRINE field ABI");
static int pqf_trine_canonical(const Fq *p, size_t length)
{
    unsigned bad = 0;
    for (size_t i = 0; i < length; ++i) bad |= p[i] > 4092;
    return bad == 0;
}
static int pqf_trine_overlap(const void *a, size_t an, const void *b, size_t bn)
{
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return x <= y ? y - x < an : x - y < bn;
}
/* At most 81 canonical products: 1,356,295,824 < INT32_MAX.
 * The reciprocal quotient underestimates by at most one. */
static uint32x4_t pqf_trine_reduce(uint32x4_t x)
{
    int32x4_t quotient=vqdmulhq_n_s32(vreinterpretq_s32_u32(x),2147483648ULL/4093);
    uint32x4_t r=vmlsq_n_u32(x,vreinterpretq_u32_s32(quotient),4093);
    uint32x4_t q=vdupq_n_u32(4093);
    return vsubq_u32(r,vandq_u32(vcgeq_u32(r,q),q));
}
static void pqf_trine_store(Fq *p, uint32x4_t lo, uint32x4_t hi)
{
    vst1q_u16(p, vcombine_u16(vmovn_u32(pqf_trine_reduce(lo)),
                              vmovn_u32(pqf_trine_reduce(hi))));
}
static void pqf_trine_rect(Fq *out, const Fq *a, const Fq *b,
                           int rows, int cols, int inner, int stride)
{
    Fq tmp[rows * cols];
    for (int r = 0; r < rows; ++r) {
        int c = 0;
        for (; c + 8 <= cols; c += 8) {
            uint32x4_t lo = vdupq_n_u32(0), hi = lo;
            for (int k = 0; k < inner; ++k) {
                uint16x4_t x = vdup_n_u16(a[r * inner + k]);
                uint16x8_t y = vld1q_u16(b + k * stride + c);
                lo = vmlal_u16(lo, vget_low_u16(y), x);
                hi = vmlal_u16(hi, vget_high_u16(y), x);
            }
            pqf_trine_store(tmp + r * cols + c, lo, hi);
        }
        for (; c < cols; ++c) {
            uint32_t acc = 0;
            for (int k = 0; k < inner; ++k)
                acc += (uint32_t)a[r * inner + k] * b[k * stride + c];
            tmp[r * cols + c] = acc % TRINE_q;
        }
    }
    memcpy(out, tmp, sizeof(tmp));
}
#endif

void pmod_mat_mul(Fq *out, const Fq *a, const Fq *b, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093
#if PARAMS == 2 || PARAMS == 5
    if (n == 40) { pqf_legacy40_mul(out, a, b, n); return; }
#endif
    if (n > 0 && n <= 81 && pqf_trine_canonical(a, (size_t)n*n)
        && pqf_trine_canonical(b, (size_t)n*n)) {
        pqf_trine_rect(out, a, b, n, n, n, n);
        return;
    }
#endif
    pqf_scalar_mul(out, a, b, n);
}
void pmod_mat_mul_rect(Fq *out, int rows, int cols, const Fq *a,
                       int ar, int inner, const Fq *b, int br, int stride)
{
#if defined(__aarch64__) && TRINE_q == 4093
    if (rows > 0 && rows <= 81 && cols > 0 && cols <= 6561 &&
        inner > 0 && inner <= 81 && stride >= cols && stride <= 6561 &&
        pqf_trine_canonical(a, (size_t)rows*inner) &&
        pqf_trine_canonical(b, (size_t)inner*stride)) {
        pqf_trine_rect(out, a, b, rows, cols, inner, stride);
        return;
    }
#endif
    pqf_scalar_rect(out, rows, cols, a, ar, inner, b, br, stride);
}
void pmod_mat_vec_mul(Fq *out, const Fq *a, const Fq *v, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093
#if PARAMS == 2 || PARAMS == 5
    if (n == 40) { pqf_legacy40_vec(out, a, v, n); return; }
#endif
    if (n > 0 && n <= 81 && pqf_trine_canonical(v, n)) {
        Fq tmp[n]; unsigned tailbad = 0;
        uint16x8_t bad = vdupq_n_u16(0);
        for (int r = 0; r < n; ++r) {
            uint32x4_t lo = vdupq_n_u32(0), hi = lo;
            int c = 0;
            for (; c + 8 <= n; c += 8) {
                uint16x8_t x = vld1q_u16(a + r*n + c);
                uint16x8_t y = vld1q_u16(v + c);
                bad = vorrq_u16(bad, vcgtq_u16(x, vdupq_n_u16(4092)));
                lo = vmlal_u16(lo, vget_low_u16(x), vget_low_u16(y));
                hi = vmlal_u16(hi, vget_high_u16(x), vget_high_u16(y));
            }
            uint32_t sum = vaddvq_u32(vaddq_u32(lo, hi));
            for (; c < n; ++c) {
                tailbad |= a[r*n+c] > 4092;
                sum += (uint32_t)a[r*n+c]*v[c];
            }
            tmp[r] = sum % TRINE_q;
        }
        if (!(tailbad | vmaxvq_u16(bad))) {
            memcpy(out, tmp, sizeof(tmp)); return;
        }
    }
#endif
    pqf_scalar_vec(out, a, v, n);
}
void pmod_mat_transpose_vec_mul(Fq *out, const Fq *a, const Fq *v, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093
#if PARAMS == 2 || PARAMS == 5
    if (n == 40) { pqf_legacy40_transpose_vec(out, a, v, n); return; }
#endif
    if (n > 0 && n <= 81 && pqf_trine_canonical(v, n) &&
        pqf_trine_canonical(a, (size_t)n*n)) {
        Fq tmp[n]; int c = 0;
        for (; c + 8 <= n; c += 8) {
            uint32x4_t lo = vdupq_n_u32(0), hi = lo;
            for (int r = 0; r < n; ++r) {
                uint16x8_t x = vld1q_u16(a + r*n + c);
                uint16x4_t y = vdup_n_u16(v[r]);
                lo = vmlal_u16(lo, vget_low_u16(x), y);
                hi = vmlal_u16(hi, vget_high_u16(x), y);
            }
            pqf_trine_store(tmp + c, lo, hi);
        }
        for (; c < n; ++c) {
            uint32_t sum = 0;
            for (int r = 0; r < n; ++r) sum += (uint32_t)a[r*n+c]*v[r];
            tmp[c] = sum % TRINE_q;
        }
        memcpy(out, tmp, sizeof(tmp)); return;
    }
#endif
    pqf_scalar_transpose_vec(out, a, v, n);
}
void pmod_mat_linear_combination(Fq *out, const Fq *a, const Fq *v,
                                 int count, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093
#if PARAMS == 2 || PARAMS == 5
    if (n == 40 && count == 40) {
        pqf_legacy40_combination(out, a, v, count, n); return;
    }
#endif
    if (n > 0 && n <= 81 && count > 0 && count <= 81 &&
        !pqf_trine_overlap(out, (size_t)n*n*2, a, (size_t)count*n*n*2) &&
        !pqf_trine_overlap(out, (size_t)n*n*2, v, (size_t)count*2) &&
        pqf_trine_canonical(v, count)) {
        Fq tmp[n*n]; unsigned tailbad = 0; int pos = 0;
        uint16x8_t bad = vdupq_n_u16(0);
        for (; pos + 32 <= n*n; pos += 32) {
            uint32x4_t lo[4], hi[4];
            for (int j = 0; j < 4; ++j) lo[j] = hi[j] = vdupq_n_u32(0);
            for (int i = 0; i < count; ++i) {
                uint16x4_t y = vdup_n_u16(v[i]);
                for (int j = 0; j < 4; ++j) {
                    uint16x8_t x = vld1q_u16(a + i*n*n + pos + j*8);
                    bad = vorrq_u16(bad, vcgtq_u16(x, vdupq_n_u16(4092)));
                    lo[j] = vmlal_u16(lo[j], vget_low_u16(x), y);
                    hi[j] = vmlal_u16(hi[j], vget_high_u16(x), y);
                }
            }
            for (int j = 0; j < 4; ++j)
                pqf_trine_store(tmp + pos + j*8, lo[j], hi[j]);
        }
        for (; pos < n*n; ++pos) {
            uint32_t sum = 0;
            for (int i = 0; i < count; ++i) {
                tailbad |= a[i*n*n+pos] > 4092;
                sum += (uint32_t)a[i*n*n+pos]*v[i];
            }
            tmp[pos] = sum % TRINE_q;
        }
        if (!(tailbad | vmaxvq_u16(bad))) {
            memcpy(out, tmp, sizeof(tmp)); return;
        }
    }
#endif
    pqf_scalar_combination(out, a, v, count, n);
}
/* Canonical 4093-field row operations; products are below INT32_MAX. */
#if defined(__aarch64__) && TRINE_q == 4093
static uint16x8_t pqf_row_product(uint16x8_t a, uint16x8_t b)
{
    uint32x4_t lo=pqf_trine_reduce(vmull_u16(vget_low_u16(a),vget_low_u16(b)));
    uint32x4_t hi=pqf_trine_reduce(vmull_u16(vget_high_u16(a),vget_high_u16(b)));
    return vcombine_u16(vmovn_u32(lo),vmovn_u32(hi));
}
static void pqf_row_scale(Fq *a, int n, Fq factor)
{
    /* The same rounded reciprocal gives h in [-2302,2302].
     * The unsigned minimum of h and h+q canonicalizes it. */
    int c=0;
    int16x8_t f=vdupq_n_s16(factor);
    int16x8_t k=vdupq_n_s16(((uint32_t)factor*32768+2046)/4093);
    int16x8_t q=vdupq_n_s16(4093);
    for(;c+8<=n;c+=8) {
        int16x8_t y=vreinterpretq_s16_u16(vld1q_u16(a+c));
        int16x8_t quotient=vqrdmulhq_s16(y,k);
        int16x8_t h=vmlsq_s16(vmulq_s16(y,f),quotient,q);
        uint16x8_t u=vreinterpretq_u16_s16(h);
        vst1q_u16(a+c,vminq_u16(u,vaddq_u16(u,vreinterpretq_u16_s16(q))));
    }
    for(;c<n;++c)a[c]=(uint32_t)a[c]*factor%4093;
}
static void pqf_row_sub(Fq *a,const Fq *b,int n,Fq factor)
{
    /* k=round(factor*2^15/q). For canonical y and factor,
     * |y*k/2^15-y*factor/q| <= 4092/65536 < 1/16.
     * SQRDMULH rounds the approximate quotient to the nearest integer.
     * Hence h=y*factor-q*quotient lies in [-2302,2302].
     * All low-half operations reconstruct h exactly as a signed 16-bit
     * value; a-h lies in [-2302,6394]. Two masked corrections suffice. */
    int c=0;
    int16x8_t f=vdupq_n_s16(factor);
    int16x8_t k=vdupq_n_s16(((uint32_t)factor*32768+2046)/4093);
    int16x8_t q=vdupq_n_s16(4093);
    for(;c+8<=n;c+=8) {
        int16x8_t x=vreinterpretq_s16_u16(vld1q_u16(a+c));
        int16x8_t y=vreinterpretq_s16_u16(vld1q_u16(b+c));
        int16x8_t quotient=vqrdmulhq_s16(y,k);
        int16x8_t h=vmlsq_s16(vmulq_s16(y,f),quotient,q);
        int16x8_t d=vsubq_s16(x,h);
        uint16x8_t u=vreinterpretq_u16_s16(d);
        uint16x8_t uq=vreinterpretq_u16_s16(q);
        u=vminq_u16(vminq_u16(u,vaddq_u16(u,uq)),vsubq_u16(u,uq));
        vst1q_u16(a+c,u);
    }
    for(;c<n;++c) {
        int d=a[c]-(uint32_t)b[c]*factor%4093;
        a[c]=(Fq)(d+4093*(d<0));
    }
}
static void pqf_row_add_mask(Fq *a,const Fq *b,int n,unsigned zero)
{
    int c=0; uint16x8_t m=vdupq_n_u16((uint16_t)-(int)zero),q=vdupq_n_u16(4093);
    for(;c+8<=n;c+=8) {
        uint16x8_t x=vaddq_u16(vld1q_u16(a+c),vandq_u16(vld1q_u16(b+c),m));
        vst1q_u16(a+c,vsubq_u16(x,vandq_u16(vcgeq_u16(x,q),q)));
    }
    for(;c<n;++c) {
        unsigned x=a[c]+b[c]*zero;
        a[c]=x-4093*(x>=4093);
    }
}
#endif

int pmod_mat_row_echelon_ct(Fq *M,int rows,int cols)
{
#if defined(__aarch64__) && TRINE_q == 4093
    if(rows>0 && rows<=81 && cols>=rows && cols<=6561 &&
       pqf_trine_canonical(M,(size_t)rows*cols)) {
        for(int r=0;r<rows;++r) {
            Fq *pivot=M+r*cols;
            for(int r2=r+1;r2<rows;++r2)
                pqf_row_add_mask(pivot+r,M+r2*cols+r,cols-r,pivot[r]==0);
            if(pivot[r]==0)return -1;
            pqf_row_scale(pivot+r,cols-r,GF_inv(pivot[r]));
            for(int r2=r+1;r2<rows;++r2) {
                Fq *target=M+r2*cols;
                pqf_row_sub(target+r,pivot+r,cols-r,target[r]);
            }
        }
        return 0;
    }
#endif
    return pqf_scalar_row(M,rows,cols);
}
int pmod_mat_back_substitution_ct(Fq *M,int rows,int cols)
{
#if defined(__aarch64__) && TRINE_q == 4093
    if(rows>0 && rows<=81 && cols>=rows && cols<=6561 &&
       pqf_trine_canonical(M,(size_t)rows*cols)) {
        for(int r=rows-1;r>=0;--r) {
            const Fq *pivot=M+r*cols;
            for(int r2=0;r2<r;++r2) {
                Fq *target=M+r2*cols; Fq factor=target[r];
                int d=target[r]-(uint32_t)pivot[r]*factor%4093;
                target[r]=(Fq)(d+4093*(d<0));
                pqf_row_sub(target+rows,pivot+rows,cols-rows,factor);
            }
        }
        return 0;
    }
#endif
    return pqf_scalar_back(M,rows,cols);
}
int pmod_mat_syst_ct(Fq *M,int rows,int cols)
{
    if(pmod_mat_row_echelon_ct(M,rows,cols)<0)return -1;
    return pmod_mat_back_substitution_ct(M,rows,cols);
}

void pmod_mat_diag_scale(Fq *out, const Fq *left, const Fq *a,
                         const Fq *right, int n)
{
#if defined(__aarch64__) && TRINE_q == 4093
    if (n > 0 && n <= 81 && pqf_trine_canonical(left, n) &&
        pqf_trine_canonical(right, n) && pqf_trine_canonical(a, (size_t)n*n)) {
        Fq tmp[n*n];
        for (int r = 0; r < n; ++r) {
            int c = 0; uint16x4_t l = vdup_n_u16(left[r]);
            for (; c + 8 <= n; c += 8) {
                uint16x8_t x = vld1q_u16(a + r*n+c), y = vld1q_u16(right+c);
                uint16x8_t scaled=pqf_row_product(x,vcombine_u16(l,l));
                vst1q_u16(tmp+r*n+c,pqf_row_product(scaled,y));
            }
            for (; c < n; ++c)
                tmp[r*n+c] = GF_mul(GF_mul(left[r], a[r*n+c]), right[c]);
        }
        memcpy(out, tmp, sizeof(tmp)); return;
    }
#endif
    pqf_scalar_diag(out, left, a, right, n);
}

void pqf_trine_probe(unsigned op, Fq *out, const Fq *a, const Fq *b,
                      const Fq *v, int n, int rows, int cols, int inner)
{
    switch (op) {
    case 0: pmod_mat_mul(out,a,b,n); break;
    case 1: pmod_mat_vec_mul(out,a,v,n); break;
    case 2: pmod_mat_transpose_vec_mul(out,a,v,n); break;
    case 3: pmod_mat_linear_combination(out,a,v,inner,n); break;
    case 4: pmod_mat_mul_rect(out,rows,cols,a,rows,inner,b,inner,cols); break;
    case 5: pmod_mat_diag_scale(out,v,a,b,n); break;
    }
}
static void pqf_trine_component(void *out,unsigned op)
{
    enum { n=TRINE_n };
    Fq a[n*n*n], b[n*n*n], v[n];
    size_t length=op==3 ? n*n*n : n*n;
    for(size_t i=0;i<length;++i)a[i]=(i*37+193)%4093;
    for(size_t i=0;i<(op==4 ? n*n*n : n*n);++i)b[i]=(i*71+17)%4093;
    for(size_t i=0;i<n;++i)v[i]=(i*113+83)%4093;
    pqf_trine_probe(op,out,a,b,v,n,n,op==4 ? n*n : n,n);
}
void pqf_trine_mul_component(void *p){pqf_trine_component(p,0);}
void pqf_trine_vec_component(void *p){pqf_trine_component(p,1);}
void pqf_trine_transpose_component(void *p){pqf_trine_component(p,2);}
void pqf_trine_combination_component(void *p){pqf_trine_component(p,3);}
void pqf_trine_rect_component(void *p){pqf_trine_component(p,4);}
void pqf_trine_diag_component(void *p){pqf_trine_component(p,5);}

void pqf_trine_row_scale(Fq *a,int n,Fq f){pqf_row_scale(a,n,f);}
void pqf_trine_row_sub(Fq *a,const Fq *b,int n,Fq f){pqf_row_sub(a,b,n,f);}
