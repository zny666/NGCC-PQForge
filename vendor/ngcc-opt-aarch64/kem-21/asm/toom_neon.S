/* All arithmetic is modulo 2^16. No ordinary SVE or streaming mode. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
.p2align 4
.globl SYM(pqf_viper_eval)
/* x0: seven contiguous 64-halfword evaluations; x1: 256 halfwords.
 * Order: infinity, 2, 1, -1, scaled 1/2, scaled -1/2, 0.
 */
SYM(pqf_viper_eval):
    mov x2, #0
1:
    add x3, x1, x2
    ldr q0, [x3]
    ldr q1, [x3, #128]
    ldr q2, [x3, #256]
    ldr q3, [x3, #384]
    add x4, x0, x2
    str q3, [x4]
    str q0, [x4, #768]
    add v4.8h, v0.8h, v2.8h
    add v5.8h, v1.8h, v3.8h
    add v6.8h, v4.8h, v5.8h
    sub v7.8h, v4.8h, v5.8h
    str q6, [x4, #256]
    str q7, [x4, #384]
    shl v4.8h, v0.8h, #2
    add v4.8h, v4.8h, v2.8h
    shl v4.8h, v4.8h, #1
    shl v5.8h, v1.8h, #2
    add v5.8h, v5.8h, v3.8h
    add v6.8h, v4.8h, v5.8h
    sub v7.8h, v4.8h, v5.8h
    str q6, [x4, #512]
    str q7, [x4, #640]
    shl v4.8h, v3.8h, #3
    shl v5.8h, v2.8h, #2
    add v4.8h, v4.8h, v5.8h
    shl v5.8h, v1.8h, #1
    add v4.8h, v4.8h, v5.8h
    add v4.8h, v4.8h, v0.8h
    str q4, [x4, #128]
    add x2, x2, #16
    cmp x2, #128
    b.ne 1b
    ret

.p2align 4
.globl SYM(pqf_viper_conv64)
/* x0: 128 halfwords (out[127] is zero), x1/x2: 64 halfwords each.
 *
 * Schoolbook convolution modulo 2^16, 8 halfword lanes per vector.  Two
 * input coefficients are consumed per iteration so the accumulator ring is
 * rotated by two lanes (half the EXT instructions of the one-coefficient
 * variant).  A ninth accumulator captures the single lost boundary product
 * a[2t+1]*b[63]; its b vector is [b63,0,...] so only lane 0 is touched.
 *
 * Frame invariant before step t: lane l of accumulator v holds coefficient
 * 8*v + 2*t + l; the extra accumulator holds coefficient 64 + 2*t in lane 0.
 */
SYM(pqf_viper_conv64):
    stp d8, d9, [sp, #-32]!
    stp d10, d11, [sp, #16]
    ld1 {v16.8h-v19.8h}, [x2], #64
    ld1 {v20.8h-v23.8h}, [x2]
    movi v10.16b, #0
    /* bshift[v] lane l = b[8v+l-1] (ext #14: X lanes 7 then Y lanes 0..6). */
    ext v24.16b, v10.16b, v16.16b, #14
    ext v25.16b, v16.16b, v17.16b, #14
    ext v26.16b, v17.16b, v18.16b, #14
    ext v27.16b, v18.16b, v19.16b, #14
    ext v28.16b, v19.16b, v20.16b, #14
    ext v29.16b, v20.16b, v21.16b, #14
    ext v30.16b, v21.16b, v22.16b, #14
    ext v31.16b, v22.16b, v23.16b, #14
    /* boundary b vector: lane 0 = b[63]. */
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
.globl SYM(pqf_viper_reduce_acc)
/* x0: 256-halfword accumulator; x1: 512-halfword product. */
SYM(pqf_viper_reduce_acc):
    add x2, x1, #512
    mov x3, #32
4:
    ldr q0, [x0]
    ldr q1, [x1], #16
    ldr q2, [x2], #16
    sub v1.8h, v1.8h, v2.8h
    add v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    subs x3, x3, #1
    b.ne 4b
    ret

.p2align 4
.globl SYM(pqf_viper_mask)
/* x0: accumulator; w1: q-1. */
SYM(pqf_viper_mask):
    dup v1.8h, w1
    mov x2, #32
5:
    ldr q0, [x0]
    and v0.16b, v0.16b, v1.16b
    str q0, [x0], #16
    subs x2, x2, #1
    b.ne 5b
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
