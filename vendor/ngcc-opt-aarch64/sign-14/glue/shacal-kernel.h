/* SPDX-License-Identifier: MIT */
#include <arm_neon.h>

static void pqf_shacal2_encrypt(const uint8_t* key, const uint8_t* plaintext,
                                uint8_t* ciphertext) {
  uint32_t w[64];
  for (unsigned i = 0; i < 16; ++i) w[i] = load32be(key + 4 * i);
  for (unsigned i = 16; i < 64; ++i)
    w[i] = sigma1(w[i - 2]) + w[i - 7] + sigma0(w[i - 15]) + w[i - 16];
  uint32x4_t a = vreinterpretq_u32_u8(vrev32q_u8(vld1q_u8(plaintext)));
  uint32x4_t e = vreinterpretq_u32_u8(vrev32q_u8(vld1q_u8(plaintext + 16)));
  for (unsigned i = 0; i < 64; i += 4) {
    uint32x4_t wk = vaddq_u32(vld1q_u32(w + i), vld1q_u32(K_SHA256 + i));
    uint32x4_t old_a = a;
    a = vsha256hq_u32(a, e, wk);
    e = vsha256h2q_u32(e, old_a, wk);
  }
  /* SHACAL-2 has no SHA-256 feed-forward. */
  vst1q_u8(ciphertext, vrev32q_u8(vreinterpretq_u8_u32(a)));
  vst1q_u8(ciphertext + 16, vrev32q_u8(vreinterpretq_u8_u32(e)));
}
