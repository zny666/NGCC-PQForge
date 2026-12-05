#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "sydo.h"

typedef void (*mul_t)(uint8_t*, const uint8_t*, const uint8_t*,
                     const sydo_ref_paramset_t*);
extern unsigned abi_check(uint8_t*, const uint8_t*, const uint8_t*,
                          const sydo_ref_paramset_t*, mul_t);
extern void abi_bad_x(uint8_t*, const uint8_t*, const uint8_t*, const sydo_ref_paramset_t*);
extern void abi_bad_d(uint8_t*, const uint8_t*, const uint8_t*, const sydo_ref_paramset_t*);
static mul_t ref, opt;
static const sydo_ref_paramset_t* params;
static unsigned long cases, aliases, abi_cases;
static uint64_t rng = UINT64_C(0xdadc0de012345678);
static uint8_t next(void) {
  rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17;
  return (uint8_t)rng;
}
static void oracle(uint8_t out[20], const uint8_t a[20], const uint8_t b[20]) {
  uint8_t p[320] = {0};
  for (unsigned i = 0; i < 160; ++i)
    if ((a[i / 8] >> (i % 8)) & 1)
      for (unsigned j = 0; j < 160; ++j)
        p[i + j] ^= (b[j / 8] >> (j % 8)) & 1;
  for (int i = 318; i >= 160; --i) {
    if (p[i]) {
      p[i] = 0;
      p[i - 160] ^= 1; p[i - 157] ^= 1;
      p[i - 156] ^= 1; p[i - 155] ^= 1;
    }
  }
  memset(out, 0, 20);
  for (unsigned i = 0; i < 160; ++i) out[i / 8] |= p[i] << (i % 8);
}
static void equal(const uint8_t* a, const uint8_t* b, const char* what) {
  if (memcmp(a, b, 20)) {
    fprintf(stderr, "FAIL %s case %lu\n", what, cases); exit(1);
  }
}
static void check(const uint8_t a[20], const uint8_t b[20], int alias) {
  uint8_t expected[20], got[22], pred[20], work[64];
  oracle(expected, a, b);
  ref(pred, a, b, params);
  memset(got, 0x5a, sizeof(got));
  opt(got + 1, a, b, params);
  equal(expected, pred, "predecessor/oracle");
  equal(expected, got + 1, "candidate/oracle");
  if (got[0] != 0x5a || got[21] != 0x5a) exit(2);
  cases++;
  if (!alias) return;
  memcpy(work, a, 20); opt(work, work, b, params);
  equal(expected, work, "out=a"); aliases++;
  memcpy(work, b, 20); opt(work, a, work, params);
  equal(expected, work, "out=b"); aliases++;
  memcpy(work, a, 20); opt(work + 1, work, b, params);
  equal(expected, work + 1, "partial out=a+1"); aliases++;
  memcpy(work + 1, b, 20); opt(work, a, work + 1, params);
  equal(expected, work, "partial out=b-1"); aliases++;
  if (abi_check(got + 1, a, b, params, opt)) exit(3);
  equal(expected, got + 1, "ABI return output");
  abi_cases++;
  oracle(expected, a, a);
  memcpy(work, a, 20); opt(work, work, work, params);
  equal(expected, work, "all identical"); aliases++;
}
int main(int argc, char** argv) {
  if (argc != 3) return 2;
  void* r = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
  void* c = dlopen(argv[2], RTLD_NOW | RTLD_LOCAL);
  if (!r || !c) { fprintf(stderr, "%s\n", dlerror()); return 2; }
  ref = (mul_t)dlsym(r, "sydo_ref_field_mul");
  opt = (mul_t)dlsym(c, "sydo_ref_field_mul");
  const sydo_ref_paramset_t* (*get)(const char*) =
      (const sydo_ref_paramset_t* (*)(const char*))dlsym(r, "sydo_ref_get_paramset_by_name");
  if (!get || !ref || !opt) return 2;
  params = get("sydo_160f");
  if (!params || params->secpar_bits != 160) return 2;
  uint8_t a[20], b[20];
  uint8_t scratch[20];
  memset(a, 0, 20); memset(b, 0, 20);
  if (!abi_check(scratch, a, b, params, abi_bad_x) ||
      !abi_check(scratch, a, b, params, abi_bad_d)) return 3;
  for (unsigned i = 0; i < 160; ++i)
    for (unsigned j = 0; j < 160; ++j) {
      memset(a, 0, 20); memset(b, 0, 20);
      a[i / 8] = 1u << (i % 8); b[j / 8] = 1u << (j % 8);
      check(a, b, 0);
    }
  for (unsigned i = 0; i < 10000; ++i) {
    for (unsigned j = 0; j < 20; ++j) { a[j] = next(); b[j] = next(); }
    check(a, b, 1);
  }
  for (unsigned i = 0; i < 8; ++i) {
    memset(a, (i & 1) ? 0xff : 0, 20);
    memset(b, (i & 2) ? 0xff : 0, 20);
    if (i & 4) { a[19] ^= 0x80; b[0] ^= 1; }
    check(a, b, 1);
  }
  const size_t page = (size_t)sysconf(_SC_PAGESIZE);
  uint8_t* maps[3];
  for (int k = 0; k < 3; ++k) {
    maps[k] = mmap(NULL, 3 * page, PROT_NONE, MAP_PRIVATE | MAP_ANON, -1, 0);
    if (maps[k] == MAP_FAILED || mprotect(maps[k] + page, page, PROT_READ | PROT_WRITE)) return 2;
  }
  unsigned guards = 0;
  for (unsigned placement = 0; placement < 8; ++placement) {
    uint8_t* p[3];
    for (unsigned k = 0; k < 3; ++k)
      p[k] = maps[k] + ((placement >> k) & 1 ? 2 * page - 20 : page);
    for (unsigned j = 0; j < 20; ++j) { p[0][j] = next(); p[1][j] = next(); }
    uint8_t expected[20]; oracle(expected, p[0], p[1]);
    opt(p[2], p[0], p[1], params); equal(expected, p[2], "guard pages"); guards++;
    check(p[0], p[1], 1);
  }
  printf("{\"status\":\"pass\",\"basis_pairs\":25600,\"random_pairs\":10000,"
         "\"boundary_pairs\":8,\"cases\":%lu,\"alias_checks\":%lu,"
         "\"abi_checks\":%lu,\"guard_placements\":%u,\"abi_negative_controls\":2}\n",
         cases, aliases, abi_cases, guards);
  for (unsigned k = 0; k < 3; ++k) munmap(maps[k], 3 * page);
  dlclose(c); dlclose(r);
  return 0;
}
