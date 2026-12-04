/*
 * PQForge kem-36 (TRIKE): AArch64 PMULL overlay for the GF(2)[x] helpers.
 *
 * The reference gf2x.c multiplies two 64-bit limbs with 64 masked XOR passes
 * (schoolbook_mul), so gf2x_mul/gf2x_inv dominate keygen and encaps.  This
 * overlay keeps the exact reference semantics (product modulo x^PARAM_R - 1,
 * little-endian byte encoding, zeroed ZMM padding) but computes 64x64
 * carry-less products with FEAT_PMULL and combines them with uneven
 * Karatsuba.  The reference pads products to PADDED_R_SIZE_64 limbs; those
 * extra limbs are always zero, so the same product is obtained with
 * R_SIZE_64 limbs.  Loop bounds depend only on public sizes.
 *
 * TRIKE-2 ships an older API (void returns, its own Itoh-Tsujii table);
 * PQF_T2_VARIANT selects that contract.
 */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <arm_neon.h>

#include "gf2x.h"

#define PQF_BASE 16

/* Schoolbook convolution with paired 128-bit accumulators: product j feeds
 * words (i+j, i+j+1) and product j+1 feeds (i+j+1, i+j+2), so two products
 * need one load and one store instead of two of each. */
static void pqf_schoolbook(uint64_t *r, const uint64_t *a, const uint64_t *b, size_t n)
{
	memset(r, 0, 2 * n * sizeof(uint64_t));
	for (size_t i = 0; i < n; i++) {
		poly64_t ai = (poly64_t)a[i];
		uint64x2_t acc = vld1q_u64(r + i);
		size_t j = 0;
		for (; j + 2 < n; j += 2) {
			uint64x2_t p0 = vreinterpretq_u64_p128(vmull_p64(ai, (poly64_t)b[j]));
			uint64x2_t p1 = vreinterpretq_u64_p128(vmull_p64(ai, (poly64_t)b[j + 1]));
			uint64x2_t s = veorq_u64(acc, p0);
			s = veorq_u64(s, vcombine_u64(vdup_n_u64(0), vget_low_u64(p1)));
			vst1q_u64(r + i + j, s);
			acc = veorq_u64(vld1q_u64(r + i + j + 2),
			                vcombine_u64(vget_high_u64(p1), vdup_n_u64(0)));
		}
		for (; j < n; j++) {
			acc = veorq_u64(acc, vreinterpretq_u64_p128(vmull_p64(ai, (poly64_t)b[j])));
			vst1q_u64(r + i + j, acc);
			acc = vextq_u64(acc, vdupq_n_u64(0), 1);
		}
	}
}

/* Karatsuba product of n-limb polynomials (n may be odd); r gets 2*n limbs.
 * tmp needs at least 10*n + 8 words of scratch. */
static void pqf_karatsuba(uint64_t *r, const uint64_t *a, const uint64_t *b,
                          size_t n, uint64_t *tmp)
{
	if (n <= PQF_BASE) {
		pqf_schoolbook(r, a, b, n);
		return;
	}
	size_t m = n >> 1;
	size_t n1 = n - m;
	uint64_t *z0 = tmp;
	uint64_t *z2 = z0 + 2 * m;
	uint64_t *z1 = z2 + 2 * n1;
	uint64_t *ta = z1 + 2 * n1;
	uint64_t *tb = ta + n1;
	uint64_t *child = tb + n1;

	for (size_t i = 0; i < n1; i++) {
		uint64_t loa = i < m ? a[i] : 0;
		uint64_t lob = i < m ? b[i] : 0;
		ta[i] = loa ^ a[m + i];
		tb[i] = lob ^ b[m + i];
	}
	pqf_karatsuba(z0, a, b, m, child);
	pqf_karatsuba(z2, a + m, b + m, n1, child);
	pqf_karatsuba(z1, ta, tb, n1, child);

	memcpy(r, z0, 2 * m * sizeof(uint64_t));
	memcpy(r + 2 * m, z2, 2 * n1 * sizeof(uint64_t));
	for (size_t i = 0; i < 2 * n1; i++) {
		uint64_t mid = z1[i] ^ z2[i];
		if (i < 2 * m)
			mid ^= z0[i];
		r[m + i] ^= mid;
	}
}

/* Reference karatsuba_mul entry point: c[0..2*n64) = a*b. */
void karatsuba_mul(uint64_t *c, const uint64_t *a, const uint64_t *b,
                   size_t n64, uint64_t *buf)
{
	(void)buf;
	uint64_t *tmp = (uint64_t *)malloc((10 * n64 + 64) * sizeof(uint64_t));
	if (tmp == NULL) {
		pqf_schoolbook(c, a, b, n64);
		return;
	}
	pqf_karatsuba(c, a, b, n64, tmp);
	free(tmp);
}

/* Folding modulo x^PARAM_R - 1, identical to the reference gf2x_mod. */
static void pqf_reduce(uint64_t *o, const uint64_t *a)
{
	const size_t n = R_SIZE_64;
	const unsigned shift = R_64_LAST_BITS;
	for (size_t i = 0; i < n; i++)
		o[i] = a[i] ^ (a[i + n - 1] >> shift) ^ (a[i + n] << (64 - shift));
	o[n - 1] &= R_64_LAST_MASK;
}

static int pqf_mul(uint8_t *c, const uint8_t *a, const uint8_t *b)
{
	const size_t n = R_SIZE_64;
	const size_t scratch = 10 * n + 64;
	uint64_t *mem = (uint64_t *)malloc((4 * n + scratch) * sizeof(uint64_t));
	if (mem == NULL)
		return -1;
	uint64_t *aw = mem, *bw = aw + n, *prod = bw + n, *red = prod + 2 * n;
	uint64_t *tmp = red + n;

	memcpy(aw, a, R_SIZE_BYTES);
	memset((uint8_t *)aw + R_SIZE_BYTES, 0, n * sizeof(uint64_t) - R_SIZE_BYTES);
	memcpy(bw, b, R_SIZE_BYTES);
	memset((uint8_t *)bw + R_SIZE_BYTES, 0, n * sizeof(uint64_t) - R_SIZE_BYTES);
	pqf_karatsuba(prod, aw, bw, n, tmp);
	pqf_reduce(red, prod);
	memcpy(c, red, R_SIZE_BYTES);
	memset(c + R_SIZE_BYTES, 0, R_ZMM_SIZE_BYTES - R_SIZE_BYTES);
	free(mem);
	return 0;
}

/* Bit-decimation power used by the reference Itoh-Tsujii inverse. */
static int pqf_k_sqr(uint8_t *c, const uint8_t *a, size_t k, size_t t)
{
	if (k == 0) {
		memcpy(c, a, R_SIZE_BYTES);
		return 0;
	}
	size_t idx = 0, pos = 0;
	for (size_t i = 0; i < R_SIZE_BYTES; i++) {
		uint8_t byte = 0;
		for (size_t bit = 0; bit < 8 && idx < PARAM_R; bit++, idx++) {
			byte |= (uint8_t)(((a[pos >> 3] >> (pos & 7)) & 1) << bit);
			pos += t;
			if (pos >= PARAM_R)
				pos -= PARAM_R;
		}
		c[i] = byte;
	}
	return 0;
}

/* Same K_SQR_THRESHOLD == 0 dispatch and constant tables as the reference
 * (the decimation stride is 2^-k mod PARAM_R, so it is parameter-specific). */
#if defined(PQF_T2_VARIANT)
#define PQF_INV_MAX_ITER 14
static const size_t p0_tbl[] = {0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096};
static const size_t pt_tbl[] = {0, 7791, 11686, 10712, 8460, 8067, 10233, 9969, 5343, 3257, 12969, 13647, 916, 13263};
static const size_t p1_tbl[] = {0, 1, 0, 3, 11, 0, 27, 91, 0, 0, 219, 1243, 3291, 7387};
static const size_t pq_tbl[] = {0, 7791, 0, 5843, 8848, 0, 255, 2392, 0, 0, 4036, 457, 13506, 10902};
#elif defined(PQF_T7_VARIANT)
#define PQF_INV_MAX_ITER 16
static const size_t p0_tbl[] = {0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384};
static const size_t pt_tbl[] = {0, 31491, 47236, 11809, 12547, 37690, 62626, 63, 3969, 7711, 5457, 51817, 58478, 60108, 3618, 52857};
static const size_t p1_tbl[] = {0, 1, 0, 0, 0, 0, 0, 0, 0, 3, 515, 0, 1539, 5635, 13827, 30211};
static const size_t pq_tbl[] = {0, 31491, 0, 0, 0, 0, 0, 0, 0, 23618, 24300, 0, 36948, 34362, 60203, 34946};
#elif defined(PQF_T9_VARIANT)
#define PQF_INV_MAX_ITER 17
static const size_t p0_tbl[] = {0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768};
static const size_t pt_tbl[] = {0, 51522, 25761, 32201, 85735, 20863, 11137, 72040, 905, 97724, 57979, 95695, 101615, 81367, 75939, 33269, 41498};
static const size_t p1_tbl[] = {0, 0, 0, 0, 0, 0, 0, 1, 0, 129, 0, 0, 641, 0, 0, 4737, 37505};
static const size_t pq_tbl[] = {0, 0, 0, 0, 0, 0, 0, 51522, 0, 51974, 0, 0, 11054, 0, 0, 71514, 49572};
#else
#define PQF_INV_MAX_ITER 16
static const size_t p0_tbl[] = {0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384};
static const size_t pt_tbl[] = {0, 16494, 8247, 26802, 22292, 17096, 8396, 32584, 30461, 14185, 26512, 32135, 190, 3113, 25578, 2913};
static const size_t p1_tbl[] = {0, 0, 0, 1, 9, 0, 25, 89, 0, 0, 0, 0, 0, 0, 0, 217};
static const size_t pq_tbl[] = {0, 0, 0, 16494, 11146, 0, 19104, 20046, 0, 0, 0, 0, 0, 0, 0, 31836};
#endif

static int pqf_inv(uint8_t *inv_a, const uint8_t *a)
{
	uint8_t *f = (uint8_t *)malloc(PADDED_R_SIZE_BYTES);
	uint8_t *g = (uint8_t *)malloc(PADDED_R_SIZE_BYTES);
	int rc = -1;
	if (!f || !g)
		goto cleanup;
	trike_assign(a, f, R_ZMM_SIZE_BYTES, PADDED_R_SIZE_BYTES);
	trike_assign(a, inv_a, R_ZMM_SIZE_BYTES, PADDED_R_SIZE_BYTES);
	trike_setz(g, PADDED_R_SIZE_BYTES);

	for (size_t i = 1; i < PQF_INV_MAX_ITER; i++) {
		if (pqf_k_sqr(g, f, p0_tbl[i], pt_tbl[i]))
			goto cleanup;
		if (pqf_mul(f, f, g))
			goto cleanup;
		if (p1_tbl[i]) {
			if (pqf_k_sqr(g, f, p1_tbl[i], pq_tbl[i]))
				goto cleanup;
			if (pqf_mul(inv_a, inv_a, g))
				goto cleanup;
		}
	}
	rc = pqf_mul(inv_a, inv_a, inv_a);
cleanup:
	free(g);
	free(f);
	return rc;
}

void gf2x_add(uint8_t *c, const uint8_t *a, const uint8_t *b)
{
	size_t i = 0;
	for (; i + 16 <= R_SIZE_BYTES; i += 16)
		vst1q_u8(c + i, veorq_u8(vld1q_u8(a + i), vld1q_u8(b + i)));
	for (; i < R_SIZE_BYTES; i++)
		c[i] = (uint8_t)(a[i] ^ b[i]);
}

/* out = in * x^shift mod (x^PARAM_R - 1), word-level equivalent of the
 * reference byte-at-a-time shift plus fold. */
static int pqf_shift(uint8_t *out, const uint8_t *in, uint32_t shift)
{
	const size_t n = R_SIZE_64;
	const unsigned top = R_64_LAST_BITS;
	uint32_t sh = shift % PARAM_R;
	unsigned bs = sh & 63;
	size_t bw = sh >> 6;

	uint64_t *v = (uint64_t *)malloc(n * sizeof(uint64_t));
	uint64_t *t = (uint64_t *)calloc(2 * n, sizeof(uint64_t));
	if (v == NULL || t == NULL) {
		free(t);
		free(v);
		return -1;
	}
	memcpy(v, in, R_SIZE_BYTES);
	memset((uint8_t *)v + R_SIZE_BYTES, 0, n * sizeof(uint64_t) - R_SIZE_BYTES);
	if (bs == 0) {
		for (size_t j = 0; j < n; j++)
			t[bw + j] = v[j];
	} else {
		t[bw] = v[0] << bs;
		for (size_t j = 1; j < n; j++)
			t[bw + j] = (v[j] << bs) | (v[j - 1] >> (64 - bs));
		t[bw + n] = v[n - 1] >> (64 - bs);
	}
	size_t j = 0;
	for (; j + 2 <= n; j += 2) {
		uint64x2_t lo = vld1q_u64(t + j);
		uint64x2_t mid = vld1q_u64(t + j + n - 1);
		uint64x2_t hi = vld1q_u64(t + j + n);
		uint64x2_t sum = veorq_u64(lo, vshrq_n_u64(mid, R_64_LAST_BITS));
		sum = veorq_u64(sum, vshlq_n_u64(hi, 64 - R_64_LAST_BITS));
		vst1q_u64(v + j, sum);
	}
	for (; j < n; j++)
		v[j] = t[j] ^ (t[j + n - 1] >> top) ^ (t[j + n] << (64 - top));
	v[n - 1] &= R_64_LAST_MASK;
	memcpy(out, v, R_SIZE_BYTES);
	free(t);
	free(v);
	return 0;
}

#ifdef PQF_T2_VARIANT
void gf2x_mul(uint8_t *c, const uint8_t *a, const uint8_t *b) { (void)pqf_mul(c, a, b); }
void gf2x_inv(uint8_t *inv_a, const uint8_t *a) { (void)pqf_inv(inv_a, a); }
void gf2x_shift(uint8_t *out, const uint8_t *in, uint32_t shift) { (void)pqf_shift(out, in, shift); }
#else
int gf2x_mul(uint8_t *c, const uint8_t *a, const uint8_t *b) { return pqf_mul(c, a, b); }
int gf2x_inv(uint8_t *inv_a, const uint8_t *a) { return pqf_inv(inv_a, a); }
int gf2x_shift(uint8_t *out, const uint8_t *in, uint32_t shift) { return pqf_shift(out, in, shift); }
#endif
