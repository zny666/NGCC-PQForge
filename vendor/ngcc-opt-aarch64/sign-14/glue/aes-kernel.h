/* SPDX-License-Identifier: MIT */
#include <arm_neon.h>

static void pqf_aes_encrypt(const aes_round_keys_t* keys, aes_block_t state,
                            unsigned int words, unsigned int rounds) {
  if (words == 4) {
    uint8x16_t s = vld1q_u8(&state[0][0]);
    for (unsigned r = 0; r + 1 < rounds; ++r) {
      s = vaesmcq_u8(vaeseq_u8(s, vld1q_u8(&keys->round_keys[r][0][0])));
    }
    s = vaeseq_u8(s, vld1q_u8(&keys->round_keys[rounds - 1][0][0]));
    s = veorq_u8(s, vld1q_u8(&keys->round_keys[rounds][0][0]));
    vst1q_u8(&state[0][0], s);
    return;
  }
  /* Rijndael's wider block uses its own row shifts, never the AES row map. */
  add_round_key(0, state, keys, words);
  for (unsigned r = 1; r <= rounds; ++r) {
    sub_bytes(state, words);
    shift_row(state, words);
    if (r != rounds) {
      for (unsigned c = 0; c < words; ++c) {
        uint8_t a = state[c][0], b = state[c][1];
        uint8_t d = state[c][2], e = state[c][3];
        const uint8_t t = a ^ b ^ d ^ e;
        const uint8_t ab = a ^ b, bd = b ^ d, de = d ^ e, ea = e ^ a;
        state[c][0] = a ^ t ^ (uint8_t)((ab << 1) ^ (0x1b & -(ab >> 7)));
        state[c][1] = b ^ t ^ (uint8_t)((bd << 1) ^ (0x1b & -(bd >> 7)));
        state[c][2] = d ^ t ^ (uint8_t)((de << 1) ^ (0x1b & -(de >> 7)));
        state[c][3] = e ^ t ^ (uint8_t)((ea << 1) ^ (0x1b & -(ea >> 7)));
      }
    }
    add_round_key(r, state, keys, words);
  }
}
