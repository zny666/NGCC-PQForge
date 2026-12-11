/* zbc carry-less multiply helpers for the GreatWall block layer.
 *
 * C99 `inline` rather than `static inline`: the reference's block-level
 * functions are non-static inline, and a static callee inside one of those is
 * both a warning and a link hazard. clmul_rvv.c supplies the external
 * definitions.
 */
#ifndef PQF_GREATWALL_CLMUL_RVV_H
#define PQF_GREATWALL_CLMUL_RVV_H

#include <stdint.h>

inline uint64_t pqf_gw_clmul(uint64_t a, uint64_t b)
{
	uint64_t r;
	__asm__("clmul %0,%1,%2" : "=r"(r) : "r"(a), "r"(b));
	return r;
}

inline uint64_t pqf_gw_clmulh(uint64_t a, uint64_t b)
{
	uint64_t r;
	__asm__("clmulh %0,%1,%2" : "=r"(r) : "r"(a), "r"(b));
	return r;
}

#endif
