/*
 * PQForge kem-36 (TRIKE): bit-flipping decoder overlay.
 *
 * Profiling shows calc_upc_block dominating decapsulation: for every one of
 * the r positions it scans d sparse column indices and extracts one bit.
 * Those counts equal the sum of the d cyclic rotations of the syndrome bit
 * vector, so this overlay accumulates the rotations as parallel binary
 * counters (8 bit planes over 64-bit words) and evaluates the threshold with
 * a planar subtract.  All loops are fixed by public sizes, so the data flow
 * is branch-free in the syndrome bits.
 *
 * TRIKE-2 ships an older decoder (void API, double-precision threshold);
 * PQF_T2_VARIANT selects that contract and keeps the same arithmetic.
 */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <arm_neon.h>

#include "decoder.h"
#include "gf2x.h"

#define PQF_PLANES 8

static uint32_t get_hamming_weight(const uint8_t *w)
{
	uint32_t weight = 0;
	size_t i = 0;
	for (; i + 16 <= R_SIZE_BYTES; i += 16)
		weight += vaddlvq_u8(vcntq_u8(vld1q_u8(w + i)));
	for (; i < R_SIZE_BYTES; i++) {
		uint32_t byte = w[i];
		byte -= (byte >> 1) & UINT32_C(0x55);
		byte = (byte & UINT32_C(0x33)) + ((byte >> 2) & UINT32_C(0x33));
		weight += (byte + (byte >> 4)) & UINT32_C(0x0f);
	}
	return weight;
}

static uint32_t get_threshold(uint32_t sum_init, uint32_t unsat, size_t iter)
{
#ifdef PQF_T2_VARIANT
	double Tp = COA_FP * sum_init + COB_FP;
	double M = (PARAM_D + 1.0) / 2.0;
	uint32_t t;

	if (iter == 0)
		t = (uint32_t)ceil(Tp) + PARAM_DELTA;
	else if (iter == 1)
		t = (uint32_t)ceil((2.0 * Tp + M) / 3.0) + PARAM_DELTA;
	else if (iter == 2)
		t = (uint32_t)ceil((Tp + 2.0 * M) / 3.0) + PARAM_DELTA;
	else
		t = (uint32_t)ceil(M) + PARAM_DELTA;

	uint32_t fs = (uint32_t)ceil(COA_FP * unsat + COB_FP);
	uint32_t mask = -(fs < t);
	return (t & ~mask) | (fs & mask);
#else
	const uint64_t scale = UINT64_C(1000000000000000);
	const uint64_t midpoint = (PARAM_D + 1) / 2;
	const uint64_t init = (COA / 1000) * (uint64_t)sum_init + COB;
	const uint64_t init_tail = (COA % 1000) * (uint64_t)sum_init;
	uint32_t t;

	if (iter == 0) {
		t = (uint32_t)((init + (init_tail + 999) / 1000 + scale - 1) / scale);
	} else if (iter == 1) {
		t = (uint32_t)((2 * init + midpoint * scale + (2 * init_tail + 999) / 1000
		                + 3 * scale - 1) / (3 * scale));
	} else if (iter == 2) {
		t = (uint32_t)((init + 2 * midpoint * scale + (init_tail + 999) / 1000
		                + 3 * scale - 1) / (3 * scale));
	} else {
		t = (uint32_t)midpoint;
	}
	t += PARAM_DELTA;

	const uint64_t current = (COA / 1000) * (uint64_t)unsat + COB;
	const uint64_t current_tail = (COA % 1000) * (uint64_t)unsat;
	uint32_t fs = (uint32_t)((current + (current_tail + 999) / 1000 + scale - 1) / scale);

	uint32_t mask = -(fs < t);
	return (t & mask) | (fs & ~mask);
#endif
}

/* ---- planar rotation counters ---- */

/* Bits start..start+63 of the R-bit cyclic vector. */
static inline uint64_t pqf_window(const uint64_t *sp, size_t start)
{
	size_t src = start >> 6;
	unsigned r = (unsigned)(start & 63);
	return r ? ((sp[src] >> r) | (sp[src + 1] << (64 - r))) : sp[src];
}

/* planes: PQF_PLANES*stride words (stride is n rounded up to a pair),
 * followed by an n+1 word copy of s extended by the first 64 wrapped bits. */
static void pqf_upc_planes(const uint8_t *s, const uint32_t *idx, uint64_t *planes,
                           size_t n, size_t stride)
{
	uint64_t *sp = planes + PQF_PLANES * stride;
	memset(planes, 0, PQF_PLANES * stride * sizeof(uint64_t));
	memset(sp, 0, (n + 1) * sizeof(uint64_t));
	memcpy(sp, s, R_SIZE_BYTES);
	sp[n - 1] &= R_64_LAST_MASK;
	/* Bits R..R+63 of the virtual vector are bits 0..63 of s. */
	uint64_t first = sp[0];
	sp[n - 1] |= first << R_64_LAST_BITS;
	sp[n] = first >> (64 - R_64_LAST_BITS);

	for (size_t k = 0; k < PARAM_D; k++) {
		size_t start = idx[k];
		size_t j = 0;
		for (; j + 2 <= n; j += 2) {
			uint64_t b0 = pqf_window(sp, start);
			start += 64;
			if (start >= PARAM_R)
				start -= PARAM_R;
			uint64_t b1 = pqf_window(sp, start);
			start += 64;
			if (start >= PARAM_R)
				start -= PARAM_R;
			uint64x2_t carry = vcombine_u64(vcreate_u64(b0), vcreate_u64(b1));
			uint64_t *p = planes + j;
			for (int pl = 0; pl < PQF_PLANES; pl++, p += stride) {
				uint64x2_t v = vld1q_u64(p);
				vst1q_u64(p, veorq_u64(v, carry));
				carry = vandq_u64(v, carry);
			}
		}
		if (j < n) {
			uint64_t carry = pqf_window(sp, start);
			uint64_t *p = planes + j;
			for (int pl = 0; pl < PQF_PLANES; pl++, p += stride) {
				uint64_t next = *p & carry;
				*p ^= carry;
				carry = next;
			}
		}
	}
}

/* e ^= (count >= threshold) per position, count taken from the planes. */
static void pqf_flip_planes(uint8_t *e, const uint64_t *planes, uint32_t threshold,
                            size_t n, size_t stride)
{
	uint64_t tok[PQF_PLANES];
	for (int p = 0; p < PQF_PLANES; p++)
		tok[p] = ((threshold >> p) & 1) ? ~UINT64_C(0) : 0;
	uint64_t *ew = (uint64_t *)e;
	for (size_t j = 0; j < n; j++) {
		const uint64_t *p = planes + j;
		uint64_t borrow = 0;
		for (int pl = 0; pl < PQF_PLANES; pl++, p += stride) {
			uint64_t ai = *p, bi = tok[pl];
			borrow = (~ai & (bi | borrow)) | (bi & borrow);
		}
		uint64_t ge = ~borrow;
		if (j + 1 == n)
			ge &= R_64_LAST_MASK;
		ew[j] ^= ge;
	}
}

#ifdef PQF_T2_VARIANT
static inline int pqf_shift_ok(uint8_t *o, const uint8_t *in, uint32_t sh)
{
	gf2x_shift(o, in, sh);
	return 0;
}
#else
static inline int pqf_shift_ok(uint8_t *o, const uint8_t *in, uint32_t sh)
{
	return gf2x_shift(o, in, sh);
}
#endif

static int pqf_calculate_syndrome(
	uint8_t *s, const uint8_t *s_init, const uint8_t *e0, const uint8_t *e1, const uint8_t *e2,
	const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	memcpy(s, s_init, R_SIZE_BYTES);
	uint8_t *temp = (uint8_t *)calloc(R_ZMM_SIZE_BYTES, sizeof(uint8_t));
	int rc = -1;
	if (temp == NULL)
		return -1;

	for (size_t k = 0; k < PARAM_D; k++) {
		if (pqf_shift_ok(temp, e0, idx0[k]))
			goto cleanup;
		gf2x_add(s, s, temp);
	}
	for (size_t k = 0; k < PARAM_D; k++) {
		if (pqf_shift_ok(temp, e1, idx1[k]))
			goto cleanup;
		gf2x_add(s, s, temp);
	}
	for (size_t k = 0; k < PARAM_D; k++) {
		if (pqf_shift_ok(temp, e2, idx2[k]))
			goto cleanup;
		gf2x_add(s, s, temp);
	}
	rc = 0;
cleanup:
	free(temp);
	return rc;
}

static int pqf_bit_flip_decode(
	uint8_t *e0, uint8_t *e1, uint8_t *e2,
	const uint8_t *s_init, const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	const size_t n = R_SIZE_64;
	const size_t stride = (n + 1) & ~(size_t)1;
	uint64_t *planes = (uint64_t *)malloc((PQF_PLANES * stride + n + 1) * sizeof(uint64_t));
	uint8_t *s = (uint8_t *)calloc(R_ZMM_SIZE_BYTES, sizeof(uint8_t));
	int rc = -1;
	if (planes == NULL || s == NULL) {
		free(s);
		free(planes);
		return -1;
	}

	memcpy(s, s_init, R_ZMM_SIZE_BYTES);
	uint32_t sum_init = get_hamming_weight(s);
	uint32_t unsat = sum_init;

	for (size_t iter = 0; iter < BIT_FLIP_ITER; iter++) {
		uint32_t threshold = get_threshold(sum_init, unsat, iter);

		pqf_upc_planes(s, idx0, planes, n, stride);
		pqf_flip_planes(e0, planes, threshold, n, stride);
		pqf_upc_planes(s, idx1, planes, n, stride);
		pqf_flip_planes(e1, planes, threshold, n, stride);
		pqf_upc_planes(s, idx2, planes, n, stride);
		pqf_flip_planes(e2, planes, threshold, n, stride);

		if (pqf_calculate_syndrome(s, s_init, e0, e1, e2, idx0, idx1, idx2))
			goto cleanup;
		unsat = get_hamming_weight(s);
	}
	rc = 0;
cleanup:
	free(s);
	free(planes);
	return rc;
}

void calc_upc_block(const uint8_t *s, const uint32_t *idx, uint32_t *unsat_cnt)
{
	for (size_t i = 0; i < PARAM_R; i++) {
		uint32_t count = 0;
		for (size_t k = 0; k < PARAM_D; k++) {
			uint32_t idx_to = (uint32_t)((i + idx[k]) % PARAM_R);
			count += (s[idx_to >> 3] >> (idx_to & 7)) & 1;
		}
		unsat_cnt[i] = count;
	}
}

void flip_bits(uint8_t *e, const uint32_t *unsat_cnt, uint32_t threshold)
{
	size_t idx = 0;
	for (size_t i = 0; i < R_SIZE_BYTES; i++) {
		uint8_t byte = 0;
		for (size_t j = 0; j < 8 && idx < PARAM_R; j++, idx++)
			byte |= (uint8_t)(unsat_cnt[idx] >= threshold) << j;
		e[i] ^= byte;
	}
}

#ifdef PQF_T2_VARIANT
void calculate_syndrome(
	uint8_t *s, const uint8_t *s_init, const uint8_t *e0, const uint8_t *e1, const uint8_t *e2,
	const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	(void)pqf_calculate_syndrome(s, s_init, e0, e1, e2, idx0, idx1, idx2);
}

void bit_flip_decode(
	uint8_t *e0, uint8_t *e1, uint8_t *e2,
	const uint8_t *s_init, const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	(void)pqf_bit_flip_decode(e0, e1, e2, s_init, idx0, idx1, idx2);
}

void decode(
	uint8_t *e0, uint8_t *e1, uint8_t *e2,
	const uint8_t *s, const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	(void)pqf_bit_flip_decode(e0, e1, e2, s, idx0, idx1, idx2);
}
#else
int calculate_syndrome(
	uint8_t *s, const uint8_t *s_init, const uint8_t *e0, const uint8_t *e1, const uint8_t *e2,
	const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	return pqf_calculate_syndrome(s, s_init, e0, e1, e2, idx0, idx1, idx2);
}

int bit_flip_decode(
	uint8_t *e0, uint8_t *e1, uint8_t *e2,
	const uint8_t *s_init, const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	return pqf_bit_flip_decode(e0, e1, e2, s_init, idx0, idx1, idx2);
}

int decode(
	uint8_t *e0, uint8_t *e1, uint8_t *e2,
	const uint8_t *s, const uint32_t *idx0, const uint32_t *idx1, const uint32_t *idx2)
{
	return pqf_bit_flip_decode(e0, e1, e2, s, idx0, idx1, idx2);
}
#endif
