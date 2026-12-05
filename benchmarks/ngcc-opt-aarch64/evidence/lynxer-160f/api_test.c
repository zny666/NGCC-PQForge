#include "link_sig.h"
#include <assert.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

typedef int (*seed_fn)(const unsigned char *, unsigned long long);
typedef struct {
  seed_fn seed;
  ngcc_sig_api_t api;
} module;
typedef struct {
  unsigned char pk[72], sk[72], sn[5833];
  unsigned long long pklen, sklen, snlen;
} outputs;

static unsigned long rejections;

static void guards(const outputs *o) {
  for (unsigned i = 0; i < 16; ++i) {
    assert(o->pk[i] == 0xa5 && o->pk[56 + i] == 0xa5);
    assert(o->sk[i] == 0xa5 && o->sk[56 + i] == 0xa5);
    assert(o->sn[i] == 0xa5 && o->sn[5817 + i] == 0xa5);
  }
}

int main(int argc, char **argv) {
  assert(argc == 3);
  module m[2];
  for (unsigned s = 0; s < 2; ++s) {
    void *handle = dlopen(argv[s + 1], RTLD_NOW | RTLD_LOCAL);
    if (!handle) { fprintf(stderr, "%s\n", dlerror()); return 1; }
    m[s].seed = (seed_fn)dlsym(handle, "ngcc_seed");
#define X(f, sym) m[s].api.f = (void *)dlsym(handle, sym); assert(m[s].api.f);
    NGCC_SIG_SYMBOLS
#undef X
    assert(m[s].seed);
    assert(m[s].api.get_pk_len_bytes() == 40 && m[s].api.get_sk_len_bytes() == 40);
    assert(m[s].api.get_sn_len_bytes() == 5801);
  }
  for (unsigned c = 0; c < 8; ++c) {
    unsigned char seed[64], msg[128];
    for (unsigned j = 0; j < sizeof(seed); ++j) seed[j] = (unsigned char)(c * 31 + j * 7);
    for (unsigned j = 0; j < sizeof(msg); ++j) msg[j] = (unsigned char)(c * 17 + j * 3);
    const unsigned lengths[4] = {0, 1, 56, 128};
    unsigned len = lengths[c % 4];
    outputs out[2];
    int failures[2][12];
    for (unsigned s = 0; s < 2; ++s) {
      memset(&out[s], 0xa5, sizeof(out[s]));
      outputs *o = &out[s];
      o->pklen = o->sklen = 40; o->snlen = 5801;
      assert(!m[s].seed(seed, sizeof(seed)));
      assert(!m[s].api.keygen(o->pk + 16, &o->pklen, o->sk + 16, &o->sklen));
      assert(!m[s].api.sign(o->sk + 16, o->sklen, len ? msg : NULL, len,
                            o->sn + 16, &o->snlen));
      assert(o->pklen == 40 && o->sklen == 40 && o->snlen == 5801);
      guards(o);
      ngcc_sig_api_t a = m[s].api;
      failures[s][0] = a.keygen(NULL, &o->pklen, o->sk + 16, &o->sklen);
      failures[s][1] = a.keygen(o->pk + 16, NULL, o->sk + 16, &o->sklen);
      failures[s][2] = a.sign(NULL, 40, msg, len, o->sn + 16, &o->snlen);
      failures[s][3] = a.sign(o->sk + 16, 39, msg, len, o->sn + 16, &o->snlen);
      failures[s][4] = a.sign(o->sk + 16, 41, msg, len, o->sn + 16, &o->snlen);
      failures[s][5] = a.sign(o->sk + 16, 40, NULL, 1, o->sn + 16, &o->snlen);
      failures[s][6] = a.verify(NULL, 40, o->sn + 16, 5801, msg, len);
      failures[s][7] = a.verify(o->pk + 16, 39, o->sn + 16, 5801, msg, len);
      failures[s][8] = a.verify(o->pk + 16, 40, o->sn + 16, 5800, msg, len);
      failures[s][9] = a.verify(o->pk + 16, 40, o->sn + 16, 5802, msg, len);
      failures[s][10] = a.verify(o->pk + 16, 40, o->sn + 16, 5801, NULL, 1);
      o->sn[16 + 5799] ^= 0x80;
      failures[s][11] = a.verify(o->pk + 16, 40, o->sn + 16, 5801, msg, len);
      o->sn[16 + 5799] ^= 0x80;
      guards(o);
      for (unsigned j = 0; j < 12; ++j) { assert(failures[s][j] != 0); ++rejections; }
    }
    assert(!memcmp(out[0].pk, out[1].pk, sizeof(out[0].pk)));
    assert(!memcmp(out[0].sk, out[1].sk, sizeof(out[0].sk)));
    assert(!memcmp(out[0].sn, out[1].sn, sizeof(out[0].sn)));
    assert(!memcmp(failures[0], failures[1], sizeof(failures[0])));
    for (unsigned signer = 0; signer < 2; ++signer) {
      for (unsigned verifier = 0; verifier < 2; ++verifier) {
        assert(!m[verifier].api.verify(out[signer].pk + 16, 40, out[signer].sn + 16,
                                       5801, len ? msg : NULL, len));
        if (len) {
          msg[0] ^= 0x80;
          assert(m[verifier].api.verify(out[signer].pk + 16, 40, out[signer].sn + 16,
                                        5801, msg, len) != 0);
          msg[0] ^= 0x80;
          ++rejections;
        }
      }
    }
    /* Subsequent signing binds unchanged DRNG consumption through failures. */
    for (unsigned s = 0; s < 2; ++s) {
      assert(!m[s].api.sign(out[s].sk + 16, 40, msg, len,
                            out[s].sn + 16, &out[s].snlen));
      guards(&out[s]);
    }
    assert(!memcmp(out[0].sn, out[1].sn, sizeof(out[0].sn)));
  }
  printf("{\"status\":\"pass\",\"seeds\":8,\"exact_key_pairs\":8,"
         "\"exact_signatures\":16,\"cross_verifications\":32,"
         "\"malformed_rejections\":%lu,\"guard_checks\":true,"
         "\"failure_codes_equal\":true,\"post_failure_drng_parity\":true}\n", rejections);
}
