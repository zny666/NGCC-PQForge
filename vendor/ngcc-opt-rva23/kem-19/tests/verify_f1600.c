#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

void ref_keccak_permute(uint64_t a[25]);
void pqf_lore_keccak(uint64_t a[25]);

static uint64_t rs = 0xD1B54A32D192ED03ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double now(void)
{
  struct timespec ts; clock_gettime(CLOCK_MONOTONIC_RAW, &ts);
  return ts.tv_sec + ts.tv_nsec * 1e-9;
}

int main(void)
{
  uint64_t a[25], b[25];
  int t, i, bad = 0;
  for (t = 0; t < 1000; t++) {
    for (i = 0; i < 25; i++) a[i] = rnd();
    memcpy(b, a, sizeof(a));
    ref_keccak_permute(a);
    pqf_lore_keccak(b);
    for (i = 0; i < 25; i++)
      if (a[i] != b[i]) { if (bad < 4) printf("  MISMATCH t=%d i=%d\n", t, i); bad++; }
  }
  /* zero state and single-bit states */
  memset(a, 0, sizeof(a)); memcpy(b, a, sizeof(a));
  ref_keccak_permute(a); pqf_lore_keccak(b);
  for (i = 0; i < 25; i++) if (a[i] != b[i]) bad++;
  for (i = 0; i < 25; i++) {
    memset(a, 0, sizeof(a)); a[i] = 1; memcpy(b, a, sizeof(a));
    ref_keccak_permute(a); pqf_lore_keccak(b);
    for (int k = 0; k < 25; k++) if (a[k] != b[k]) bad++;
  }
  printf("differential: %s (fails=%d)\n", bad ? "FAILED" : "ALL OK", bad);
  if (bad) return 1;

  int N = 200000;
  for (i = 0; i < 25; i++) a[i] = rnd();
  double t0 = now();
  for (t = 0; t < N; t++) { ref_keccak_permute(a); a[0] ^= (uint64_t)t; }
  double t1 = now();
  for (i = 0; i < 25; i++) a[i] = rnd();
  double t2 = now();
  for (t = 0; t < N; t++) { pqf_lore_keccak(a); a[0] ^= (uint64_t)t; }
  double t3 = now();
  double r = (t1 - t0) / N * 1e9, o = (t3 - t2) / N * 1e9;
  printf("ref=%.1f ns (%.0f cyc) opt=%.1f ns (%.0f cyc) speedup=%.3fx\n",
         r, r * 2.2, o, o * 2.2, r / o);
  return 0;
}
