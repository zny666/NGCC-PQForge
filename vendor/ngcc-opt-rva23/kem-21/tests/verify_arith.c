#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "viper_arith.h"

void ref_poly_mul(vpoly c, const vpoly a, const vpoly b);
void ref_matvec(vpolyvec out, vpoly A[VIPER_K][VIPER_K], const vpolyvec s);
void ref_matTvec(vpolyvec out, vpoly A[VIPER_K][VIPER_K], const vpolyvec s);
void ref_dot(vpoly out, const vpolyvec a, const vpolyvec b);

static uint64_t rs = 0xBB67AE8584CAA73BULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

static uint16_t rv(void) { return (uint16_t)(rnd() & VIPER_Q_MASK); }

static int cmp(const char *tag, const uint16_t *x, const uint16_t *y, size_t n)
{
  size_t i; int bad = 0;
  for (i = 0; i < n; i++)
    if (x[i] != y[i]) {
      if (bad < 3) printf("  MISMATCH %s i=%zu ref=%u opt=%u\n", tag, i, x[i], y[i]);
      bad++;
    }
  if (bad) printf("FAIL %s (%d/%zu)\n", tag, bad, n);
  return bad ? 1 : 0;
}

static vpoly A_[VIPER_K][VIPER_K], B_[VIPER_K][VIPER_K], C_[VIPER_K][VIPER_K];
static vpoly s_[VIPER_K], t_[VIPER_K];
static vpoly o1_[VIPER_K], o2_[VIPER_K];
static vpoly u_[VIPER_K], v_[VIPER_K];
static vpoly p1_, p2_, a_, b_;

int main(void)
{
  int trial, i, j, fails = 0, cases = 0;
  printf("VIPER_N=%d VIPER_K=%d QLOG=%d\n", VIPER_N, VIPER_K, VIPER_QLOG);

  for (trial = 0; trial < 120; trial++) {
    for (i = 0; i < VIPER_N; i++) { a_[i] = rv(); b_[i] = rv(); }
    /* disjoint */
    ref_poly_mul(p1_, a_, b_); poly_mul_basebackend_ref(p2_, a_, b_);
    fails += cmp("mul", p1_, p2_, VIPER_N); cases++;
    /* out aliases a, then b */
    memcpy(p1_, a_, sizeof(vpoly)); memcpy(p2_, a_, sizeof(vpoly));
    ref_poly_mul(p1_, p1_, b_); poly_mul_basebackend_ref(p2_, p2_, b_);
    fails += cmp("mul-alias-a", p1_, p2_, VIPER_N); cases++;
    memcpy(p1_, b_, sizeof(vpoly)); memcpy(p2_, b_, sizeof(vpoly));
    ref_poly_mul(p1_, a_, p1_); poly_mul_basebackend_ref(p2_, a_, p2_);
    fails += cmp("mul-alias-b", p1_, p2_, VIPER_N); cases++;
    /* zero and all-max */
    memset(a_, 0, sizeof(vpoly));
    for (i = 0; i < VIPER_N; i++) b_[i] = (uint16_t)VIPER_Q_MASK;
    ref_poly_mul(p1_, a_, b_); poly_mul_basebackend_ref(p2_, a_, b_);
    fails += cmp("mul-zero", p1_, p2_, VIPER_N); cases++;
    for (i = 0; i < VIPER_N; i++) a_[i] = (uint16_t)VIPER_Q_MASK;
    ref_poly_mul(p1_, a_, b_); poly_mul_basebackend_ref(p2_, a_, b_);
    fails += cmp("mul-max", p1_, p2_, VIPER_N); cases++;

    for (i = 0; i < VIPER_K; i++) {
      for (j = 0; j < VIPER_N; j++) s_[i][j] = rv();
      for (j = 0; j < VIPER_K; j++) {
        int k; for (k = 0; k < VIPER_N; k++) { A_[i][j][k] = rv(); B_[i][j][k] = A_[i][j][k]; }
      }
    }
    ref_matvec(o1_, A_, s_); matvec_basebackend_ref(o2_, B_, s_);
    fails += cmp("matvec", &o1_[0][0], &o2_[0][0], VIPER_K * VIPER_N); cases++;
    ref_matTvec(o1_, A_, s_); matTvec_basebackend_ref(o2_, B_, s_);
    fails += cmp("matTvec", &o1_[0][0], &o2_[0][0], VIPER_K * VIPER_N); cases++;
    /* out aliases s: both sides must alias, since the reference memsets
       out[i] (== s[i]) before reading the row. */
    memcpy(u_, s_, sizeof(vpolyvec)); memcpy(v_, s_, sizeof(vpolyvec));
    ref_matvec(u_, A_, u_); matvec_basebackend_ref(v_, B_, v_);
    fails += cmp("matvec-alias-s", &u_[0][0], &v_[0][0], VIPER_K * VIPER_N); cases++;
    memcpy(u_, s_, sizeof(vpolyvec)); memcpy(v_, s_, sizeof(vpolyvec));
    ref_matTvec(u_, A_, u_); matTvec_basebackend_ref(v_, B_, v_);
    fails += cmp("matTvec-alias-s", &u_[0][0], &v_[0][0], VIPER_K * VIPER_N); cases++;
    /* out aliases A */
    /* out aliases A[0]: both sides must see the same aliasing, because the
       reference memsets out[i] before reading A[i][j]. */
    memcpy(C_, A_, sizeof(C_));
    ref_matvec(C_[0], C_, s_); matvec_basebackend_ref(B_[0], B_, s_);
    fails += cmp("matvec-alias-A", &C_[0][0][0], &B_[0][0][0], VIPER_K * VIPER_N); cases++;
    memcpy(C_, A_, sizeof(C_));
    ref_matTvec(C_[0], C_, s_); matTvec_basebackend_ref(B_[0], B_, s_);
    fails += cmp("matTvec-alias-A", &C_[0][0][0], &B_[0][0][0], VIPER_K * VIPER_N); cases++;
    for (i = 0; i < VIPER_K; i++) for (j = 0; j < VIPER_K; j++) memcpy(B_[i][j], A_[i][j], sizeof(vpoly));

    for (i = 0; i < VIPER_K; i++) for (j = 0; j < VIPER_N; j++) t_[i][j] = rv();
    ref_dot(p1_, s_, t_); dot_basebackend_ref(p2_, s_, t_);
    fails += cmp("dot", p1_, p2_, VIPER_N); cases++;
    /* out aliases a[0] and b[0] */
    memcpy(u_, s_, sizeof(vpolyvec)); memcpy(v_, s_, sizeof(vpolyvec));
    ref_dot(u_[0], u_, t_); dot_basebackend_ref(v_[0], v_, t_);
    fails += cmp("dot-alias-a", u_[0], v_[0], VIPER_N); cases++;
    memcpy(u_, t_, sizeof(vpolyvec)); memcpy(v_, t_, sizeof(vpolyvec));
    ref_dot(u_[0], s_, u_); dot_basebackend_ref(v_[0], s_, v_);
    fails += cmp("dot-alias-b", u_[0], v_[0], VIPER_N); cases++;
  }
  printf("%s: %d cases, fails=%d\n", fails ? "FAILED" : "ALL OK", cases, fails);
  return fails ? 1 : 0;
}