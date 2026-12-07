/* SPDX-License-Identifier: MIT
 * Byte-aligned slices of the original counter-based pseudoXOF stream.
 * The caller's offset changes which digests are computed, not their counters.
 */
int pqf_lynxer_xof_range(const uint8_t* msg, size_t bytes, size_t offset,
                          uint8_t* out, size_t length) {
  if (!length) return 0;
  const size_t first = offset / 32, skip = offset % 32;
  const size_t hashes = (skip + length + 31) / 32;
  uint8_t* result = malloc(hashes * 32);
  if (!result) return -2;
  uint32_t prefix[8] = {0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
                        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e};
  const size_t full = bytes / 64, rem = bytes % 64;
  const unsigned count = rem + 4 + 9 > 64 ? 2 : 1;
  if (full) pqf_sm3_compress(prefix, msg, full);
  uint8_t tail[128] = {0};
  if (rem) memcpy(tail, msg + full * 64, rem);
  tail[rem + 4] = 0x80;
  const uint64_t bits = (uint64_t)bytes * 8 + 32;
  const uint32_t hi = (uint32_t)((bits / 512 >> 32) << 9);
  const uint32_t lo = (uint32_t)bits;
  for (unsigned k = 0; k < 4; ++k) {
    tail[count * 64 - 8 + k] = hi >> (24 - 8 * k);
    tail[count * 64 - 4 + k] = lo >> (24 - 8 * k);
  }
  for (size_t base = 0; base < hashes; base += 4) {
    uint8_t tails[4][128], digests[4][32];
    const unsigned active = hashes - base < 4 ? hashes - base : 4;
    for (unsigned lane = 0; lane < 4; ++lane) {
      memcpy(tails[lane], tail, sizeof(tail));
      const uint32_t counter = (uint32_t)(first + base + lane + 1);
      for (unsigned k = 0; k < 4; ++k)
        tails[lane][rem + k] = counter >> (24 - 8 * k);
    }
    if (active == 1) {
      uint32_t state[8];
      memcpy(state, prefix, sizeof(state));
      pqf_sm3_compress(state, tails[0], count);
      for (unsigned k = 0; k < 8; ++k)
        for (unsigned b = 0; b < 4; ++b)
          digests[0][4 * k + b] = state[k] >> (24 - 8 * b);
    } else {
      pqf_tail_hash4(tails, count, prefix, digests);
    }
    memcpy(result + base * 32, digests, active * 32);
  }
  memcpy(out, result + skip, length);
  free(result);
  return 0;
}
