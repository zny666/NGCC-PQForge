/* Exact 16-bit-lane Toom-Cook interpolation fused with the negacyclic
 * reduction.  Instead of materialising the 512-halfword product and then
 * folding c[i] - c[i+256], each iteration evaluates the interpolation at
 * index j and j+64 and accumulates the four reduced output blocks directly.
 *
 * Reference reduction mapping (C[i] += r... at i + 64k):
 *   res[j]     = r6[j] - r2[j] - r3[j+64]
 *   res[j+64]  = r6[j+64] + r5[j] - r2[j+64] - r1[j]
 *   res[j+128] = r5[j+64] + r4[j] - r1[j+64] - r0[j]
 *   res[j+192] = r4[j+64] + r3[j] - r0[j+64]
 * for j = 0..63.
 *
 * All plain additions, subtractions, shifts and multiplications by 45 wrap
 * modulo 2^16 exactly like the reference's uint16_t assignments.  Only the
 * three inverse products need 32-bit lanes:
 *   r4 = (uint16_t)(((r4 - (r2 << 3)) * (uint32_t)inv3) >> 3)
 *   r1 = (uint16_t)(((r1 + (r3 << 4)) * (uint32_t)inv9) >> 1)
 *   r5 = (uint16_t)(((30 * r1 - r5) * (uint32_t)inv15) >> 2)
 * The promoted signed (r3 - r2) >> 1 is reproduced with a logical halfword
 * shift plus the unsigned borrow in bit 15.
 */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
/* v0-v6: r0-r6 at index j; v8-v14: r0-r6 at index j+64.
 * v7/v15: temporaries; v16-v19: word temps; v20: accumulator temp;
 * v21-v27: constants.  d8-d15 are callee-saved on Darwin. */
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
    /* r4 = ((r4 - (r2 << 3)) * inv3) >> 3, 32-bit product */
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
    /* r1 = ((r1 + (r3 << 4)) * inv9) >> 1, 32-bit sum */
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
    /* r5 = ((30 * r1 - r5) * inv15) >> 2, 32-bit product */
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
.globl SYM(pqf_viper_interpolate_acc)
/* x0: 256-halfword accumulator; x1: seven 128-halfword convolutions. */
SYM(pqf_viper_interpolate_acc):
    stp d8, d9, [sp, #-32]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #-32]!
    stp d14, d15, [sp, #16]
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
    mov x2, #0
    mov x3, #8
1:
    add x4, x0, x2
    add x5, x1, x2
    ldr q0, [x5]
    ldr q1, [x5, #256]
    ldr q2, [x5, #512]
    ldr q3, [x5, #768]
    ldr q4, [x5, #1024]
    ldr q5, [x5, #1280]
    ldr q6, [x5, #1536]
    ldr q8, [x5, #128]
    ldr q9, [x5, #384]
    ldr q10, [x5, #640]
    ldr q11, [x5, #896]
    ldr q12, [x5, #1152]
    ldr q13, [x5, #1408]
    ldr q14, [x5, #1664]
    interp v0, v1, v2, v3, v4, v5, v6, v7
    interp v8, v9, v10, v11, v12, v13, v14, v15
    /* res[j] += l6 - l2 - h3 */
    sub v7.8h, v6.8h, v2.8h
    sub v7.8h, v7.8h, v11.8h
    ldr q20, [x4]
    add v20.8h, v20.8h, v7.8h
    str q20, [x4]
    /* res[j+64] += h6 + l5 - h2 - l1 */
    add v7.8h, v14.8h, v5.8h
    sub v7.8h, v7.8h, v10.8h
    sub v7.8h, v7.8h, v1.8h
    ldr q20, [x4, #128]
    add v20.8h, v20.8h, v7.8h
    str q20, [x4, #128]
    /* res[j+128] += h5 + l4 - h1 - l0 */
    add v7.8h, v13.8h, v4.8h
    sub v7.8h, v7.8h, v9.8h
    sub v7.8h, v7.8h, v0.8h
    ldr q20, [x4, #256]
    add v20.8h, v20.8h, v7.8h
    str q20, [x4, #256]
    /* res[j+192] += h4 + l3 - h0 */
    add v7.8h, v12.8h, v3.8h
    sub v7.8h, v7.8h, v8.8h
    ldr q20, [x4, #384]
    add v20.8h, v20.8h, v7.8h
    str q20, [x4, #384]
    add x2, x2, #16
    subs x3, x3, #1
    b.ne 1b
    ldp d14, d15, [sp, #16]
    ldp d12, d13, [sp], #32
    ldp d10, d11, [sp, #16]
    ldp d8, d9, [sp], #32
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
