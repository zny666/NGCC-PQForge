/* BRQC field ABI, serialization and sampling are unchanged. */
#include "gf2_core_rvv.inc"

static uint8_t rbc_init_field = 0;
uint64_t RBC_ELT_SQR_TABLE[256];

void rbc_field_init(void) {
  if (rbc_init_field == 0) {
    memset(RBC_ELT_SQR_TABLE, 0, sizeof(RBC_ELT_SQR_TABLE));
    for (size_t i = 0; i < 256; ++i)
      for (size_t j = 0; j < 8; ++j)
        RBC_ELT_SQR_TABLE[i] ^= ((i >> j) & 1u) << (2 * j);
    rbc_init_field = 1;
  }
}

void rbc_elt_set_zero(rbc_elt o) { memset(o, 0, sizeof(rbc_elt)); }
void rbc_elt_set_one(rbc_elt o) { rbc_elt_set_zero(o); o[0] = 1; }
void rbc_elt_set(rbc_elt o, const rbc_elt e) {
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i) o[i] = e[i];
}
void rbc_elt_set_mask1(rbc_elt o, const rbc_elt a, const rbc_elt b, uint32_t mask) {
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i)
    o[i] = mask * a[i] + (1 - mask) * b[i];
}
void rbc_elt_set_mask2(rbc_elt o1, rbc_elt o2, const rbc_elt e, uint32_t mask) {
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i) {
    o1[i] = mask * e[i] + (1 - mask) * o1[i];
    o2[i] = mask * e[i] + (1 - mask) * o2[i];
  }
}
void rbc_elt_set_from_uint64(rbc_elt o, const uint64_t *e) { rbc_elt_set(o, e); }
void rbc_elt_set_random(random_source *ctx, rbc_elt o) {
  uint8_t random[RBC_ELT_UINT8_SIZE];
  rbc_elt_set_zero(o);
  random_source_get_bytes(ctx, random, sizeof(random));
  random[sizeof(random) - 1] &= RBC_ELT_MASK;
  memcpy(o, random, sizeof(random));
}
uint8_t rbc_elt_is_zero(const rbc_elt e) {
  uint64_t acc = 0;
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i) acc |= e[i];
  return acc == 0;
}
uint8_t rbc_elt_is_equal_to(const rbc_elt a, const rbc_elt b) {
  uint64_t acc = 0;
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i) acc |= a[i] ^ b[i];
  return acc == 0;
}
uint8_t rbc_elt_is_greater_than(const rbc_elt a, const rbc_elt b) {
  int8_t result = 0, flag = 0, tmp = 0;
  for (int i = RBC_ELT_SIZE - 1; i >= 0; --i) {
    tmp = a[i] > b[i];
    result = (tmp && !flag) || (flag && result);
    if (i != 0) {
      flag = tmp || flag;
      tmp = a[i] < b[i];
      flag = tmp || flag;
    }
  }
  return result;
}
int32_t rbc_elt_get_degree(const rbc_elt e) {
  int64_t result = -1;
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i) {
    int64_t index = e[i] ? 63 - __builtin_clzll(e[i]) : 0;
    int64_t mask = e[i] != 0;
    result = mask * (index + 64 * i) + (1 - mask) * result;
  }
  return result;
}
uint8_t rbc_elt_get_coefficient(const rbc_elt e, uint32_t index) {
  uint64_t w = 0;
  /* Preserve reference oblivious limb selection, including out-of-range zero. */
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i)
    w |= (UINT64_C(0) - (uint64_t)(i == (index >> 6))) & e[i];
  return (w >> (index & 63)) & 1;
}
void rbc_elt_set_coefficient_vartime(rbc_elt o, uint32_t index, uint8_t bit) {
  o[index / 64] |= (uint64_t)bit << (index % 64);
}
void rbc_elt_add(rbc_elt o, const rbc_elt a, const rbc_elt b) {
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i) o[i] = a[i] ^ b[i];
}
void rbc_elt_ur_set(rbc_elt_ur o, const rbc_elt_ur e) {
  for (unsigned i = 0; i < RBC_ELT_UR_SIZE; ++i) o[i] = e[i];
}
void rbc_elt_ur_set_zero(rbc_elt_ur o) { memset(o, 0, sizeof(rbc_elt_ur)); }
void rbc_elt_ur_set_from_uint64(rbc_elt_ur o, const uint64_t *e) { rbc_elt_ur_set(o, e); }
void rbc_elt_ur_mul(rbc_elt_ur o, const rbc_elt a, const rbc_elt b) {
  rbc_elt_ur t;
  pqf_mul_raw(t, a, b);
  rbc_elt_ur_set(o, t);
}
void rbc_elt_ur_sqr(rbc_elt_ur o, const rbc_elt a) {
  rbc_elt_ur t;
  pqf_sqr_raw(t, a);
  rbc_elt_ur_set(o, t);
}
void rbc_elt_reduce(rbc_elt o, const rbc_elt_ur e) { pqf_reduce(o, e); }
void rbc_elt_mul(rbc_elt o, const rbc_elt a, const rbc_elt b) { pqf_mul(o, a, b); }
void rbc_elt_sqr(rbc_elt o, const rbc_elt a) { pqf_sqr(o, a); }
void rbc_elt_inv(rbc_elt o, const rbc_elt a) { pqf_inv(o, a); }
void rbc_elt_nth_root(rbc_elt o, const rbc_elt e, uint32_t n) {
  uint32_t exp = n * (RBC_FIELD_M - 1) % RBC_FIELD_M;
  if (exp == 0) { rbc_elt_set(o, e); return; }
  pqf_pow2(o, e, exp);
}
void rbc_elt_to_string(uint8_t *str, const rbc_elt e) {
  uint32_t bytes = RBC_FIELD_M / 8;
  memset(str, 0, RBC_ELT_UINT8_SIZE);
  memcpy(str, e, bytes);
  /* Reference reverses the remaining top coefficients. */
  for (size_t j = 1; j <= RBC_FIELD_M % 8; ++j)
    str[bytes] |= rbc_elt_get_coefficient(e, RBC_FIELD_M - j) << (j - 1);
}
void rbc_elt_from_string(rbc_elt e, const uint8_t *str) {
  uint32_t bytes = RBC_FIELD_M / 8;
  rbc_elt_set_zero(e);
  memcpy(e, str, bytes);
  for (size_t j = 1; j <= RBC_FIELD_M % 8; ++j)
    rbc_elt_set_coefficient_vartime(e, RBC_FIELD_M - j, (str[bytes] >> (j - 1)) & 1);
}
void rbc_elt_print(const rbc_elt e) {
  printf("[");
  for (unsigned i = 0; i < RBC_ELT_SIZE; ++i) printf(" %16" PRIx64, e[i]);
  printf(" ]");
}
void rbc_elt_ur_print(const rbc_elt_ur e) {
  printf("[");
  for (unsigned i = 0; i < RBC_ELT_UR_SIZE; ++i) printf(" %16" PRIx64, e[i]);
  printf(" ]");
}
