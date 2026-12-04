#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
/* (a[8], b[8], out[15]), modulo 2^32. All eight products of
 * each row use two independent four-lane MLAs, including unaligned rows. */
.globl SYM(pqf_atlas_schoolbook32)
SYM(pqf_atlas_schoolbook32):
    movi v0.4s, #0
    str q0, [x2]
    str q0, [x2, #16]
    str q0, [x2, #32]
    str d0, [x2, #48]
    str s0, [x2, #56]
    ldp q1, q2, [x1]
    mov x3, #8
Lsb32:
    ld1r {v3.4s}, [x0], #4
    ldp q4, q5, [x2]
    mla v4.4s, v1.4s, v3.4s
    mla v5.4s, v2.4s, v3.4s
    stp q4, q5, [x2]
    add x2, x2, #4
    subs x3, x3, #1
    b.ne Lsb32
    ret

/* The 512 implementation uses uint64_t intermediates throughout Toom,
 * including its unusual 32-bit inverse constants. Do not narrow here. */
.p2align 4
.globl SYM(pqf_atlas_schoolbook64)
SYM(pqf_atlas_schoolbook64):
    movi v0.2d, #0
    stp q0, q0, [x2]
    stp q0, q0, [x2, #32]
    stp q0, q0, [x2, #64]
    str q0, [x2, #96]
    str d0, [x2, #112]
    ldp x4, x5, [x1]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x10, x11, [x1, #48]
    mov x3, #8
Lsb64:
    ldr x12, [x0], #8
    ldp x13, x14, [x2]
    madd x13, x12, x4, x13
    madd x14, x12, x5, x14
    stp x13, x14, [x2]
    ldp x13, x14, [x2, #16]
    madd x13, x12, x6, x13
    madd x14, x12, x7, x14
    stp x13, x14, [x2, #16]
    ldp x13, x14, [x2, #32]
    madd x13, x12, x8, x13
    madd x14, x12, x9, x14
    stp x13, x14, [x2, #32]
    ldp x13, x14, [x2, #48]
    madd x13, x12, x10, x13
    madd x14, x12, x11, x14
    stp x13, x14, [x2, #48]
    add x2, x2, #8
    subs x3, x3, #1
    b.ne Lsb64
    ret

/* (points[7], out, coefficient_count, output_stride), exact original
 * interpolation sequence. MUL wraps before USHR, not after it. */
.macro interpolate32
    add v1.4s, v1.4s, v4.4s
    sub v5.4s, v5.4s, v4.4s
    sub v3.4s, v3.4s, v2.4s
    ushr v3.4s, v3.4s, #1
    sub v4.4s, v4.4s, v0.4s
    shl v21.4s, v6.4s, #6
    sub v4.4s, v4.4s, v21.4s
    shl v4.4s, v4.4s, #1
    add v4.4s, v4.4s, v5.4s
    add v2.4s, v2.4s, v3.4s
    shl v21.4s, v2.4s, #6
    sub v1.4s, v1.4s, v21.4s
    sub v1.4s, v1.4s, v2.4s
    sub v2.4s, v2.4s, v6.4s
    sub v2.4s, v2.4s, v0.4s
    mla v1.4s, v2.4s, v19.4s
    shl v21.4s, v2.4s, #3
    sub v4.4s, v4.4s, v21.4s
    mul v4.4s, v4.4s, v16.4s
    ushr v4.4s, v4.4s, #3
    add v5.4s, v5.4s, v1.4s
    shl v21.4s, v3.4s, #4
    add v1.4s, v1.4s, v21.4s
    mul v1.4s, v1.4s, v17.4s
    ushr v1.4s, v1.4s, #1
    add v3.4s, v3.4s, v1.4s
    neg v3.4s, v3.4s
    mul v21.4s, v1.4s, v20.4s
    sub v5.4s, v21.4s, v5.4s
    mul v5.4s, v5.4s, v18.4s
    ushr v5.4s, v5.4s, #2
    sub v2.4s, v2.4s, v4.4s
    sub v1.4s, v1.4s, v5.4s
.endm
.macro accumulate reg, tail=0
.if \tail
    ld1 {v22.s}[0], [x12]
    add v22.4s, v22.4s, \reg
    st1 {v22.s}[0], [x12]
.else
    ldr q22, [x12]
    add v22.4s, v22.4s, \reg
    str q22, [x12]
.endif
    add x12, x12, x3
.endm
.p2align 4
.globl SYM(pqf_atlas_interpolate32)
SYM(pqf_atlas_interpolate32):
    ldp x4, x5, [x0]
    ldp x6, x7, [x0, #16]
    ldp x8, x9, [x0, #32]
    ldr x10, [x0, #48]
    lsl x3, x3, #2
    mov w11, #0xaaab
    movk w11, #0xaaaa, lsl #16
    dup v16.4s, w11
    mov w11, #0x8e39
    movk w11, #0x38e3, lsl #16
    dup v17.4s, w11
    mov w11, #0xeeef
    movk w11, #0xeeee, lsl #16
    dup v18.4s, w11
    movi v19.4s, #45
    movi v20.4s, #30
    cmp x2, #4
    b.lo Ltail32
Linterp32:
    ldr q0, [x4], #16
    ldr q1, [x5], #16
    ldr q2, [x6], #16
    ldr q3, [x7], #16
    ldr q4, [x8], #16
    ldr q5, [x9], #16
    ldr q6, [x10], #16
    interpolate32
    mov x12, x1
    accumulate v6.4s
    accumulate v5.4s
    accumulate v4.4s
    accumulate v3.4s
    accumulate v2.4s
    accumulate v1.4s
    accumulate v0.4s
    add x1, x1, #16
    sub x2, x2, #4
    cmp x2, #4
    b.hs Linterp32
Ltail32:
    cbz x2, Linterp_done
    ld1 {v0.s}[0], [x4], #4
    ld1 {v1.s}[0], [x5], #4
    ld1 {v2.s}[0], [x6], #4
    ld1 {v3.s}[0], [x7], #4
    ld1 {v4.s}[0], [x8], #4
    ld1 {v5.s}[0], [x9], #4
    ld1 {v6.s}[0], [x10], #4
    interpolate32
    mov x12, x1
    accumulate v6.4s, 1
    accumulate v5.4s, 1
    accumulate v4.4s, 1
    accumulate v3.4s, 1
    accumulate v2.4s, 1
    accumulate v1.4s, 1
    accumulate v0.4s, 1
    add x1, x1, #4
    subs x2, x2, #1
    b.ne Ltail32
Linterp_done:
    ret

/* (input[4*block], output_points[7], block). Block is a multiple of 4. */
.p2align 4
.globl SYM(pqf_atlas_evaluate32)
SYM(pqf_atlas_evaluate32):
    ldp x4, x5, [x1]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldr x10, [x1, #48]
    lsl x15, x2, #2
    add x11, x0, x15
    add x12, x11, x15
    add x13, x12, x15
Leval32:
    ldr q0, [x0], #16
    ldr q1, [x11], #16
    ldr q2, [x12], #16
    ldr q3, [x13], #16
    str q3, [x4], #16
    str q0, [x10], #16
    add v4.4s, v0.4s, v2.4s
    add v5.4s, v1.4s, v3.4s
    add v6.4s, v4.4s, v5.4s
    sub v7.4s, v4.4s, v5.4s
    str q6, [x6], #16
    str q7, [x7], #16
    shl v4.4s, v0.4s, #2
    add v4.4s, v4.4s, v2.4s
    shl v4.4s, v4.4s, #1
    shl v5.4s, v1.4s, #2
    add v5.4s, v5.4s, v3.4s
    add v6.4s, v4.4s, v5.4s
    sub v7.4s, v4.4s, v5.4s
    str q6, [x8], #16
    str q7, [x9], #16
    shl v4.4s, v3.4s, #3
    shl v5.4s, v2.4s, #2
    add v4.4s, v4.4s, v5.4s
    shl v5.4s, v1.4s, #1
    add v4.4s, v4.4s, v5.4s
    add v4.4s, v4.4s, v0.4s
    str q4, [x5], #16
    subs x2, x2, #4
    b.ne Leval32
    ret
/* Two uint64_t lanes, low-64 product by a duplicated uint32_t constant.
 * Cross terms are shifted before addition; no 32-bit interpolation narrowing. */
.macro multiply64 dst, src, constant
    uzp1 v24.4s, \src\().4s, \src\().4s
    uzp2 v25.4s, \src\().4s, \src\().4s
    umull v26.2d, v24.2s, \constant\().2s
    mul v25.2s, v25.2s, \constant\().2s
    shll v25.2d, v25.2s, #32
    add \dst\().2d, v26.2d, v25.2d
.endm
.macro interpolate64
    add v1.2d, v1.2d, v4.2d
    sub v5.2d, v5.2d, v4.2d
    sub v3.2d, v3.2d, v2.2d
    ushr v3.2d, v3.2d, #1
    sub v4.2d, v4.2d, v0.2d
    shl v21.2d, v6.2d, #6
    sub v4.2d, v4.2d, v21.2d
    shl v4.2d, v4.2d, #1
    add v4.2d, v4.2d, v5.2d
    add v2.2d, v2.2d, v3.2d
    shl v21.2d, v2.2d, #6
    sub v1.2d, v1.2d, v21.2d
    sub v1.2d, v1.2d, v2.2d
    sub v2.2d, v2.2d, v6.2d
    sub v2.2d, v2.2d, v0.2d
    multiply64 v21, v2, v19
    add v1.2d, v1.2d, v21.2d
    shl v21.2d, v2.2d, #3
    sub v4.2d, v4.2d, v21.2d
    multiply64 v4, v4, v16
    ushr v4.2d, v4.2d, #3
    add v5.2d, v5.2d, v1.2d
    shl v21.2d, v3.2d, #4
    add v1.2d, v1.2d, v21.2d
    multiply64 v1, v1, v17
    ushr v1.2d, v1.2d, #1
    add v3.2d, v3.2d, v1.2d
    neg v3.2d, v3.2d
    multiply64 v21, v1, v20
    sub v5.2d, v21.2d, v5.2d
    multiply64 v5, v5, v18
    ushr v5.2d, v5.2d, #2
    sub v2.2d, v2.2d, v4.2d
    sub v1.2d, v1.2d, v5.2d
.endm
.macro accumulate64 reg, tail=0
.if \tail
    ld1 {v22.d}[0], [x12]
    add v22.2d, v22.2d, \reg
    st1 {v22.d}[0], [x12]
.else
    ldr q22, [x12]
    add v22.2d, v22.2d, \reg
    str q22, [x12]
.endif
    add x12, x12, x3
.endm
.p2align 4
.globl SYM(pqf_atlas_interpolate64)
SYM(pqf_atlas_interpolate64):
    ldp x4, x5, [x0]
    ldp x6, x7, [x0, #16]
    ldp x8, x9, [x0, #32]
    ldr x10, [x0, #48]
    lsl x3, x3, #3
    mov w11, #0xaaab
    movk w11, #0xaaaa, lsl #16
    dup v16.4s, w11
    mov w11, #0x8e39
    movk w11, #0x38e3, lsl #16
    dup v17.4s, w11
    mov w11, #0xeeef
    movk w11, #0xeeee, lsl #16
    dup v18.4s, w11
    movi v19.4s, #45
    movi v20.4s, #30
    cmp x2, #2
    b.lo Ltail64
Linterp64:
    ldr q0, [x4], #16
    ldr q1, [x5], #16
    ldr q2, [x6], #16
    ldr q3, [x7], #16
    ldr q4, [x8], #16
    ldr q5, [x9], #16
    ldr q6, [x10], #16
    interpolate64
    mov x12, x1
    accumulate64 v6.2d
    accumulate64 v5.2d
    accumulate64 v4.2d
    accumulate64 v3.2d
    accumulate64 v2.2d
    accumulate64 v1.2d
    accumulate64 v0.2d
    add x1, x1, #16
    sub x2, x2, #2
    cmp x2, #2
    b.hs Linterp64
Ltail64:
    cbz x2, Linterp64_done
    ld1 {v0.d}[0], [x4]
    ld1 {v1.d}[0], [x5]
    ld1 {v2.d}[0], [x6]
    ld1 {v3.d}[0], [x7]
    ld1 {v4.d}[0], [x8]
    ld1 {v5.d}[0], [x9]
    ld1 {v6.d}[0], [x10]
    interpolate64
    mov x12, x1
    accumulate64 v6.2d, 1
    accumulate64 v5.2d, 1
    accumulate64 v4.2d, 1
    accumulate64 v3.2d, 1
    accumulate64 v2.2d, 1
    accumulate64 v1.2d, 1
    accumulate64 v0.2d, 1
Linterp64_done:
    ret

.p2align 4
.globl SYM(pqf_atlas_evaluate64)
SYM(pqf_atlas_evaluate64):
    ldp x4, x5, [x1]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldr x10, [x1, #48]
    lsl x15, x2, #3
    add x11, x0, x15
    add x12, x11, x15
    add x13, x12, x15
Leval64:
    ldr q0, [x0], #16
    ldr q1, [x11], #16
    ldr q2, [x12], #16
    ldr q3, [x13], #16
    str q3, [x4], #16
    str q0, [x10], #16
    add v4.2d, v0.2d, v2.2d
    add v5.2d, v1.2d, v3.2d
    add v6.2d, v4.2d, v5.2d
    sub v7.2d, v4.2d, v5.2d
    str q6, [x6], #16
    str q7, [x7], #16
    shl v4.2d, v0.2d, #2
    add v4.2d, v4.2d, v2.2d
    shl v4.2d, v4.2d, #1
    shl v5.2d, v1.2d, #2
    add v5.2d, v5.2d, v3.2d
    add v6.2d, v4.2d, v5.2d
    sub v7.2d, v4.2d, v5.2d
    str q6, [x8], #16
    str q7, [x9], #16
    shl v4.2d, v3.2d, #3
    shl v5.2d, v2.2d, #2
    add v4.2d, v4.2d, v5.2d
    shl v5.2d, v1.2d, #1
    add v4.2d, v4.2d, v5.2d
    add v4.2d, v4.2d, v0.2d
    str q4, [x5], #16
    subs x2, x2, #2
    b.ne Leval64
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
