/* RVV matrix overlay for Scloud+: row generation stays on the reference
 * family hashes (AES128-CTR / SHAKE128 / SM3 XOF); all products run in
 * asm/matrix.S with uint16 wraparound accumulation (congruent mod 2^10).
 * Interface and semantics identical to ref/matrix_reference.c. */

#include "hash.h"
#include "matrix.h"
#include "modarith.h"
#include "scloudplus_param_common.h"
#include <stddef.h>
#include <stdint.h>
#include <string.h>

#if !defined(SCLOUDPLUS_REF_FAMILY_AES) && \
	!defined(SCLOUDPLUS_REF_FAMILY_SHAKE) && \
	!defined(SCLOUDPLUS_REF_FAMILY_SM3)
#error "matrix_rvv.c requires one SCLOUDPLUS_REF_FAMILY_* macro"
#endif

#if (defined(SCLOUDPLUS_REF_FAMILY_AES) + \
	 defined(SCLOUDPLUS_REF_FAMILY_SHAKE) + \
	 defined(SCLOUDPLUS_REF_FAMILY_SM3)) != 1
#error "matrix_rvv.c can select only one family"
#endif

#if defined(SCLOUDPLUS_REF_FAMILY_AES)
#include "aes.h"
#endif

void pqf_scloud_rvv_dot8(uint16_t *out8, const uint16_t *a, const uint16_t *s,
						 size_t n, size_t sstride);
void pqf_scloud_rvv_sa(uint16_t *c, const uint16_t *a, const uint16_t *s,
					   size_t n, size_t mbar, size_t sstride);
void pqf_scloud_rvv_sb(uint16_t *out, const uint16_t *s, const uint16_t *b,
					   size_t m, size_t mbar, size_t sstride, size_t nbar);
void pqf_scloud_rvv_dotn(uint16_t *out, const uint16_t *a, const uint16_t *s,
						 size_t n, size_t sstride, size_t ncols);

static void dot_rows(uint16_t *out, const uint16_t *a, const uint16_t *s,
					 size_t n, size_t ncols)
{
	if (ncols == 8) {
		pqf_scloud_rvv_dot8(out, a, s, n, n);
	} else if (ncols > 8) {
		pqf_scloud_rvv_dot8(out, a, s, n, n);
		if (ncols == 16)
			pqf_scloud_rvv_dot8(out + 8, a, s + 8 * n, n, n);
		else
			pqf_scloud_rvv_dotn(out + 8, a, s + 8 * n, n, n, ncols - 8);
	} else {
		pqf_scloud_rvv_dotn(out, a, s, n, n, ncols);
	}
}

typedef struct
{
#if defined(SCLOUDPLUS_REF_FAMILY_AES)
	uint8_t aes_schedule[16 * 11];
#else
	uint8_t seedA[scloudplus_seedA_bytes];
#endif
} ref_a_generator;

static void ref_a_generator_init(ref_a_generator *gen, const uint8_t *seedA)
{
#if defined(SCLOUDPLUS_REF_FAMILY_AES)
	AES128_load_schedule(seedA, gen->aes_schedule);
#else
	memcpy(gen->seedA, seedA, scloudplus_seedA_bytes);
#endif
}

static void ref_a_generator_clear(ref_a_generator *gen)
{
#if defined(SCLOUDPLUS_REF_FAMILY_AES)
	AES128_free_schedule(gen->aes_schedule);
#else
	memset(gen, 0, sizeof(*gen));
#endif
}

static void unpack10_x4(const uint8_t in[5], uint16_t out[4])
{
	out[0] = (uint16_t)(in[0] | ((uint16_t)(in[1] & 0x03U) << 8U));
	out[1] = (uint16_t)((in[1] >> 2U) | ((uint16_t)(in[2] & 0x0FU) << 6U));
	out[2] = (uint16_t)((in[2] >> 4U) | ((uint16_t)(in[3] & 0x3FU) << 4U));
	out[3] = (uint16_t)((in[3] >> 6U) | ((uint16_t)in[4] << 2U));
}

static void unpack_a_row(const uint8_t *packed, uint16_t *a_row)
{
	for (size_t i = 0U, j = 0U; j < (size_t)scloudplus_n; i += 5U, j += 4U)
	{
		unpack10_x4(packed + i, a_row + j);
	}
}

static void generate_a_row(ref_a_generator *gen, size_t row, uint16_t *a_row)
{
	uint8_t packed[scloudplus_a_padded_bytes_per_row];

#if defined(SCLOUDPLUS_REF_FAMILY_AES)
	AES128_CTR_zero_sch((uint32_t)(row * (size_t)scloudplus_a_blocks_per_row),
						(size_t)scloudplus_a_blocks_per_row,
						gen->aes_schedule, packed);
#elif defined(SCLOUDPLUS_REF_FAMILY_SHAKE)
	uint8_t input[scloudplus_seedA_bytes + 4U];

	memcpy(input, gen->seedA, scloudplus_seedA_bytes);
	input[scloudplus_seedA_bytes + 0U] = (uint8_t)(row >> 0U);
	input[scloudplus_seedA_bytes + 1U] = (uint8_t)(row >> 8U);
	input[scloudplus_seedA_bytes + 2U] = (uint8_t)(row >> 16U);
	input[scloudplus_seedA_bytes + 3U] = (uint8_t)(row >> 24U);
	shake128(packed, scloudplus_a_bytes_per_row, input, sizeof(input));
	memset(input, 0, sizeof(input));
#else
	sm3_bounded_xof_seed_row(packed, scloudplus_a_bytes_per_row,
							 gen->seedA, (uint32_t)row);
#endif
	unpack_a_row(packed, a_row);
	memset(packed, 0, sizeof(packed));
}

void mat_add(uint16_t *lhs, uint16_t *rhs, int len, uint16_t *out)
{
	for (int i = 0; i < len; i++)
	{
		out[i] = scloudplus_mod_q((uint32_t)lhs[i] + (uint32_t)rhs[i]);
	}
}

void mat_sub(uint16_t *lhs, uint16_t *rhs, int len, uint16_t *out)
{
	for (int i = 0; i < len; i++)
	{
		out[i] = scloudplus_mod_q((uint32_t)lhs[i] - (uint32_t)rhs[i]);
	}
}

void mul_as_e(const uint8_t *seedA, const uint16_t *S, const uint16_t *E,
			  uint16_t *B)
{
	ref_a_generator gen;
	uint16_t a_row[scloudplus_n];

	memcpy(B, E, (size_t)scloudplus_m * scloudplus_nbar * sizeof(uint16_t));
	ref_a_generator_init(&gen, seedA);
	for (int i = 0; i < scloudplus_m; i++)
	{
		generate_a_row(&gen, (size_t)i, a_row);
		dot_rows(B + (size_t)i * scloudplus_nbar, a_row, S,
				 (size_t)scloudplus_n, (size_t)scloudplus_nbar);
	}
	ref_a_generator_clear(&gen);
	memset(a_row, 0, sizeof(a_row));
}

void mul_sa_e(const uint8_t *seedA, const uint16_t *S, uint16_t *E,
			  uint16_t *C)
{
	ref_a_generator gen;
	uint16_t a_row[scloudplus_n];

	memcpy(C, E, (size_t)scloudplus_mbar * scloudplus_n * sizeof(uint16_t));
	ref_a_generator_init(&gen, seedA);
	for (int i = 0; i < scloudplus_m; i++)
	{
		generate_a_row(&gen, (size_t)i, a_row);
		pqf_scloud_rvv_sa(C, a_row, S + (size_t)i, (size_t)scloudplus_n,
						  (size_t)scloudplus_mbar, (size_t)scloudplus_m);
	}
	ref_a_generator_clear(&gen);
	memset(a_row, 0, sizeof(a_row));
}

void mul_sb_e(const uint16_t *S, const uint16_t *B, const uint16_t *E,
			  uint16_t *out)
{
	memcpy(out, E,
		   (size_t)scloudplus_mbar * scloudplus_nbar * sizeof(uint16_t));
	pqf_scloud_rvv_sb(out, S, B, (size_t)scloudplus_m,
					  (size_t)scloudplus_mbar, (size_t)scloudplus_m,
					  (size_t)scloudplus_nbar);
}

void mul_cs(uint16_t *C, uint16_t *S, uint16_t *out)
{
	memset(out, 0,
		   (size_t)scloudplus_mbar * scloudplus_nbar * sizeof(uint16_t));
	for (int i = 0; i < scloudplus_mbar; i++)
	{
		dot_rows(out + (size_t)i * scloudplus_nbar,
				 C + (size_t)i * scloudplus_n, S,
				 (size_t)scloudplus_n, (size_t)scloudplus_nbar);
	}
}