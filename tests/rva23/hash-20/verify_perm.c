#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

void ref_permutation(unsigned char *state, int roundNum);
void pqf_mozi_perm20(unsigned char *state);
void pqf_mozi_perm24(unsigned char *state);

static uint64_t rs = 0xB5026F5AA96619E9ULL;
static uint64_t rnd(void)
{
  rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}

static double now(void)
{
  struct timespec ts;
  clock_gettime(CLOCK_MONOTONIC_RAW, &ts);
  return ts.tv_sec + ts.tv_nsec * 1e-9;
}

int main(int argc, char **argv)
{
  int nr = (argc > 1) ? atoi(argv[1]) : 20;
  unsigned char a[256], b[256];
  int t, i, bad = 0;
  for (t = 0; t < 300; t++) {
    for (i = 0; i < 256; i++) a[i] = (unsigned char)rnd();
    memcpy(b, a, 256);
    ref_permutation(a, nr);
    if (nr == 20) pqf_mozi_perm20(b); else pqf_mozi_perm24(b);
    for (i = 0; i < 256; i++)
      if (a[i] != b[i]) {
        if (bad < 5) printf("  MISMATCH t=%d i=%d ref=%02x opt=%02x\n", t, i, a[i], b[i]);
        bad++;
      }
  }
  printf("nr=%d differential: %s (fails=%d)\n", nr, bad ? "FAILED" : "ALL OK", bad);
  if (bad) return 1;

  int N = 20000;
  for (i = 0; i < 256; i++) a[i] = (unsigned char)rnd();
  double t0 = now();
  for (t = 0; t < N; t++) { ref_permutation(a, nr); a[0] ^= (unsigned char)t; }
  double t1 = now();
  for (i = 0; i < 256; i++) a[i] = (unsigned char)rnd();
  double t2 = now();
  for (t = 0; t < N; t++) {
    if (nr == 20) pqf_mozi_perm20(a); else pqf_mozi_perm24(a);
    a[0] ^= (unsigned char)t;
  }
  double t3 = now();
  double ref = (t1 - t0) / N * 1e9, opt = (t3 - t2) / N * 1e9;
  printf("nr=%d ref=%.1f ns (%.1f cyc/round @2.2GHz) opt=%.1f ns (%.1f cyc/round) speedup=%.3fx\n",
         nr, ref, ref * 2.2 / nr, opt, opt * 2.2 / nr, ref / opt);
  return 0;
}