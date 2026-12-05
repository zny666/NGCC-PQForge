#include "fields.h"
#include <assert.h>
#include <dlfcn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

typedef bf160_t (*mul_fn)(bf160_t, bf160_t);
typedef bf160_t (*mul64_fn)(bf160_t, bf64_t);
static mul_fn mul[2];
static mul64_fn mul64[2];
static unsigned long cases;
static uint64_t state = UINT64_C(0x47d5e193ab026f81);

static uint64_t random64(void) {
  state ^= state << 13;
  state ^= state >> 7;
  state ^= state << 17;
  return state;
}

/* Coefficient convolution followed by polynomial long division, not xtime. */
static bf160_t oracle(bf160_t a, bf160_t b) {
  unsigned char coefficients[320] = {0};
  for (unsigned i = 0; i < 160; ++i)
    if ((BF_VALUE(a, i / 64) >> (i % 64)) & 1)
      for (unsigned j = 0; j < 160; ++j)
        coefficients[i + j] ^= (BF_VALUE(b, j / 64) >> (j % 64)) & 1;
  for (int i = 318; i >= 160; --i) {
    if (!coefficients[i]) continue;
    coefficients[i] = 0;
    coefficients[i - 160] ^= 1;
    coefficients[i - 158] ^= 1;
    coefficients[i - 157] ^= 1;
    coefficients[i - 155] ^= 1;
  }
  bf160_t r = BF160C(0, 0, 0);
  for (unsigned i = 0; i < 160; ++i)
    BF_VALUE(r, i / 64) |= (uint64_t)coefficients[i] << (i % 64);
  return r;
}

static void check(bf160_t a, bf160_t b) {
  bf160_t expected = oracle(a, b);
  bf160_t expected64 = oracle(a, bf160_from_bf64(BF_VALUE(b, 0)));
  for (unsigned side = 0; side < 2; ++side) {
    bf160_t actual = mul[side](a, b);
    assert(!memcmp(&actual, &expected, sizeof(actual)));
    actual = mul64[side](a, BF_VALUE(b, 0));
    assert(!memcmp(&actual, &expected64, sizeof(actual)));
    bf160_t alias = a;
    alias = mul[side](alias, b);
    assert(!memcmp(&alias, &expected, sizeof(alias)));
    alias = b;
    alias = mul[side](a, alias);
    assert(!memcmp(&alias, &expected, sizeof(alias)));
  }
  ++cases;
}

int main(int argc, char **argv) {
  assert(argc == 3);
  for (unsigned side = 0; side < 2; ++side) {
    void *lib = dlopen(argv[side + 1], RTLD_NOW | RTLD_LOCAL);
    if (!lib) { fprintf(stderr, "%s\n", dlerror()); return 1; }
    mul[side] = (mul_fn)dlsym(lib, "bf160_mul");
    mul64[side] = (mul64_fn)dlsym(lib, "bf160_mul_64");
    assert(mul[side] && mul64[side]);
  }
  for (unsigned i = 0; i < 160; ++i) {
    bf160_t a = BF160C(0, 0, 0);
    BF_VALUE(a, i / 64) = UINT64_C(1) << (i % 64);
    for (unsigned j = 0; j < 160; ++j) {
      bf160_t b = BF160C(0, 0, 0);
      BF_VALUE(b, j / 64) = UINT64_C(1) << (j % 64);
      check(a, b);
    }
  }
  for (unsigned i = 0; i < 1004; ++i) {
    bf160_t a = BF160C(0, 0, 0), b = BF160C(0, 0, 0);
    for (unsigned j = 0; j < 3; ++j) {
      BF_VALUE(a, j) = random64();
      BF_VALUE(b, j) = random64();
    }
#if defined(HAVE_ATTR_VECTOR_SIZE)
    BF_VALUE(a, 3) = random64();
    BF_VALUE(b, 3) = random64();
#endif
    if (i == 0) a = bf160_zero();
    if (i == 1) b = bf160_zero();
    if (i == 2) a = bf160_one();
    if (i == 3) b = bf160_one();
    check(a, b);
  }
  const size_t page = (size_t)sysconf(_SC_PAGESIZE);
  unsigned char *memory = mmap(NULL, 3 * page, PROT_NONE, MAP_PRIVATE | MAP_ANON, -1, 0);
  assert(memory != MAP_FAILED);
  assert(!mprotect(memory + page, page, PROT_READ | PROT_WRITE));
  memset(memory + page, 0xa5, page);
  unsigned char *edge = memory + 2 * page - 20;
  bf160_t value = bf160_load(edge);
  check(value, value);
  bf160_store(edge, mul[1](value, value));
  for (size_t i = 0; i < page - 20; ++i) assert(memory[page + i] == 0xa5);
  assert(!munmap(memory, 3 * page));
  printf("{\"status\":\"pass\",\"oracle_cases\":%lu,\"monomial_pairs\":25600,"
         "\"random_boundary_cases\":1004,\"guard_page_cases\":1,"
         "\"multipliers_per_side\":2,\"assignment_aliases_per_case_per_side\":2,"
         "\"noncanonical_padding_tested\":true}\n", cases);
  return 0;
}
