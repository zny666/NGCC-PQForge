/* SPDX-License-Identifier: MIT. Parent-only deferred executable. */
#include "fields.h"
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
typedef struct { uint8_t* map; uint8_t* data; size_t bytes; } guarded;
static guarded guard(size_t n, int tail) {
  const size_t page = (size_t)sysconf(_SC_PAGESIZE);
  const size_t body = ((n ? n : 1) + page - 1) / page * page;
  guarded g = {mmap(NULL, body + 2 * page, PROT_READ | PROT_WRITE,
                    MAP_PRIVATE | MAP_ANON, -1, 0), NULL, body + 2 * page};
  assert(g.map != MAP_FAILED);
  assert(mprotect(g.map, page, PROT_NONE) == 0);
  assert(mprotect(g.map + page + body, page, PROT_NONE) == 0);
  g.data = g.map + page + (tail ? body - n : 0);
  return g;
}
static void release(guarded g) { assert(munmap(g.map, g.bytes) == 0); }
static void* symbol(void* module, const char* name) {
  void* p = dlsym(module, name);
  if (!p) { fprintf(stderr, "missing %s\n", name); exit(2); }
  return p;
}
int main(int argc, char** argv) {
  const char* gate = getenv("PQF_PARENT_RUNTIME_GATE");
  if (argc != 3 || strcmp(argv[1], "--runtime-authorized") ||
      !gate || strcmp(gate, "resolved384-parent-authorized")) {
    fputs("runtime forbidden: parent gate required\n", stderr);
    return 2;
  }
  _Static_assert(sizeof(bf384_t) == 48, "BF384 ABI changed");
  assert(pqf_abi_probe((void*)pqf_abi_bad_x19, 0, 0, 0, 0, 0, 0));
  assert(pqf_abi_probe((void*)pqf_abi_bad_d8, 0, 0, 0, 0, 0, 0));
  void* module = dlopen(argv[2], RTLD_NOW | RTLD_LOCAL);
  assert(module);
  bf384_t (*full)(bf384_t, bf384_t) = symbol(module, "bf384_mul");
  bf384_t (*narrow)(bf384_t, bf64_t) = symbol(module, "bf384_mul_64");
  bf384_t (*mul128)(bf384_t, bf128_t) = symbol(module, "bf384_mul_128");
  for (int tail = 0; tail < 2; ++tail) {
    for (unsigned int kind = 0; kind < 3; ++kind) {
      const size_t bn = kind == 0 ? 48 : kind == 1 ? 8 : 16;
      guarded a = guard(48, tail), b = guard(bn, tail), out = guard(48, tail);
      memset(a.data, 0xff, 48); memset(b.data, 0xaa, bn);
      const bf384_t lhs = bf384_load(a.data);
      bf384_t result = kind == 0 ? full(lhs, bf384_load(b.data)) :
                       kind == 1 ? narrow(lhs, bf64_load(b.data)) :
                                   mul128(lhs, bf128_load(b.data));
      bf384_store(out.data, result);
      uint8_t expected[48]; memcpy(expected, out.data, 48);
      if (kind < 2) {
        void (*raw)(uint8_t*, const uint8_t*, const uint8_t*) =
            symbol(module, kind ? "pqf_gf384_mul64" : "pqf_gf384_mul");
        raw(out.data, a.data, b.data);
        assert(!memcmp(out.data, expected, 48));
        assert(!pqf_abi_probe((void*)raw, (uintptr_t)out.data, (uintptr_t)a.data,
                              (uintptr_t)b.data, 0, 0, 0));
        raw(a.data, a.data, b.data);
        assert(!memcmp(a.data, expected, 48));
        /* rhs/output overlap uses 48 writable bytes but only bn input bytes. */
        guarded alias = guard(48, tail);
        memset(a.data, 0xff, 48); memset(alias.data, 0xaa, bn);
        raw(alias.data, a.data, alias.data);
        assert(!memcmp(alias.data, expected, 48));
        release(alias);
      }
      release(a); release(b); release(out);
    }
    void (*vole)(uint8_t*, const uint8_t*, const uint8_t*, unsigned int, uint32_t, unsigned int) =
        symbol(module, "vole_hash_with_degree");
    const unsigned int lengths[] = {1, 7, 8, 9, 63, 64, 65, 383, 384, 385, 32760, 32768, 32776};
    for (unsigned int degree = 1; degree <= 4; ++degree) {
      for (size_t j = 0; j < sizeof(lengths) / sizeof(lengths[0]); ++j) {
        const unsigned int ell = lengths[j], first = ell + (degree - 1) * 384;
        guarded sd = guard(248, tail), x = guard(first / 8 + 50, tail), out = guard(50, tail);
        memset(sd.data, 0x53, 248); memset(x.data, 0xa7, first / 8 + 50);
        vole(out.data, sd.data, x.data, ell, 384, degree);
        assert(!pqf_abi_probe((void*)vole, (uintptr_t)out.data, (uintptr_t)sd.data,
                              (uintptr_t)x.data, ell, 384, degree));
        release(sd); release(x); release(out);
      }
    }
  }
  puts("PASS GF384 guard pages, retained128, raw aliases, AAPCS64 negative controls");
  return 0;
}
