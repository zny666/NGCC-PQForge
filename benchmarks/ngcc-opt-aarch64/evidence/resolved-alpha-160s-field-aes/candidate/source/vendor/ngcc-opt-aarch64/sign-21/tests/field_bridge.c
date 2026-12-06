/* SPDX-License-Identifier: MIT */
#include "fields.h"
#include <dlfcn.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

static void* module;
int pqf_open(const char* path) {
  module = dlopen(path, RTLD_NOW | RTLD_LOCAL);
  return module ? 0 : -1;
}
size_t pqf_field_size(unsigned int bits) {
  switch (bits) {
  case 64: return sizeof(bf64_t);
  case 128: return sizeof(bf128_t);
  case 160: return sizeof(bf160_t);
  case 192: return sizeof(bf192_t);
  case 256: return sizeof(bf256_t);
  case 384: return sizeof(bf384_t);
  case 512: return sizeof(bf512_t);
  case 576: return sizeof(bf576_t);
  case 768: return sizeof(bf768_t);
  default: return 0;
  }
}
int pqf_mul(unsigned int bits, int narrow, const uint8_t* a, const uint8_t* b, uint8_t* out) {
  if (!module) return -1;
  if (bits == 64) {
    bf64_t (*f)(bf64_t, bf64_t) = dlsym(module, "bf64_mul");
    if (!f) return -1;
    bf64_store(out, f(bf64_load(a), bf64_load(b)));
    return 0;
  }
#define FIELD(BITS, TYPE) \
  if (bits == BITS) { \
    TYPE x = bf##BITS##_load(a), z; \
    if (narrow) { \
      TYPE (*f)(TYPE, bf64_t) = dlsym(module, "bf" #BITS "_mul_64"); \
      if (!f) return -1; \
      z = f(x, bf64_load(b)); \
    } else { \
      TYPE (*f)(TYPE, TYPE) = dlsym(module, "bf" #BITS "_mul"); \
      if (!f) return -1; \
      z = f(x, bf##BITS##_load(b)); \
    } \
    bf##BITS##_store(out, z); \
    if (BITS == 160) { \
      uint8_t raw[sizeof(z)]; memcpy(raw, &z, sizeof(z)); \
      for (size_t i = 20; i < sizeof(z); ++i) if (raw[i]) return -2; \
    } \
    return 0; \
  }
  FIELD(128, bf128_t)
  FIELD(160, bf160_t)
  FIELD(192, bf192_t)
  FIELD(256, bf256_t)
#undef FIELD
#define WIDE(BITS, TYPE) \
  if (bits == BITS && !narrow) { \
    TYPE (*f)(TYPE, TYPE) = dlsym(module, "bf" #BITS "_mul"); \
    if (!f) return -1; \
    TYPE z = f(bf##BITS##_load(a), bf##BITS##_load(b)); \
    bf##BITS##_store(out, z); \
    return 0; \
  }
  WIDE(384, bf384_t)
  WIDE(512, bf512_t)
#undef WIDE
  /* The real APIs have a restricted rhs; no full-width multiplier exists. */
  if (bits == 576 && !narrow) {
    bf576_t (*f)(bf576_t, bf192_t) = dlsym(module, "bf576_mul_192");
    if (!f) return -1;
    bf576_store(out, f(bf576_load(a), bf192_load(b)));
    return 0;
  }
  if (bits == 768 && !narrow) {
    bf768_t (*f)(bf768_t, bf256_t) = dlsym(module, "bf768_mul_256");
    if (!f) return -1;
    bf768_store(out, f(bf768_load(a), bf256_load(b)));
    return 0;
  }
  return -1;
}
