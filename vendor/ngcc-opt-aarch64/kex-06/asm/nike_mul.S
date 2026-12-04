/* NEON Toom-Cook-4 kernels for MAMBA-NIKE (q = 2^13).
 *
 * All plain additions, subtractions, shifts and multiplications wrap
 * modulo 2^16 exactly like the reference's uint16_t assignments.  The
 * interpolation inverses (1/3, 1/9, 1/15) are applied through their odd
 * modular inverses, which recovers the exact integer quotient modulo
 * 2^16 because the reference numerators are exact multiples.
 *
 * pqf_nike_eval7:       seven point evaluations of n = 4k coefficients
 * pqf_nike_conv64:      64 x 64 -> 128 halfwords, modulo 2^16
 * pqf_nike_conv32:      32 x 32 ->  64 halfwords, modulo 2^16
 * pqf_nike_interp7:     interpolation of seven products of k coeffs
 *                       into a linear product of 2n-1 coefficients
 */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text

/* v0-v6: r0-r6 at index j; v8-v14: r0-r6 at index j+k.
 * v7/v15: temporaries; v16-v19: word temps; v20: accumulator temp;
 * v21-v27: constants.  d8-d15 are callee-saved on Darwin.
 * Same algebra as the verified MAMBA-Viper overlay.
 */
.macro interp r0, r1, r2, r3, r4, r5, r6, tmp
    add \r1\().8h, \r1\().8h, \r4\().8h
    sub \r5\().8h, \r5\().8h, \r4\().8h
    sub \tmp\().8h, \r3\().8h, \r2\().8h
    ushr \tmp\().8h, \tmp\().8h, #1
    cmhi v16.8h, \r2\().8h, \r3\().8h
    and v16.16b, v16.16b, v22.16b
    eor \r3\().16b, \tmp\().16b, v16.16b
    sub \r4\().8h, \r4\().8h, \r0\().8h
    shl \tmp\().8h, \r6\().8h, #6
    sub \r4\().8h, \r4\().8h, \tmp\().8h
    shl \r4\().8h, \r4\().8h, #1
    add \r4\().8h, \r4\().8h, \r5\().8h
    add \r2\().8h, \r2\().8h, \r3\().8h
    shl \tmp\().8h, \r2\().8h, #6
    sub \r1\().8h, \r1\().8h, \tmp\().8h
    sub \r1\().8h, \r1\().8h, \r2\().8h
    sub \r2\().8h, \r2\().8h, \r6\().8h
    sub \r2\().8h, \r2\().8h, \r0\().8h
    mul \tmp\().8h, \r2\().8h, v21.8h
    add \r1\().8h, \r1\().8h, \tmp\().8h
    ushll v16.4s, \r4\().4h, #0
    ushll2 v17.4s, \r4\().8h, #0
    ushll v18.4s, \r2\().4h, #3
    ushll2 v19.4s, \r2\().8h, #3
    sub v16.4s, v16.4s, v18.4s
    sub v17.4s, v17.4s, v19.4s
    mul v16.4s, v16.4s, v23.4s
    mul v17.4s, v17.4s, v23.4s
    ushr v16.4s, v16.4s, #3
    ushr v17.4s, v17.4s, #3
    xtn \r4\().4h, v16.4s
    xtn2 \r4\().8h, v17.4s
    add \r5\().8h, \r5\().8h, \r1\().8h
    ushll v16.4s, \r1\().4h, #0
    ushll2 v17.4s, \r1\().8h, #0
    ushll v18.4s, \r3\().4h, #4
    ushll2 v19.4s, \r3\().8h, #4
    add v16.4s, v16.4s, v18.4s
    add v17.4s, v17.4s, v19.4s
    mul v16.4s, v16.4s, v24.4s
    mul v17.4s, v17.4s, v24.4s
    ushr v16.4s, v16.4s, #1
    ushr v17.4s, v17.4s, #1
    xtn \r1\().4h, v16.4s
    xtn2 \r1\().8h, v17.4s
    add \r3\().8h, \r3\().8h, \r1\().8h
    neg \r3\().8h, \r3\().8h
    umull v16.4s, \r1\().4h, v27.4h
    umull2 v17.4s, \r1\().8h, v27.8h
    mul v16.4s, v16.4s, v25.4s
    mul v17.4s, v17.4s, v25.4s
    umull v18.4s, \r5\().4h, v26.4h
    umull2 v19.4s, \r5\().8h, v26.8h
    sub v16.4s, v16.4s, v18.4s
    sub v17.4s, v17.4s, v19.4s
    ushr v16.4s, v16.4s, #2
    ushr v17.4s, v17.4s, #2
    xtn \r5\().4h, v16.4s
    xtn2 \r5\().8h, v17.4s
    sub \r2\().8h, \r2\().8h, \r4\().8h
    sub \r1\().8h, \r1\().8h, \r5\().8h
.endm

.p2align 4
.globl SYM(pqf_nike_eval7)
/* x0: seven contiguous k-halfword evaluations; x1: 4k halfwords; w2: k.
 * Order: infinity, 2, 1, -1, scaled 1/2, scaled -1/2, 0.
 */
SYM(pqf_nike_eval7):
    lsl x2, x2, #1              /* k bytes */
    add x3, x1, x2              /* a1 */
    add x4, x3, x2              /* a2 */
    add x5, x4, x2              /* a3 */
    mov x15, x3                 /* end of first quarter */
    add x9, x0, x2              /* dst1 */
    add x10, x9, x2
    add x11, x10, x2
    add x12, x11, x2
    add x13, x12, x2
    add x14, x13, x2
1:
    ldr q0, [x1], #16
    ldr q1, [x3], #16
    ldr q2, [x4], #16
    ldr q3, [x5], #16
    str q3, [x0], #16           /* infinity */
    shl v4.8h, v3.8h, #3
    shl v5.8h, v2.8h, #2
    add v4.8h, v4.8h, v5.8h
    shl v5.8h, v1.8h, #1
    add v4.8h, v4.8h, v5.8h
    add v4.8h, v4.8h, v0.8h
    str q4, [x9], #16           /* 2 */
    add v4.8h, v0.8h, v2.8h
    add v5.8h, v1.8h, v3.8h
    add v6.8h, v4.8h, v5.8h
    sub v7.8h, v4.8h, v5.8h
    str q6, [x10], #16          /* 1 */
    str q7, [x11], #16          /* -1 */
    shl v4.8h, v0.8h, #3
    shl v5.8h, v1.8h, #2
    add v4.8h, v4.8h, v5.8h
    shl v5.8h, v2.8h, #1
    add v4.8h, v4.8h, v5.8h
    add v4.8h, v4.8h, v3.8h
    str q4, [x12], #16          /* 1/2 */
    shl v6.8h, v0.8h, #3
    shl v7.8h, v1.8h, #2
    sub v6.8h, v6.8h, v7.8h
    shl v7.8h, v2.8h, #1
    add v6.8h, v6.8h, v7.8h
    sub v6.8h, v6.8h, v3.8h
    str q6, [x13], #16          /* -1/2 */
    str q0, [x14], #16          /* 0 */
    cmp x1, x15
    b.ne 1b
    ret

.p2align 4
.globl SYM(pqf_nike_conv64)
/* x0: 128 halfwords (out[127] is zero), x1/x2: 64 halfwords each.
 * Schoolbook convolution modulo 2^16, 8 halfword lanes per vector.
 */
SYM(pqf_nike_conv64):
    stp d8, d9, [sp, #-32]!
    stp d10, d11, [sp, #16]
    ld1 {v16.8h-v19.8h}, [x2], #64
    ld1 {v20.8h-v23.8h}, [x2]
    movi v10.16b, #0
    ext v24.16b, v10.16b, v16.16b, #14
    ext v25.16b, v16.16b, v17.16b, #14
    ext v26.16b, v17.16b, v18.16b, #14
    ext v27.16b, v18.16b, v19.16b, #14
    ext v28.16b, v19.16b, v20.16b, #14
    ext v29.16b, v20.16b, v21.16b, #14
    ext v30.16b, v21.16b, v22.16b, #14
    ext v31.16b, v22.16b, v23.16b, #14
    ext v11.16b, v23.16b, v10.16b, #14
    movi v0.16b, #0
    movi v1.16b, #0
    movi v2.16b, #0
    movi v3.16b, #0
    movi v4.16b, #0
    movi v5.16b, #0
    movi v6.16b, #0
    movi v7.16b, #0
    movi v8.16b, #0
    mov x3, x0
    mov x4, #32
2:
    ld1r {v9.8h}, [x1], #2
    mla v0.8h, v16.8h, v9.8h
    mla v1.8h, v17.8h, v9.8h
    mla v2.8h, v18.8h, v9.8h
    mla v3.8h, v19.8h, v9.8h
    mla v4.8h, v20.8h, v9.8h
    mla v5.8h, v21.8h, v9.8h
    mla v6.8h, v22.8h, v9.8h
    mla v7.8h, v23.8h, v9.8h
    ld1r {v9.8h}, [x1], #2
    mla v0.8h, v24.8h, v9.8h
    mla v1.8h, v25.8h, v9.8h
    mla v2.8h, v26.8h, v9.8h
    mla v3.8h, v27.8h, v9.8h
    mla v4.8h, v28.8h, v9.8h
    mla v5.8h, v29.8h, v9.8h
    mla v6.8h, v30.8h, v9.8h
    mla v7.8h, v31.8h, v9.8h
    mla v8.8h, v11.8h, v9.8h
    st1 {v0.s}[0], [x3], #4
    ext v0.16b, v0.16b, v1.16b, #4
    ext v1.16b, v1.16b, v2.16b, #4
    ext v2.16b, v2.16b, v3.16b, #4
    ext v3.16b, v3.16b, v4.16b, #4
    ext v4.16b, v4.16b, v5.16b, #4
    ext v5.16b, v5.16b, v6.16b, #4
    ext v6.16b, v6.16b, v7.16b, #4
    ext v7.16b, v7.16b, v8.16b, #4
    ext v8.16b, v8.16b, v10.16b, #4
    subs x4, x4, #1
    b.ne 2b
    st1 {v0.8h-v3.8h}, [x3]
    add x4, x3, #64
    st1 {v4.8h-v7.8h}, [x4]
    ldp d10, d11, [sp, #16]
    ldp d8, d9, [sp], #32
    ret

.p2align 4
.globl SYM(pqf_nike_conv64_acc)
/* x0: 128-halfword accumulator (pre-zeroed), x1/x2: 64 halfwords each.
 * Same schoolbook ring as pqf_nike_conv64, but adds the block result into
 * the accumulator so block products can be overlapped in place.
 */
SYM(pqf_nike_conv64_acc):
    stp d8, d9, [sp, #-32]!
    stp d10, d11, [sp, #16]
    ld1 {v16.8h-v19.8h}, [x2], #64
    ld1 {v20.8h-v23.8h}, [x2]
    movi v10.16b, #0
    ext v24.16b, v10.16b, v16.16b, #14
    ext v25.16b, v16.16b, v17.16b, #14
    ext v26.16b, v17.16b, v18.16b, #14
    ext v27.16b, v18.16b, v19.16b, #14
    ext v28.16b, v19.16b, v20.16b, #14
    ext v29.16b, v20.16b, v21.16b, #14
    ext v30.16b, v21.16b, v22.16b, #14
    ext v31.16b, v22.16b, v23.16b, #14
    ext v11.16b, v23.16b, v10.16b, #14
    movi v0.16b, #0
    movi v1.16b, #0
    movi v2.16b, #0
    movi v3.16b, #0
    movi v4.16b, #0
    movi v5.16b, #0
    movi v6.16b, #0
    movi v7.16b, #0
    movi v8.16b, #0
    mov x3, x0
    mov x4, #32
2:
    ld1r {v9.8h}, [x1], #2
    mla v0.8h, v16.8h, v9.8h
    mla v1.8h, v17.8h, v9.8h
    mla v2.8h, v18.8h, v9.8h
    mla v3.8h, v19.8h, v9.8h
    mla v4.8h, v20.8h, v9.8h
    mla v5.8h, v21.8h, v9.8h
    mla v6.8h, v22.8h, v9.8h
    mla v7.8h, v23.8h, v9.8h
    ld1r {v9.8h}, [x1], #2
    mla v0.8h, v24.8h, v9.8h
    mla v1.8h, v25.8h, v9.8h
    mla v2.8h, v26.8h, v9.8h
    mla v3.8h, v27.8h, v9.8h
    mla v4.8h, v28.8h, v9.8h
    mla v5.8h, v29.8h, v9.8h
    mla v6.8h, v30.8h, v9.8h
    mla v7.8h, v31.8h, v9.8h
    mla v8.8h, v11.8h, v9.8h
    ldr s12, [x3]
    add v0.8h, v0.8h, v12.8h
    str s0, [x3], #4
    ext v0.16b, v0.16b, v1.16b, #4
    ext v1.16b, v1.16b, v2.16b, #4
    ext v2.16b, v2.16b, v3.16b, #4
    ext v3.16b, v3.16b, v4.16b, #4
    ext v4.16b, v4.16b, v5.16b, #4
    ext v5.16b, v5.16b, v6.16b, #4
    ext v6.16b, v6.16b, v7.16b, #4
    ext v7.16b, v7.16b, v8.16b, #4
    ext v8.16b, v8.16b, v10.16b, #4
    subs x4, x4, #1
    b.ne 2b
    ld1 {v12.8h, v13.8h}, [x3]
    add v0.8h, v0.8h, v12.8h
    add v1.8h, v1.8h, v13.8h
    st1 {v0.8h, v1.8h}, [x3]
    add x5, x3, #32
    ld1 {v12.8h, v13.8h}, [x5]
    add v2.8h, v2.8h, v12.8h
    add v3.8h, v3.8h, v13.8h
    st1 {v2.8h, v3.8h}, [x5]
    add x4, x3, #64
    ld1 {v12.8h, v13.8h}, [x4]
    add v4.8h, v4.8h, v12.8h
    add v5.8h, v5.8h, v13.8h
    st1 {v4.8h, v5.8h}, [x4]
    add x5, x4, #32
    ld1 {v12.8h, v13.8h}, [x5]
    add v6.8h, v6.8h, v12.8h
    add v7.8h, v7.8h, v13.8h
    st1 {v6.8h, v7.8h}, [x5]
    ldp d10, d11, [sp, #16]
    ldp d8, d9, [sp], #32
    ret

.p2align 4
.globl SYM(pqf_nike_conv32)
/* x0: 64 halfwords (out[63] is zero), x1/x2: 32 halfwords each. */
SYM(pqf_nike_conv32):
    stp d8, d9, [sp, #-32]!
    stp d10, d11, [sp, #16]
    ld1 {v16.8h-v19.8h}, [x2]
    movi v10.16b, #0
    ext v24.16b, v10.16b, v16.16b, #14
    ext v25.16b, v16.16b, v17.16b, #14
    ext v26.16b, v17.16b, v18.16b, #14
    ext v27.16b, v18.16b, v19.16b, #14
    ext v11.16b, v19.16b, v10.16b, #14
    movi v0.16b, #0
    movi v1.16b, #0
    movi v2.16b, #0
    movi v3.16b, #0
    movi v4.16b, #0
    mov x3, x0
    mov x4, #16
3:
    ld1r {v9.8h}, [x1], #2
    mla v0.8h, v16.8h, v9.8h
    mla v1.8h, v17.8h, v9.8h
    mla v2.8h, v18.8h, v9.8h
    mla v3.8h, v19.8h, v9.8h
    ld1r {v9.8h}, [x1], #2
    mla v0.8h, v24.8h, v9.8h
    mla v1.8h, v25.8h, v9.8h
    mla v2.8h, v26.8h, v9.8h
    mla v3.8h, v27.8h, v9.8h
    mla v4.8h, v11.8h, v9.8h
    st1 {v0.s}[0], [x3], #4
    ext v0.16b, v0.16b, v1.16b, #4
    ext v1.16b, v1.16b, v2.16b, #4
    ext v2.16b, v2.16b, v3.16b, #4
    ext v3.16b, v3.16b, v4.16b, #4
    ext v4.16b, v4.16b, v10.16b, #4
    subs x4, x4, #1
    b.ne 3b
    st1 {v0.8h-v3.8h}, [x3]
    ldp d10, d11, [sp, #16]
    ldp d8, d9, [sp], #32
    ret

.p2align 4
.globl SYM(pqf_nike_interp7)
/* x0: 2n-halfword linear product (pre-zeroed); x1: seven products of
 * 2k halfwords each (index 2k-1 zero); w2: k.  n = 4k.
 *
 * For j = 0..k-1 the eight result blocks are
 *   out[j+qk] += C_q[j] + C_{q-1}[j+k],  q = 0..7,
 * with C_0..C_6 the Toom interpolation values at index j (l) and j+k (h).
 * After the interp macro, r6..r0 = C0..C6.
 */
SYM(pqf_nike_interp7):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    lsl x3, x2, #1              /* k bytes */
    add x2, x3, x3              /* 2k bytes */
    add x4, x1, x2              /* p1 */
    add x5, x4, x2              /* p2 */
    add x6, x5, x2              /* p3 */
    add x7, x6, x2              /* p4 */
    add x8, x7, x2              /* p5 */
    add x9, x8, x2              /* p6 */
    mov x10, x0                 /* out0 */
    add x11, x10, x3
    add x12, x11, x3
    add x13, x12, x3
    add x14, x13, x3
    add x15, x14, x3
    add x16, x15, x3
    add x17, x16, x3
    lsr x0, x3, #4              /* k/8 iterations */
    mov w2, #45
    dup v21.8h, w2
    movi v22.8h, #0x80, lsl #8
    mov w2, #43691
    dup v23.4s, w2
    mov w2, #36409
    dup v24.4s, w2
    mov w2, #61167
    dup v25.4s, w2
    dup v26.8h, w2
    mov w2, #30
    dup v27.8h, w2
1:
    ldr q0, [x1]
    ldr q8, [x1, x3]
    add x1, x1, #16
    ldr q1, [x4]
    ldr q9, [x4, x3]
    add x4, x4, #16
    ldr q2, [x5]
    ldr q10, [x5, x3]
    add x5, x5, #16
    ldr q3, [x6]
    ldr q11, [x6, x3]
    add x6, x6, #16
    ldr q4, [x7]
    ldr q12, [x7, x3]
    add x7, x7, #16
    ldr q5, [x8]
    ldr q13, [x8, x3]
    add x8, x8, #16
    ldr q6, [x9]
    ldr q14, [x9, x3]
    add x9, x9, #16
    interp v0, v1, v2, v3, v4, v5, v6, v7
    interp v8, v9, v10, v11, v12, v13, v14, v15
    ldr q20, [x10]
    add v20.8h, v20.8h, v6.8h
    str q20, [x10], #16
    add v7.8h, v14.8h, v5.8h
    ldr q20, [x11]
    add v20.8h, v20.8h, v7.8h
    str q20, [x11], #16
    add v7.8h, v13.8h, v4.8h
    ldr q20, [x12]
    add v20.8h, v20.8h, v7.8h
    str q20, [x12], #16
    add v7.8h, v12.8h, v3.8h
    ldr q20, [x13]
    add v20.8h, v20.8h, v7.8h
    str q20, [x13], #16
    add v7.8h, v11.8h, v2.8h
    ldr q20, [x14]
    add v20.8h, v20.8h, v7.8h
    str q20, [x14], #16
    add v7.8h, v10.8h, v1.8h
    ldr q20, [x15]
    add v20.8h, v20.8h, v7.8h
    str q20, [x15], #16
    add v7.8h, v9.8h, v0.8h
    ldr q20, [x16]
    add v20.8h, v20.8h, v7.8h
    str q20, [x16], #16
    ldr q20, [x17]
    add v20.8h, v20.8h, v8.8h
    str q20, [x17], #16
    subs x0, x0, #1
    b.ne 1b
    ldp d14, d15, [sp, #48]
    ldp d12, d13, [sp, #32]
    ldp d10, d11, [sp, #16]
    ldp d8, d9, [sp], #64
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
