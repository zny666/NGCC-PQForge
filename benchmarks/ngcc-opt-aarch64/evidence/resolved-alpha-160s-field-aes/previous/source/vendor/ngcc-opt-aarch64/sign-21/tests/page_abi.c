/* SPDX-License-Identifier: MIT */
#include "fields.h"
#include "enc.h"
#include "drng.h"
#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

extern int pqf_abi_probe(void*, uintptr_t, uintptr_t, uintptr_t, uintptr_t, uintptr_t, uintptr_t);
extern void pqf_abi_bad_x19(void);
extern void pqf_abi_bad_d8(void);
typedef struct { uint8_t* mapping; uint8_t* data; size_t bytes; } guarded;

static guarded guard(size_t n, int tail) {
  const size_t page = (size_t)sysconf(_SC_PAGESIZE);
  const size_t body = ((n ? n : 1) + page - 1) / page * page;
  guarded g = {mmap(NULL, body + 2 * page, PROT_READ | PROT_WRITE,
                    MAP_PRIVATE | MAP_ANON, -1, 0), NULL, body + 2 * page};
  assert(g.mapping != MAP_FAILED);
  assert(mprotect(g.mapping, page, PROT_NONE) == 0);
  assert(mprotect(g.mapping + page + body, page, PROT_NONE) == 0);
  g.data = g.mapping + page + (tail ? body - n : 0);
  return g;
}
static void release(guarded g) { assert(munmap(g.mapping, g.bytes) == 0); }
static void* symbol(void* h, const char* name) {
  void* p = dlsym(h, name);
  if (!p) { fprintf(stderr, "missing symbol %s\n", name); exit(2); }
  return p;
}

int main(int argc, char** argv) {
  assert(argc == 3);
  const unsigned int csp = (unsigned int)strtoul(argv[2], NULL, 10);
  assert(csp == 160 || csp == 256);
  assert(pqf_abi_probe((void*)pqf_abi_bad_x19, 0, 0, 0, 0, 0, 0));
  assert(pqf_abi_probe((void*)pqf_abi_bad_d8, 0, 0, 0, 0, 0, 0));
  void* h = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
  assert(h);
  void (*encf)(const uint8_t*, const uint8_t*, uint8_t*, unsigned int) = symbol(h, "enc");
  void (*prgf)(const uint8_t*, const uint8_t*, uint32_t, uint8_t*, unsigned int, size_t) = symbol(h, "prg");
  void (*tccrf)(const uint8_t*, const uint8_t*, const uint8_t*, uint8_t*, unsigned int) = symbol(h, "tccr_hash");
  const size_t sizes[] = {0, 1, 15, 16, 17, 31, 32, 33, 63, 64, 65, 4095, 4096, 4113};
  for (int tail = 0; tail < 2; ++tail) {
    guarded key = guard(csp == 160 ? 24 : 32, tail), iv = guard(15, tail);
    guarded pt = guard(16, tail), ct = guard(16, tail);
    memset(key.data, 0x53, csp == 160 ? 24 : 32);
    memset(iv.data, 0x17, 15);
    memset(pt.data, 0x81, 16);
    encf(key.data, pt.data, ct.data, csp);
    uint8_t expected[16]; memcpy(expected, ct.data, 16);
    encf(key.data, pt.data, pt.data, csp);
    assert(!memcmp(expected, pt.data, 16));
    assert(!pqf_abi_probe((void*)encf, (uintptr_t)key.data, (uintptr_t)pt.data,
                          (uintptr_t)ct.data, csp, 0, 0));
    for (size_t j = 0; j < sizeof(sizes) / sizeof(sizes[0]); ++j) {
      const size_t n = sizes[j];
      guarded out = guard(n, tail), prgkey = guard(csp / 8, tail);
      memset(prgkey.data, 0x53, csp / 8);
      prgf(prgkey.data, iv.data, 255, out.data, csp, n);
      assert(!pqf_abi_probe((void*)prgf, (uintptr_t)prgkey.data, (uintptr_t)iv.data,
                            255, (uintptr_t)out.data, csp, n));
      release(out); release(prgkey);
    }
    uint8_t alias[96], reference[65];
    memset(alias, 0x53, sizeof(alias));
    prgf(alias, iv.data, 255, reference, csp, sizeof(reference));
    prgf(alias, iv.data, 255, alias, csp, sizeof(reference));
    assert(!memcmp(alias, reference, sizeof(reference)));
    memset(alias, 0x53, sizeof(alias));
    memcpy(alias, iv.data, 15);
    prgf(key.data, alias, 255, reference, csp, sizeof(reference));
    prgf(key.data, alias, 255, alias, csp, sizeof(reference));
    assert(!memcmp(alias, reference, sizeof(reference)));
    guarded x = guard(csp / 8, tail), s = guard(csp / 8, tail), out = guard(csp / 8, tail);
    memset(x.data, 0xa3, csp / 8); memset(s.data, 0x3a, csp / 8);
    tccrf(x.data, s.data, iv.data, out.data, csp);
    uint8_t saved[32]; memcpy(saved, out.data, csp / 8);
    tccrf(x.data, s.data, iv.data, x.data, csp);
    assert(!memcmp(saved, x.data, csp / 8));
    memset(x.data, 0xa3, csp / 8);
    tccrf(x.data, s.data, iv.data, s.data, csp);
    assert(!memcmp(saved, s.data, csp / 8));
    memset(s.data, 0x3a, csp / 8);
    assert(!pqf_abi_probe((void*)tccrf, (uintptr_t)x.data, (uintptr_t)s.data,
                          (uintptr_t)iv.data, (uintptr_t)out.data, csp, 0));
    release(x); release(s); release(out);
    release(key); release(iv); release(pt); release(ct);
  }
  unsigned long long (*pk_size)(void) = symbol(h, "sig_get_pk_len_bytes");
  unsigned long long (*sk_size)(void) = symbol(h, "sig_get_sk_len_bytes");
  unsigned long long (*sn_size)(void) = symbol(h, "sig_get_sn_len_bytes");
  int (*init)(DRNG_ctx*, const uint8_t*, unsigned long long) = symbol(h, "init_random_number");
  int (*verify)(uint8_t*, unsigned long long, uint8_t*, unsigned long long,
                uint8_t*, unsigned long long) = symbol(h, "sig_verify");
  void* keygen = symbol(h, "sig_keygen"), *sign = symbol(h, "sig_sign");
  DRNG_ctx* rng = symbol(h, "drng_algorithm");
  uint8_t seed[55] = {0};
  assert(!init(rng, seed, sizeof(seed)));
  for (int tail = 0; tail < 2; ++tail) {
    unsigned long long pkl = pk_size(), skl = sk_size(), snl = sn_size();
    guarded pk = guard(pkl, tail), sk = guard(skl, tail);
    guarded sn = guard(snl, tail), msg = guard(56, tail);
    memset(msg.data, 0x5a, 56);
    assert(!pqf_abi_probe(keygen, (uintptr_t)pk.data, (uintptr_t)&pkl,
                          (uintptr_t)sk.data, (uintptr_t)&skl, 0, 0));
    assert(!pqf_abi_probe(sign, (uintptr_t)sk.data, skl, (uintptr_t)msg.data, 56,
                          (uintptr_t)sn.data, (uintptr_t)&snl));
    assert(pkl == pk_size() && skl == sk_size() && snl == sn_size());
    assert(!verify(pk.data, pkl, sn.data, snl, msg.data, 56));
    assert(!pqf_abi_probe((void*)verify, (uintptr_t)pk.data, pkl, (uintptr_t)sn.data,
                          snl, (uintptr_t)msg.data, 56));
    assert(verify(pk.data, pkl - 1, sn.data, snl, msg.data, 56));
    assert(verify(pk.data, pkl, sn.data, snl - 1, msg.data, 56));
    assert(verify(pk.data, pkl, sn.data, snl + 1, msg.data, 56));
    release(pk); release(sk); release(sn); release(msg);
  }
  /* Guard the exact packed field width, not sizeof(vector). */
  for (unsigned int bits = 64; bits <= 256; bits = bits == 64 ? 160 : bits == 160 ? 256 : 257) {
    for (int tail = 0; tail < 2; ++tail) {
      guarded a = guard(bits / 8, tail), b = guard(bits / 8, tail), z = guard(bits / 8, tail);
      memset(a.data, 0xff, bits / 8); memset(b.data, 0xaa, bits / 8);
#define GF(BITS, TYPE) \
      if (bits == BITS) { \
        TYPE (*f)(TYPE, TYPE) = symbol(h, "bf" #BITS "_mul"); \
        TYPE result = f(bf##BITS##_load(a.data), bf##BITS##_load(b.data)); \
        bf##BITS##_store(z.data, result); \
        bf##BITS##_store(a.data, f(bf##BITS##_load(a.data), bf##BITS##_load(b.data))); \
        assert(!memcmp(a.data, z.data, bits / 8)); \
      }
      GF(64, bf64_t)
      GF(160, bf160_t)
      GF(256, bf256_t)
#undef GF
      release(a); release(b); release(z);
    }
  }
  puts("PASS guard pages, exact-width loads/stores, alias, integer API AAPCS64");
  return 0;
}
