/* SPDX-License-Identifier: MIT */
#ifndef PQF_SIGN21_AES_BATCH_H
#define PQF_SIGN21_AES_BATCH_H
#include "enc.h"
#include <arm_neon.h>

/* Private API: all four inputs are loaded before any output is written. */
static inline void pqf_sign21_aes4(const aes_round_keys_t* keys, unsigned int rounds,
                                  const uint8_t in[4][16], uint8_t out[4][16]) {
  uint8x16_t a = vld1q_u8(in[0]), b = vld1q_u8(in[1]);
  uint8x16_t c = vld1q_u8(in[2]), d = vld1q_u8(in[3]);
  for (unsigned int r = 0; r + 1 < rounds; ++r) {
    const uint8x16_t k = vld1q_u8(&keys->round_keys[r][0][0]);
    a = vaesmcq_u8(vaeseq_u8(a, k));
    b = vaesmcq_u8(vaeseq_u8(b, k));
    c = vaesmcq_u8(vaeseq_u8(c, k));
    d = vaesmcq_u8(vaeseq_u8(d, k));
  }
  const uint8x16_t k = vld1q_u8(&keys->round_keys[rounds - 1][0][0]);
  const uint8x16_t last = vld1q_u8(&keys->round_keys[rounds][0][0]);
  vst1q_u8(out[0], veorq_u8(vaeseq_u8(a, k), last));
  vst1q_u8(out[1], veorq_u8(vaeseq_u8(b, k), last));
  vst1q_u8(out[2], veorq_u8(vaeseq_u8(c, k), last));
  vst1q_u8(out[3], veorq_u8(vaeseq_u8(d, k), last));
}
#endif
