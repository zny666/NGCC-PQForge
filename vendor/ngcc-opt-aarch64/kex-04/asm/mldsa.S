/* ML-DSA radix-2^32 Montgomery arithmetic. No saturating products or SVE. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.macro modulus
    mov w3, #0xe001
    movk w3, #0x7f, lsl #16
    mov w4, #0x2001
    movk w4, #0x380, lsl #16
    dup v30.4s, w3
    dup v31.4s, w4
.endm
.macro mont32 dst, a, b
    smull v24.2d, \a\().2s, \b\().2s
    smull2 v25.2d, \a\().4s, \b\().4s
    mul v26.4s, \a\().4s, \b\().4s
    mul v26.4s, v26.4s, v31.4s
    smlsl v24.2d, v26.2s, v30.2s
    smlsl2 v25.2d, v26.4s, v30.4s
    shrn \dst\().2s, v24.2d, #32
    shrn2 \dst\().4s, v25.2d, #32
.endm
.macro forward
    mont32 v2, v1, v28
    sub v1.4s, v0.4s, v2.4s
    add v0.4s, v0.4s, v2.4s
.endm
.macro inverse
    add v2.4s, v0.4s, v1.4s
    sub v1.4s, v0.4s, v1.4s
    mov v0.16b, v2.16b
    mont32 v1, v1, v28
.endm
.p2align 4
.globl SYM(pqf_mldsa_ntt)
SYM(pqf_mldsa_ntt):
    modulus
    add x6, x1, #4
    add x8, x0, #1024
    mov x5, #512
1:
    mov x7, x0
    cmp x5, #16
    b.lo 5f
2:
    ld1r {v28.4s}, [x6], #4
    add x9, x7, x5
    mov x10, x9
3:
    ldr q0, [x7]
    ldr q1, [x9]
    forward
    str q0, [x7], #16
    str q1, [x9], #16
    cmp x7, x10
    b.lo 3b
    mov x7, x9
    cmp x7, x8
    b.lo 2b
    lsr x5, x5, #1
    b 1b
5:
    cmp x5, #4
    b.eq 7f
6:
    ld2 {v0.2d, v1.2d}, [x7]
    ldr d28, [x6], #8
    dup v27.4s, v28.s[0]
    dup v28.4s, v28.s[1]
    zip1 v28.2d, v27.2d, v28.2d
    forward
    st2 {v0.2d, v1.2d}, [x7], #32
    cmp x7, x8
    b.lo 6b
    mov x5, #4
    b 1b
7:
    ld2 {v0.4s, v1.4s}, [x7]
    ldr q28, [x6], #16
    forward
    st2 {v0.4s, v1.4s}, [x7], #32
    cmp x7, x8
    b.lo 7b
    ret

.p2align 4
.globl SYM(pqf_mldsa_invntt)
SYM(pqf_mldsa_invntt):
    modulus
    add x6, x1, #1020
    add x8, x0, #1024
    mov x7, x0
8:
    ld2 {v0.4s, v1.4s}, [x7]
    ldur q28, [x6, #-12]
    sub x6, x6, #16
    rev64 v28.4s, v28.4s
    ext v28.16b, v28.16b, v28.16b, #8
    neg v28.4s, v28.4s
    inverse
    st2 {v0.4s, v1.4s}, [x7], #32
    cmp x7, x8
    b.lo 8b
    mov x7, x0
9:
    ld2 {v0.2d, v1.2d}, [x7]
    ldur d28, [x6, #-4]
    sub x6, x6, #8
    rev64 v28.4s, v28.4s
    dup v27.4s, v28.s[0]
    dup v28.4s, v28.s[1]
    zip1 v28.2d, v27.2d, v28.2d
    neg v28.4s, v28.4s
    inverse
    st2 {v0.2d, v1.2d}, [x7], #32
    cmp x7, x8
    b.lo 9b
    mov x5, #16
10:
    mov x7, x0
11:
    ldr w11, [x6], #-4
    neg w11, w11
    dup v28.4s, w11
    add x9, x7, x5
    mov x10, x9
12:
    ldr q0, [x7]
    ldr q1, [x9]
    inverse
    str q0, [x7], #16
    str q1, [x9], #16
    cmp x7, x10
    b.lo 12b
    mov x7, x9
    cmp x7, x8
    b.lo 11b
    lsl x5, x5, #1
    cmp x5, #512
    b.ls 10b
    mov w11, #41978
    dup v28.4s, w11
    mov x7, x0
13:
    ldr q0, [x7]
    mont32 v0, v0, v28
    str q0, [x7], #16
    cmp x7, x8
    b.lo 13b
    ret

.p2align 4
.globl SYM(pqf_mldsa_pointwise)
SYM(pqf_mldsa_pointwise):
    modulus
    mov w5, #64
14:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    mont32 v0, v0, v1
    str q0, [x0], #16
    subs w5, w5, #1
    b.ne 14b
    ret

.p2align 4
.globl SYM(pqf_mldsa_reduce)
SYM(pqf_mldsa_reduce):
    modulus
    mov w5, #64
    mov w6, #0x400000
    dup v28.4s, w6
15:
    ldr q0, [x0]
    add v1.4s, v0.4s, v28.4s
    sshr v1.4s, v1.4s, #23
    mls v0.4s, v1.4s, v30.4s
    str q0, [x0], #16
    subs w5, w5, #1
    b.ne 15b
    ret

.p2align 4
.globl SYM(pqf_mldsa_caddq)
SYM(pqf_mldsa_caddq):
    modulus
    mov w5, #64
16:
    ldr q0, [x0]
    sshr v1.4s, v0.4s, #31
    and v1.16b, v1.16b, v30.16b
    add v0.4s, v0.4s, v1.4s
    str q0, [x0], #16
    subs w5, w5, #1
    b.ne 16b
    ret

.macro binary op
    mov w3, #64
17:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    \op v0.4s, v0.4s, v1.4s
    str q0, [x0], #16
    subs w3, w3, #1
    b.ne 17b
    ret
.endm
.p2align 4
.globl SYM(pqf_mldsa_add)
SYM(pqf_mldsa_add):
    binary add
.p2align 4
.globl SYM(pqf_mldsa_sub)
SYM(pqf_mldsa_sub):
    binary sub
.p2align 4
.globl SYM(pqf_mldsa_shiftl)
SYM(pqf_mldsa_shiftl):
    mov w3, #64
18:
    ldr q0, [x0]
    shl v0.4s, v0.4s, #13
    str q0, [x0], #16
    subs w3, w3, #1
    b.ne 18b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
