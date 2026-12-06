/* SPDX-License-Identifier: MIT
 * Profile-local GF384 leaves. Packed little-endian polynomial bytes.
 * x0=out[48], x1=lhs[48], x2=rhs[48 or 8]. All loads precede stores.
 * Clobbers x3-x5, v0-v5, v16-v29, v31; preserves SP and all callee saves.
 */
#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 2

/* Three-PMULL 128x128 Karatsuba; result v22:v23, low first. */
.macro MUL128 a, b
  pmull v22.1q, \a\().1d, \b\().1d
  pmull2 v23.1q, \a\().2d, \b\().2d
  ext v24.16b, \a\().16b, \a\().16b, #8
  ext v25.16b, \b\().16b, \b\().16b, #8
  eor v24.16b, v24.16b, \a\().16b
  eor v25.16b, v25.16b, \b\().16b
  pmull v26.1q, v24.1d, v25.1d
  eor v26.16b, v26.16b, v22.16b
  eor v26.16b, v26.16b, v23.16b
  ext v27.16b, v31.16b, v26.16b, #8
  eor v22.16b, v22.16b, v27.16b
  ext v27.16b, v26.16b, v31.16b, #8
  eor v23.16b, v23.16b, v27.16b
.endm
.macro ACC lo, hi
  eor \lo\().16b, \lo\().16b, v22.16b
  eor \hi\().16b, \hi\().16b, v23.16b
.endm

/* Fold the immutable high 384 bits by x^l, collecting overflow in x4. */
.macro FOLD l, r
  shl v22.2d, v3.2d, #\l
  ushr v23.2d, v3.2d, #\r
  ext v24.16b, v31.16b, v23.16b, #8
  eor v22.16b, v22.16b, v24.16b
  eor v0.16b, v0.16b, v22.16b
  shl v22.2d, v4.2d, #\l
  ushr v24.2d, v4.2d, #\r
  ext v25.16b, v23.16b, v24.16b, #8
  eor v22.16b, v22.16b, v25.16b
  eor v1.16b, v1.16b, v22.16b
  shl v22.2d, v5.2d, #\l
  ushr v23.2d, v5.2d, #\r
  ext v25.16b, v24.16b, v23.16b, #8
  eor v22.16b, v22.16b, v25.16b
  eor v2.16b, v2.16b, v22.16b
  umov x3, v23.d[1]
  eor x4, x4, x3
.endm

.globl SYM(pqf_gf384_mul)
SYM(pqf_gf384_mul):
  ldp q16, q17, [x1]
  ldr q18, [x1, #32]
  ldp q19, q20, [x2]
  ldr q21, [x2, #32]
  movi v31.16b, #0
  movi v0.16b, #0
  movi v1.16b, #0
  movi v2.16b, #0
  movi v3.16b, #0
  movi v4.16b, #0
  movi v5.16b, #0
  /* Diagonals contribute to their direct and two cross-subtraction slots. */
  MUL128 v16, v19
  ACC v0, v1
  ACC v1, v2
  ACC v2, v3
  MUL128 v17, v20
  ACC v2, v3
  ACC v1, v2
  ACC v3, v4
  MUL128 v18, v21
  ACC v4, v5
  ACC v2, v3
  ACC v3, v4
  eor v28.16b, v16.16b, v17.16b
  eor v29.16b, v19.16b, v20.16b
  MUL128 v28, v29
  ACC v1, v2
  eor v28.16b, v16.16b, v18.16b
  eor v29.16b, v19.16b, v21.16b
  MUL128 v28, v29
  ACC v2, v3
  eor v28.16b, v17.16b, v18.16b
  eor v29.16b, v20.16b, v21.16b
  MUL128 v28, v29
  ACC v3, v4
  b .Lreduce384

.p2align 2
.globl SYM(pqf_gf384_mul64)
SYM(pqf_gf384_mul64):
  ldp q16, q17, [x1]
  ldr q18, [x1, #32]
  ldr d19, [x2]
  dup v19.2d, v19.d[0]
  movi v31.16b, #0
  pmull v22.1q, v16.1d, v19.1d
  pmull2 v23.1q, v16.2d, v19.2d
  pmull v24.1q, v17.1d, v19.1d
  pmull2 v25.1q, v17.2d, v19.2d
  pmull v26.1q, v18.1d, v19.1d
  pmull2 v27.1q, v18.2d, v19.2d
  ext v0.16b, v31.16b, v23.16b, #8
  eor v0.16b, v0.16b, v22.16b
  ext v1.16b, v23.16b, v31.16b, #8
  eor v1.16b, v1.16b, v24.16b
  ext v28.16b, v31.16b, v25.16b, #8
  eor v1.16b, v1.16b, v28.16b
  ext v2.16b, v25.16b, v31.16b, #8
  eor v2.16b, v2.16b, v26.16b
  ext v28.16b, v31.16b, v27.16b, #8
  eor v2.16b, v2.16b, v28.16b
  ext v3.16b, v27.16b, v31.16b, #8
  movi v4.16b, #0
  movi v5.16b, #0
.Lreduce384:
  /* P=L+x^384 H; L ^= H*(1+x^6+x^15+x^16). */
  eor v0.16b, v0.16b, v3.16b
  eor v1.16b, v1.16b, v4.16b
  eor v2.16b, v2.16b, v5.16b
  mov x4, #0
  FOLD 6, 58
  FOLD 15, 49
  FOLD 16, 48
  /* Overflow C has at most 16 bits; C*mod_low has degree <=31. */
  umov x5, v0.d[0]
  eor x5, x5, x4
  eor x5, x5, x4, lsl #6
  eor x5, x5, x4, lsl #15
  eor x5, x5, x4, lsl #16
  ins v0.d[0], x5
  stp q0, q1, [x0]
  str q2, [x0, #32]
  ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",@progbits
#endif
