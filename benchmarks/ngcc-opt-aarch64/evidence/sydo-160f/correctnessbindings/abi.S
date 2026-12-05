.text
.p2align 2
.globl _abi_check
_abi_check:
  stp x29, x30, [sp, #-176]!
  mov x29, sp
  stp x19, x20, [sp, #16]
  stp x21, x22, [sp, #32]
  stp x23, x24, [sp, #48]
  stp x25, x26, [sp, #64]
  stp x27, x28, [sp, #80]
  stp d8, d9, [sp, #96]
  stp d10, d11, [sp, #112]
  stp d12, d13, [sp, #128]
  stp d14, d15, [sp, #144]
  mov x8, sp
  str x8, [sp, #160]
  mov x16, x4
.macro seed_x r, value
  mov \r, #\value
.endm
  seed_x x19, 19
  seed_x x20, 20
  seed_x x21, 21
  seed_x x22, 22
  seed_x x23, 23
  seed_x x24, 24
  seed_x x25, 25
  seed_x x26, 26
  seed_x x27, 27
  seed_x x28, 28
.macro seed_d r, value
  mov x8, #\value
  fmov \r, x8
.endm
  seed_d d8, 8
  seed_d d9, 9
  seed_d d10, 10
  seed_d d11, 11
  seed_d d12, 12
  seed_d d13, 13
  seed_d d14, 14
  seed_d d15, 15
  blr x16
  mov w0, #0
.macro check_x r, value
  cmp \r, #\value
  cset w8, ne
  orr w0, w0, w8
.endm
  check_x x19, 19
  check_x x20, 20
  check_x x21, 21
  check_x x22, 22
  check_x x23, 23
  check_x x24, 24
  check_x x25, 25
  check_x x26, 26
  check_x x27, 27
  check_x x28, 28
.macro check_d r, value
  fmov x9, \r
  cmp x9, #\value
  cset w8, ne
  orr w0, w0, w8
.endm
  check_d d8, 8
  check_d d9, 9
  check_d d10, 10
  check_d d11, 11
  check_d d12, 12
  check_d d13, 13
  check_d d14, 14
  check_d d15, 15
  ldr x9, [sp, #160]
  cmp x29, x9
  cset w8, ne
  orr w0, w0, w8
  mov x8, sp
  cmp x8, x9
  cset w8, ne
  orr w0, w0, w8
  ldp x19, x20, [sp, #16]
  ldp x21, x22, [sp, #32]
  ldp x23, x24, [sp, #48]
  ldp x25, x26, [sp, #64]
  ldp x27, x28, [sp, #80]
  ldp d8, d9, [sp, #96]
  ldp d10, d11, [sp, #112]
  ldp d12, d13, [sp, #128]
  ldp d14, d15, [sp, #144]
  ldp x29, x30, [sp], #176
  ret

.globl _abi_bad_x
_abi_bad_x:
  mov x19, #0
  ret
.globl _abi_bad_d
_abi_bad_d:
  fmov d8, xzr
  ret
