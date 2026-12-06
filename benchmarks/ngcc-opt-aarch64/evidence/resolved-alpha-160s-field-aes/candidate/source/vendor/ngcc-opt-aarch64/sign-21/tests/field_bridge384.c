/* SPDX-License-Identifier: MIT */
#include "fields.h"
#include "instances.h"
#include "universal_hashing.h"
#include <dlfcn.h>
#include <stddef.h>
#include <stdint.h>

static void* module;
int pqf_open(const char* path) {
  module = dlopen(path, RTLD_NOW | RTLD_LOCAL);
  return module ? 0 : -1;
}
size_t pqf_field_size(void) { return sizeof(bf384_t); }
unsigned int pqf_hash_b(void) { return UNIVERSAL_HASH_B; }
int pqf_mul(unsigned int kind, const uint8_t* a, const uint8_t* b, uint8_t* out) {
  const bf384_t x = bf384_load(a);
  bf384_t z;
  if (kind == 0) {
    bf384_t (*f)(bf384_t, bf384_t) = dlsym(module, "bf384_mul");
    if (!f) return -1;
    z = f(x, bf384_load(b));
  } else if (kind == 1) {
    bf384_t (*f)(bf384_t, bf64_t) = dlsym(module, "bf384_mul_64");
    if (!f) return -1;
    z = f(x, bf64_load(b));
  } else if (kind == 2) {
    bf384_t (*f)(bf384_t, bf128_t) = dlsym(module, "bf384_mul_128");
    if (!f) return -1;
    z = f(x, bf128_load(b));
  } else return -2;
  bf384_store(out, z);
  return 0;
}
int pqf_raw(unsigned int narrow, const uint8_t* a, const uint8_t* b, uint8_t* out) {
  void (*f)(uint8_t*, const uint8_t*, const uint8_t*) =
      dlsym(module, narrow ? "pqf_gf384_mul64" : "pqf_gf384_mul");
  if (!f) return -1;
  f(out, a, b);
  return 0;
}
int pqf_vole(uint8_t* out, const uint8_t* sd, const uint8_t* x,
             unsigned int ell, unsigned int degree) {
  void (*f)(uint8_t*, const uint8_t*, const uint8_t*, unsigned int, uint32_t, unsigned int) =
      dlsym(module, "vole_hash_with_degree");
  if (!f) return -1;
  f(out, sd, x, ell, 384, degree);
  return 0;
}
/* v is row-major [count][lanes][48]; x1 is [lanes][48].
 * A raised update ignores lane zero exactly as the exported API does.
 */
int pqf_zk(uint8_t* out, const uint8_t* sd, const uint8_t* v, const uint8_t* x1,
           unsigned int count, unsigned int lanes, const uint8_t* raised) {
  if (lanes == 1) {
    zk_hash_384_ctx c;
    void (*init)(zk_hash_384_ctx*, const uint8_t*) = dlsym(module, "zk_hash_384_init");
    void (*update)(zk_hash_384_ctx*, bf384_t) = dlsym(module, "zk_hash_384_update");
    void (*finish)(uint8_t*, zk_hash_384_ctx*, bf384_t) = dlsym(module, "zk_hash_384_finalize");
    if (!init || !update || !finish) return -1;
    init(&c, sd);
    for (unsigned int i = 0; i < count; ++i) update(&c, bf384_load(v + i * 48));
    finish(out, &c, bf384_load(x1));
  } else if (lanes == 2) {
    zk_hash_384_2_ctx c;
    void (*init)(zk_hash_384_2_ctx*, const uint8_t*) = dlsym(module, "zk_hash_384_2_init");
    void (*update)(zk_hash_384_2_ctx*, bf384_t, bf384_t) = dlsym(module, "zk_hash_384_2_update");
    void (*raise)(zk_hash_384_2_ctx*, bf384_t) = dlsym(module, "zk_hash_384_2_raise_and_update");
    void (*finish)(uint8_t*, uint8_t*, zk_hash_384_2_ctx*, bf384_t, bf384_t) =
        dlsym(module, "zk_hash_384_2_finalize");
    if (!init || !update || !raise || !finish) return -1;
    init(&c, sd);
    for (unsigned int i = 0; i < count; ++i) {
      const uint8_t* row = v + i * 96;
      if (raised[i]) raise(&c, bf384_load(row + 48));
      else update(&c, bf384_load(row), bf384_load(row + 48));
    }
    finish(out, out + 48, &c, bf384_load(x1), bf384_load(x1 + 48));
  } else if (lanes == 3) {
    zk_hash_384_3_ctx c;
    void (*init)(zk_hash_384_3_ctx*, const uint8_t*) = dlsym(module, "zk_hash_384_3_init");
    void (*update)(zk_hash_384_3_ctx*, bf384_t, bf384_t, bf384_t) =
        dlsym(module, "zk_hash_384_3_update");
    void (*raise)(zk_hash_384_3_ctx*, bf384_t, bf384_t) =
        dlsym(module, "zk_hash_384_3_raise_and_update");
    void (*finish)(uint8_t*, uint8_t*, uint8_t*, zk_hash_384_3_ctx*, bf384_t, bf384_t, bf384_t) =
        dlsym(module, "zk_hash_384_3_finalize");
    if (!init || !update || !raise || !finish) return -1;
    init(&c, sd);
    for (unsigned int i = 0; i < count; ++i) {
      const uint8_t* row = v + i * 144;
      if (raised[i]) raise(&c, bf384_load(row + 48), bf384_load(row + 96));
      else update(&c, bf384_load(row), bf384_load(row + 48), bf384_load(row + 96));
    }
    finish(out, out + 48, out + 96, &c, bf384_load(x1), bf384_load(x1 + 48), bf384_load(x1 + 96));
  } else return -2;
  return 0;
}
