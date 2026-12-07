/* SPDX-License-Identifier: MIT
 * AES byte order and 32-bit big-endian CTR match the submitted OQS path.
 */
#include "origami.h"
#include <arm_neon.h>
#include <assert.h>
#include <string.h>

static uint32_t subword(uint32_t word) {
  uint8x16_t repeated = vreinterpretq_u8_u32(vdupq_n_u32(word));
  return vgetq_lane_u32(vreinterpretq_u32_u8(
      vaeseq_u8(repeated, vdupq_n_u8(0))), 0);
}

static void expand(uint8_t *keys, const uint8_t *key, unsigned nk) {
  uint32_t words[60];
  const unsigned count = 4 * (nk + 7);
  uint8_t rc = 1;
  memcpy(words, key, nk * 4);
  for (unsigned i = nk; i < count; ++i) {
    uint32_t w = words[i - 1];
    if (i % nk == 0) {
      w = subword((w >> 8) | (w << 24)) ^ rc;
      rc = (uint8_t)((rc << 1) ^ ((0u - (rc >> 7)) & 0x1bu));
    } else if (nk == 8 && i % nk == 4) {
      w = subword(w);
    }
    words[i] = words[i - nk] ^ w;
  }
  memcpy(keys, words, count * 4);
}

static uint8x16_t encrypt(uint8x16_t s, const uint8_t *keys, unsigned rounds) {
  for (unsigned r = 0; r + 1 < rounds; ++r)
    s = vaesmcq_u8(vaeseq_u8(s, vld1q_u8(keys + 16 * r)));
  s = vaeseq_u8(s, vld1q_u8(keys + 16 * (rounds - 1)));
  return veorq_u8(s, vld1q_u8(keys + 16 * rounds));
}

static void ctr4(uint8_t out[64], uint32_t counter, const uint8_t keys[176]) {
  uint8x16_t a = vreinterpretq_u8_u32(vsetq_lane_u32(
      __builtin_bswap32(counter), vdupq_n_u32(0), 3));
  uint8x16_t b = vreinterpretq_u8_u32(vsetq_lane_u32(
      __builtin_bswap32(counter + 1), vdupq_n_u32(0), 3));
  uint8x16_t c = vreinterpretq_u8_u32(vsetq_lane_u32(
      __builtin_bswap32(counter + 2), vdupq_n_u32(0), 3));
  uint8x16_t d = vreinterpretq_u8_u32(vsetq_lane_u32(
      __builtin_bswap32(counter + 3), vdupq_n_u32(0), 3));
  for (unsigned r = 0; r < 9; ++r) {
    const uint8x16_t k = vld1q_u8(keys + 16 * r);
    a = vaesmcq_u8(vaeseq_u8(a, k));
    b = vaesmcq_u8(vaeseq_u8(b, k));
    c = vaesmcq_u8(vaeseq_u8(c, k));
    d = vaesmcq_u8(vaeseq_u8(d, k));
  }
  const uint8x16_t last = vld1q_u8(keys + 144), tail = vld1q_u8(keys + 160);
  vst1q_u8(out, veorq_u8(vaeseq_u8(a, last), tail));
  vst1q_u8(out + 16, veorq_u8(vaeseq_u8(b, last), tail));
  vst1q_u8(out + 32, veorq_u8(vaeseq_u8(c, last), tail));
  vst1q_u8(out + 48, veorq_u8(vaeseq_u8(d, last), tail));
}

int ORIGAMI_NAMESPACE(AES128_CTR)(unsigned char *output, size_t length,
                                 const unsigned char *input, size_t input_length) {
  assert(input_length > 0);
  uint8_t keys[176];
  expand(keys, input, 4);
  const size_t original = length;
  uint32_t counter = 0;
  while (length >= 64) {
    ctr4(output, counter, keys);
    output += 64;
    length -= 64;
    counter += 4;
  }
  if (length) {
    uint8_t tail[64];
    ctr4(tail, counter, keys);
    memcpy(output, tail, length);
  }
  return (int)original;
}

void ORIGAMI_NAMESPACE(AES256_ECB)(const unsigned char *key,
                                  const uint8_t *input, unsigned char *output) {
  uint8_t keys[240];
  expand(keys, key, 8);
  vst1q_u8(output, encrypt(vld1q_u8(input), keys, 14));
}
