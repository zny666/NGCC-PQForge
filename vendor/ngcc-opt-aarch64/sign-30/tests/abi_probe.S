/* SPDX-License-Identifier: MIT */
#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 2
.globl SYM(pqf_abi_probe)
/* probe(fn,a0,a1,a2,a3,a4,a5): integer/pointer arguments only. */
SYM(pqf_abi_probe):
  sub sp, sp, #160
  stp x29, x30, [sp]
  stp x19, x20, [sp, #16]
  stp x21, x22, [sp, #32]
  stp x23, x24, [sp, #48]
  stp x25, x26, [sp, #64]
  stp x27, x28, [sp, #80]
  stp d8, d9, [sp, #96]
  stp d10, d11, [sp, #112]
  stp d12, d13, [sp, #128]
  stp d14, d15, [sp, #144]
  mov x16, x0
  mov x0, x1
  mov x1, x2
  mov x2, x3
  mov x3, x4
  mov x4, x5
  mov x5, x6
  mov x19, #19
  mov x20, #20
  mov x21, #21
  mov x22, #22
  mov x23, #23
  mov x24, #24
  mov x25, #25
  mov x26, #26
  mov x27, #27
  mov x28, #28
  mov x29, #29
  fmov d8, x19
  fmov d9, x19
  fmov d10, x19
  fmov d11, x19
  fmov d12, x19
  fmov d13, x19
  fmov d14, x19
  fmov d15, x19
  blr x16
  mov x0, #0
.macro CHECKX reg, expected
  cmp \reg, #\expected
  cset x9, ne
  orr x0, x0, x9
.endm
  CHECKX x19, 19
  CHECKX x20, 20
  CHECKX x21, 21
  CHECKX x22, 22
  CHECKX x23, 23
  CHECKX x24, 24
  CHECKX x25, 25
  CHECKX x26, 26
  CHECKX x27, 27
  CHECKX x28, 28
  CHECKX x29, 29
.macro CHECKD reg
  fmov x10, \reg
  cmp x10, #19
  cset x9, ne
  orr x0, x0, x9
.endm
  CHECKD d8
  CHECKD d9
  CHECKD d10
  CHECKD d11
  CHECKD d12
  CHECKD d13
  CHECKD d14
  CHECKD d15
  mov x9, sp
  and x9, x9, #15
  orr x0, x0, x9
  ldp d8, d9, [sp, #96]
  ldp d10, d11, [sp, #112]
  ldp d12, d13, [sp, #128]
  ldp d14, d15, [sp, #144]
  ldp x19, x20, [sp, #16]
  ldp x21, x22, [sp, #32]
  ldp x23, x24, [sp, #48]
  ldp x25, x26, [sp, #64]
  ldp x27, x28, [sp, #80]
  ldp x29, x30, [sp]
  add sp, sp, #160
  ret
.globl SYM(pqf_abi_bad_x19)
SYM(pqf_abi_bad_x19):
  mov x19, #0
  ret
.globl SYM(pqf_abi_bad_d8)
SYM(pqf_abi_bad_d8):
  fmov d8, xzr
  ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",@progbits
#endif
