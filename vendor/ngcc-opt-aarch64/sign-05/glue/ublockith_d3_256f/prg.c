/* Retain only the PRG wrappers called by this instance and its ISA paths. */
/*
 * SPDX-License-Identifier: MIT
 *
 * ublockith_d3_256f PRG layer:
 * - only 256-bit security path is kept
 * - PRG backend is Ballet-256/256(coreE portable)
 */

#include "prg.h"

#include "endian_compat.h"
#include "utils_ublock/ublock.h"

#if defined(USE_BALLET) && (USE_BALLET == 1) && defined(HAVE_BALLET_CORE) && (HAVE_BALLET_CORE == 1)
#include "Ballet256256_coreE.h"
#else
#error "ublockith_d3_256f requires USE_BALLET=1 and HAVE_BALLET_CORE=1"
#endif

#include <assert.h>
#include <string.h>
#include "chinith_ballet.h"

#ifndef PRG_BATCH_BLOCKS
#define PRG_BATCH_BLOCKS 32
#endif

static inline void prg_increment_iv(uint8_t* iv) {
  uint32_t iv0;
  memcpy(&iv0, iv, sizeof(iv0));
  iv0 = htole32(le32toh(iv0) + 1u);
  memcpy(iv, &iv0, sizeof(iv0));
}

static void add_to_upper_word(uint8_t* iv, uint32_t tweak) {
  uint32_t iv3;
  memcpy(&iv3, iv + IV_SIZE - sizeof(iv3), sizeof(iv3));
  iv3 = htole32(le32toh(iv3) + tweak);
  memcpy(iv + IV_SIZE - sizeof(iv3), &iv3, sizeof(iv3));
}

static void prg_256_ballet_coree(const uint8_t* key, uint8_t* internal_iv, uint8_t* out,
                                 size_t outlen) {
  uint64_t rk[RoundBallet256256 * 4];
  BalletGenRK_256_256_ENC((u8i*)rk, (u8i*)key);

  size_t full_blocks = outlen / UBLOCK_BLOCK;
  while (full_blocks) {
    const size_t batch_blocks = full_blocks > PRG_BATCH_BLOCKS ? PRG_BATCH_BLOCKS : full_blocks;
    uint8_t counter_blocks[PRG_BATCH_BLOCKS * UBLOCK_BLOCK];

    for (size_t i = 0; i < batch_blocks; ++i) {
      uint8_t* blk = counter_blocks + i * UBLOCK_BLOCK;
      memset(blk, 0, UBLOCK_BLOCK);
      memcpy(blk, internal_iv, IV_SIZE);
      prg_increment_iv(internal_iv);
    }

    for (size_t i = 0; i < batch_blocks; ++i) {
      Ballet256256EncDataS((u8i*)(out + i * UBLOCK_BLOCK),
                           (u8i*)(counter_blocks + i * UBLOCK_BLOCK), (u8i*)rk);
    }

    out += batch_blocks * UBLOCK_BLOCK;
    full_blocks -= batch_blocks;
  }

  if (outlen % UBLOCK_BLOCK) {
    uint8_t last_counter[UBLOCK_BLOCK] = {0};
    uint8_t last_block[UBLOCK_BLOCK];
    memcpy(last_counter, internal_iv, IV_SIZE);
    Ballet256256EncDataS((u8i*)last_block, (u8i*)last_counter, (u8i*)rk);
    memcpy(out, last_block, outlen % UBLOCK_BLOCK);
  }
}

static void prg_256_ballet(const uint8_t* key, uint8_t* internal_iv, uint8_t* out,
                           size_t outlen) {
  prg_256_ballet_coree(key, internal_iv, out, outlen);
}

static inline void prg_256_dispatch(const uint8_t* key, const uint8_t* iv, uint32_t tweak,
                                    uint8_t* out, size_t outlen) {
  uint8_t internal_iv[IV_SIZE];
  memcpy(internal_iv, iv, IV_SIZE);
  add_to_upper_word(internal_iv, tweak);
  prg_256_ballet(key, internal_iv, out, outlen);
}

void prg(const uint8_t* key, const uint8_t* iv, uint32_t tweak, uint8_t* out,
         unsigned int seclvl, size_t outlen) {
  (void)seclvl;
  assert(seclvl == 256u);
  prg_256_dispatch(key, iv, tweak, out, outlen);
}

void prg_2_lambda_independent_batch(const uint8_t* keys, size_t key_stride, const uint8_t* iv,
                                    uint32_t tweak_base, uint8_t* out, size_t out_stride,
                                    unsigned int seclvl, size_t count) {

  for (size_t i = 0; i < count; i += 4) {
    unsigned active = count-i < 4 ? (unsigned)(count-i) : 4;
    uint8_t *outputs[4] = {0};
    for (unsigned lane = 0; lane < active; ++lane) outputs[lane] = out+(i+lane)*out_stride;
    chinith_ballet_batch4(keys+i*key_stride, key_stride, iv, tweak_base+(uint32_t)i, 1,
                          outputs, 2u*(seclvl/8u), seclvl, active);
  }
}

void prg_2_lambda_and_fixed_tweak_independent_batch_with_sd(
    const uint8_t* keys, size_t key_stride, const uint8_t* iv, uint32_t tweak_2lambda,
    uint32_t tweak_long, uint8_t* sd_out, size_t sd_stride, uint8_t* out_2lambda,
    size_t out_2lambda_stride, uint8_t* out_long, size_t out_long_stride, unsigned int seclvl,
    size_t out_long_len, size_t count) {

  for (size_t i = 0; i < count; i += 4) {
    unsigned active = count-i < 4 ? (unsigned)(count-i) : 4;
    uint8_t *outputs[4] = {0}, *long_outputs[4] = {0};
    for (unsigned lane = 0; lane < active; ++lane) {
      size_t mapped = i+lane;
      uint8_t *sd_slot = sd_out+mapped*sd_stride;
      if (sd_slot) memcpy(sd_slot, keys+(i+lane)*key_stride, seclvl/8u);
      outputs[lane] = out_2lambda+(i+lane)*out_2lambda_stride;
      long_outputs[lane] = out_long+mapped*out_long_stride;
    }
    chinith_ballet_streams4(keys+i*key_stride, key_stride, iv, tweak_2lambda, 0,
                            outputs, 2u*(seclvl/8u), seclvl, active,
                            tweak_long, long_outputs, out_long_len);
  }
}

static inline uint8_t* prg_sd_xor_map_slot(uint8_t* sd_out, size_t sd_stride, size_t index,
                                           size_t xor_mask) {
  return sd_out + ((index ^ xor_mask) * sd_stride);
}

void prg_2_lambda_and_fixed_tweak_independent_batch_with_sd_xor_map(
    const uint8_t* keys, size_t key_stride, const uint8_t* iv, uint32_t tweak_2lambda,
    uint32_t tweak_long, uint8_t* sd_out, size_t sd_stride, size_t sd_index_base,
    size_t sd_index_xor, uint8_t* out_2lambda, size_t out_2lambda_stride, uint8_t* out_long,
    size_t out_long_stride, unsigned int seclvl, size_t out_long_len, size_t count) {

  for (size_t i = 0; i < count; i += 4) {
    unsigned active = count-i < 4 ? (unsigned)(count-i) : 4;
    uint8_t *outputs[4] = {0}, *long_outputs[4] = {0};
    for (unsigned lane = 0; lane < active; ++lane) {
      size_t mapped = (sd_index_base+i+lane)^sd_index_xor;
      uint8_t *sd_slot = sd_out+mapped*sd_stride;
      if (sd_slot) memcpy(sd_slot, keys+(i+lane)*key_stride, seclvl/8u);
      outputs[lane] = out_2lambda+(i+lane)*out_2lambda_stride;
      long_outputs[lane] = out_long+mapped*out_long_stride;
    }
    chinith_ballet_streams4(keys+i*key_stride, key_stride, iv, tweak_2lambda, 0,
                            outputs, 2u*(seclvl/8u), seclvl, active,
                            tweak_long, long_outputs, out_long_len);
  }
}

void prg_fixed_tweak_independent_batch(const uint8_t* keys, size_t key_stride, const uint8_t* iv,
                                       uint32_t tweak, uint8_t* out, size_t out_stride,
                                       unsigned int seclvl, size_t outlen, size_t count) {

  for (size_t i = 0; i < count; i += 4) {
    unsigned active = count-i < 4 ? (unsigned)(count-i) : 4;
    uint8_t *outputs[4] = {0};
    for (unsigned lane = 0; lane < active; ++lane) outputs[lane] = out+(i+lane)*out_stride;
    chinith_ballet_batch4(keys+i*key_stride, key_stride, iv, tweak, 0,
                          outputs, outlen, seclvl, active);
  }
}

