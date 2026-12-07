/* SPDX-License-Identifier: MIT
 * Characteristic-two additions are byte XORs.
 */
#include "origami.h"
#include "../../../ngcc/sign-18/Implementations and Test_Vectors/Implementations/Reference_Implementation/Origami-128/origami_gf.h"
static inline gf_t fast_add(gf_t a, gf_t b) { return a ^ b; }
static inline void fast_set_add(gf_t *a, gf_t b) { *a ^= b; }
#if ORIGAMI_q != 16
#error "The XOR path requires GF(16)"
#endif
#define gf_add fast_add
#define gf_sub fast_add
#define gf_set_add fast_set_add
#include "origami_core.c"
