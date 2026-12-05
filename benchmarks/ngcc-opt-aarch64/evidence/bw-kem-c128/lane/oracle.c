#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "params.h"
#include "reduce.h"
#include "ntt.h"
#include "candidate/project/vendor/ngcc-opt-aarch64/kem-08/glue/BW_KEM_C128/ntt.c"

static int16_t wrap(int64_t x) {
  unsigned u = (unsigned)x & 65535u;
  return u < 32768 ? (int16_t)u : (int16_t)((int)u - 65536);
}
static int64_t floor_div(int64_t x, int64_t d) {
  return x >= 0 ? x / d : -((-x + d - 1) / d);
}
static int16_t mul(int16_t a, int16_t b) {
  int64_t p = (int64_t)a * b;
  /* q^-1 mod 65536, computed with unsigned modular arithmetic. */
  int16_t low = wrap((p & 65535) * 62209);
  return wrap(floor_div(p - (int64_t)low * 3329, 65536));
}
static int16_t red(int16_t a) {
  int64_t quotient = floor_div((int64_t)a + 1664, 3329);
  return wrap(a - quotient * 3329);
}
static void model(int16_t *r, int inverse) {
  unsigned k = inverse ? 127 : 1;
  for (unsigned len = inverse ? 2 : 128; inverse ? len <= 128 : len >= 2;
       len = inverse ? len * 2 : len / 2) {
    for (unsigned start = 0; start < 256; start += 2 * len) {
      int16_t z = zetas[k];
      k = inverse ? k - 1 : k + 1;
      for (unsigned j = start; j < start + len; j++) {
        int16_t a = r[j], b = r[j+len];
        if (inverse) {
          r[j] = red(wrap((int)a+b));
          r[j+len] = mul(z, wrap((int)b-a));
        } else {
          int16_t t = mul(z, b);
          r[j] = wrap((int)a+t);
          r[j+len] = wrap((int)a-t);
        }
      }
    }
  }
  if (inverse)
    for (unsigned j = 0; j < 256; j++) r[j] = mul(r[j], 1441);
}
static void base_model(int16_t *r, const int16_t *a, const int16_t *b, int16_t z) {
  int16_t x = mul(a[0], b[0]), y = mul(a[1], b[1]);
  r[0] = wrap((int)mul(y,z) + x);
  r[1] = wrap((int)mul(wrap((int)a[0]+a[1]),wrap((int)b[0]+b[1])) - x - y);
}
static int modq(int64_t a) {
  int r = a % 3329; return r < 0 ? r + 3329 : r;
}
int main(void) {
  uint32_t state = 1;
  unsigned cases = 0;
  for (unsigned offset = 0; offset < 8; offset++) {
    for (unsigned trial = 0; trial < 1000; trial++) {
      int16_t storage[288], expected[256];
      for (unsigned i = 0; i < 288; i++) storage[i] = 12345;
      int16_t *r = storage + 8 + offset;
      for (unsigned i = 0; i < 256; i++) {
        state = state * 1664525u + 1013904223u;
        r[i] = trial < 4 ? (int16_t[]){-32768,32767,-3329,3329}[trial] :
               trial < 500 ? (int16_t)((int)(state % 6659) - 3329) : wrap(state);
      }
      for (int inv = 0; inv < 2; inv++) {
        memcpy(expected, r, sizeof expected);
        model(expected, inv);
        if (inv) invntt(r); else ntt(r);
        assert(!memcmp(expected, r, sizeof expected));
        for (unsigned i = 0; i < 8 + offset; i++) assert(storage[i] == 12345);
        for (unsigned i = 264 + offset; i < 288; i++) assert(storage[i] == 12345);
        cases++;
      }
    }
  }
  for (int a = -32768; a <= 32767; a++) {
    assert(centered(a) == red(a));
    int16_t v[8]; for (int j = 0; j < 8; j++) v[j] = a;
    vst1q_s16(v, centered8(vld1q_s16(v)));
    for (int j = 0; j < 8; j++) assert(v[j] == red(a));
  }
  unsigned bases = 0;
  for (unsigned trial = 0; trial < 10000; trial++) {
    for (unsigned alias = 0; alias < 3; alias++) {
      int16_t actual[6], expected[6];
      for (unsigned j = 0; j < 6; j++) {
        state = state * 1664525u + 1013904223u;
        actual[j] = wrap(state);
      }
      memcpy(expected,actual,sizeof actual);
      unsigned dst = alias == 0 ? 4 : alias == 1 ? 0 : 2;
      int16_t z = zetas[trial % 128];
      base_model(expected+dst,expected,expected+2,z);
      basemul(actual+dst,actual,actual+2,z);
      assert(!memcmp(expected,actual,sizeof actual));
      bases++;
    }
  }
  for (unsigned trial = 0; trial < 32; trial++) {
    int16_t a[256], b[256], x[256], y[256], product[256];
    int64_t schoolbook[256] = {0};
    for (unsigned j = 0; j < 256; j++) {
      state = state * 1664525u + 1013904223u; a[j] = state % 3329;
      state = state * 1664525u + 1013904223u; b[j] = state % 3329;
    }
    for (unsigned i = 0; i < 256; i++)
      for (unsigned j = 0; j < 256; j++) {
        unsigned k = i+j;
        schoolbook[k%256] += (k < 256 ? 1 : -1) * (int64_t)a[i]*b[j];
      }
    memcpy(x,a,sizeof x); memcpy(y,b,sizeof y); ntt(x); ntt(y);
    for (unsigned i = 0; i < 64; i++) {
      basemul(product+4*i,x+4*i,y+4*i,zetas[64+i]);
      basemul(product+4*i+2,x+4*i+2,y+4*i+2,-zetas[64+i]);
    }
    invntt(product);
    for (unsigned j = 0; j < 256; j++) assert(modq(product[j]) == modq(schoolbook[j]));
  }
  printf("PASS %u exact NTT/inverse cases; 8 legal alignments, in-place alias, guards; exhaustive 65536 Barrett inputs; %u exact basemul cases including r=a and r=b sequential aliases; 32 independent schoolbook negacyclic products mod 3329.\n", cases,bases);
  return cases != 16000;
}
