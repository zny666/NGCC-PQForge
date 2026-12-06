/* SPDX-License-Identifier: MIT
 * Measure the public, header-typed APIs in an actual production module.
 * Each process loads exactly one module; dlsym is outside timed intervals.
 */
#include "fields.h"
#include "universal_hashing.h"
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static bf384_t (*mul)(bf384_t, bf384_t);
static bf384_t (*mul64)(bf384_t, bf64_t);
static bf384_t (*mul128)(bf384_t, bf128_t);
static void (*vole)(uint8_t*, const uint8_t*, const uint8_t*, unsigned int,
                    uint32_t, unsigned int);
static void (*init1)(zk_hash_384_ctx*, const uint8_t*);
static void (*update1)(zk_hash_384_ctx*, bf384_t);
static void (*final1)(uint8_t*, zk_hash_384_ctx*, bf384_t);
static void (*init2)(zk_hash_384_2_ctx*, const uint8_t*);
static void (*update2)(zk_hash_384_2_ctx*, bf384_t, bf384_t);
static void (*final2)(uint8_t*, uint8_t*, zk_hash_384_2_ctx*, bf384_t, bf384_t);
static void (*init3)(zk_hash_384_3_ctx*, const uint8_t*);
static void (*update3)(zk_hash_384_3_ctx*, bf384_t, bf384_t, bf384_t);
static void (*final3)(uint8_t*, uint8_t*, uint8_t*, zk_hash_384_3_ctx*,
                      bf384_t, bf384_t, bf384_t);
static uint8_t seed[248], input[610], out[144], lhs[48], rhs[48], narrow[48];
static bf384_t a, b, n, v[32][3], x[3];
static bf64_t b64;
static bf128_t b128;
static volatile unsigned int sink;

static void* required(void* module, const char* name) {
  void* p = dlsym(module, name);
  if (!p) { fprintf(stderr, "missing symbol: %s\n", name); exit(2); }
  return p;
}

static double now(clockid_t clock) {
  struct timespec t;
  if (clock_gettime(clock, &t)) exit(3);
  return (double)t.tv_sec * 1e9 + t.tv_nsec;
}

static void call(unsigned int operation) {
  if (operation == 0) bf384_store(out, mul(a, b));
  else if (operation == 1)
    bf384_store(out, mul64 ? mul64(a, b64) : mul(a, n));
  else if (operation == 2) bf384_store(out, mul128(a, b128));
  else if (operation == 3) vole(out, seed, input, 4096, 384, 2);
  else if (operation == 4) {
    zk_hash_384_ctx c;
    init1(&c, seed);
    for (unsigned int i = 0; i < 32; ++i) update1(&c, v[i][0]);
    final1(out, &c, x[0]);
  } else if (operation == 5) {
    zk_hash_384_2_ctx c;
    init2(&c, seed);
    for (unsigned int i = 0; i < 32; ++i) update2(&c, v[i][0], v[i][1]);
    final2(out, out + 48, &c, x[0], x[1]);
  } else {
    zk_hash_384_3_ctx c;
    init3(&c, seed);
    for (unsigned int i = 0; i < 32; ++i) update3(&c, v[i][0], v[i][1], v[i][2]);
    final3(out, out + 48, out + 96, &c, x[0], x[1], x[2]);
  }
  sink ^= out[0];
}

int main(int argc, char** argv) {
  if (argc != 5) {
    fprintf(stderr, "usage: component-benchmark MODULE OP REPETITIONS SAMPLES\n");
    return 1;
  }
  unsigned int operation = (unsigned int)strtoul(argv[2], NULL, 10);
  unsigned long repetitions = strtoul(argv[3], NULL, 10);
  unsigned int samples = (unsigned int)strtoul(argv[4], NULL, 10);
  if (operation > 6 || !repetitions || !samples) return 1;
  void* module = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
  if (!module) { fprintf(stderr, "%s\n", dlerror()); return 2; }
  mul = required(module, "bf384_mul");
  mul64 = dlsym(module, "bf384_mul_64"); /* Original zero-extension path. */
  mul128 = required(module, "bf384_mul_128");
  vole = required(module, "vole_hash_with_degree");
  init1 = required(module, "zk_hash_384_init");
  update1 = required(module, "zk_hash_384_update");
  final1 = required(module, "zk_hash_384_finalize");
  init2 = required(module, "zk_hash_384_2_init");
  update2 = required(module, "zk_hash_384_2_update");
  final2 = required(module, "zk_hash_384_2_finalize");
  init3 = required(module, "zk_hash_384_3_init");
  update3 = required(module, "zk_hash_384_3_update");
  final3 = required(module, "zk_hash_384_3_finalize");
  for (size_t i = 0; i < sizeof(seed); ++i) seed[i] = (uint8_t)(i * 29 + 7);
  for (size_t i = 0; i < sizeof(input); ++i) input[i] = (uint8_t)(i * 17 + 11);
  for (size_t i = 0; i < 48; ++i) {
    lhs[i] = (uint8_t)(i * 31 + 19); rhs[i] = (uint8_t)(i * 43 + 23);
  }
  memcpy(narrow, rhs, 8);
  a = bf384_load(lhs); b = bf384_load(rhs); n = bf384_load(narrow);
  b64 = bf64_load(rhs); b128 = bf128_load(rhs);
  for (unsigned int i = 0; i < 32; ++i)
    for (unsigned int lane = 0; lane < 3; ++lane) {
      uint8_t bytes[48];
      for (unsigned int j = 0; j < 48; ++j)
        bytes[j] = (uint8_t)(i * 13 + lane * 41 + j * 7 + 3);
      v[i][lane] = bf384_load(bytes);
    }
  for (unsigned int lane = 0; lane < 3; ++lane) x[lane] = v[31][lane];
  for (unsigned int i = 0; i < 8; ++i) call(operation);
  for (unsigned int sample = 0; sample < samples; ++sample) {
    double cpu_start = now(CLOCK_PROCESS_CPUTIME_ID);
    double wall_start = now(CLOCK_MONOTONIC_RAW);
    for (unsigned long i = 0; i < repetitions; ++i) call(operation);
    double wall = now(CLOCK_MONOTONIC_RAW) - wall_start;
    double cpu = now(CLOCK_PROCESS_CPUTIME_ID) - cpu_start;
    size_t bytes = operation == 3 ? 50 : operation == 5 ? 96 : operation == 6 ? 144 : 48;
    printf("{\"wall_total_ns\":%.0f,\"cpu_total_ns\":%.0f,\"output_hex\":\"", wall, cpu);
    for (size_t i = 0; i < bytes; ++i) printf("%02x", out[i]);
    printf("\"}\n");
  }
  return dlclose(module) ? 2 : 0;
}
