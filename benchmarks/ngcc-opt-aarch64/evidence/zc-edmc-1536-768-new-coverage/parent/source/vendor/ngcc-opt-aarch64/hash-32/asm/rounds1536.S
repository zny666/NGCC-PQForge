/* 3x8 caller-saved SIMD state. Rho switches row2 register banks.
 * Theta E=rot20(P xor rot36(P)); two XAR instructions per pair.
 * x0 state, x1 constants, w2 rounds; no calls or stack. */
#ifdef __APPLE__
#define LEAF _pqf_zcedmc1536_rounds
#else
#define LEAF pqf_zcedmc1536_rounds
#endif
.text
.p2align 4
.globl LEAF
LEAF:
    cbz w2, 2f
    movi v31.2d, #0
    ldp q0, q1, [x0, #0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q16, q17, [x0, #128]
    ldp q18, q19, [x0, #160]
1:
    ldr x3, [x1], #8
    fmov d24, x3
    eor v0.16b, v0.16b, v24.16b
    bcax v0.16b, v0.16b, v16.16b, v4.16b
    bcax v4.16b, v4.16b, v0.16b, v16.16b
    bcax v16.16b, v16.16b, v4.16b, v0.16b
    bcax v1.16b, v1.16b, v17.16b, v5.16b
    bcax v5.16b, v5.16b, v1.16b, v17.16b
    bcax v17.16b, v17.16b, v5.16b, v1.16b
    bcax v2.16b, v2.16b, v18.16b, v6.16b
    bcax v6.16b, v6.16b, v2.16b, v18.16b
    bcax v18.16b, v18.16b, v6.16b, v2.16b
    bcax v3.16b, v3.16b, v19.16b, v7.16b
    bcax v7.16b, v7.16b, v3.16b, v19.16b
    bcax v19.16b, v19.16b, v7.16b, v3.16b
    ext v24.16b, v6.16b, v7.16b, #8
    ext v25.16b, v7.16b, v4.16b, #8
    ext v26.16b, v4.16b, v5.16b, #8
    ext v27.16b, v5.16b, v6.16b, #8
    xar v4.2d, v24.2d, v31.2d, #61
    xar v5.2d, v25.2d, v31.2d, #61
    xar v6.2d, v26.2d, v31.2d, #61
    xar v7.2d, v27.2d, v31.2d, #61
    ext v20.16b, v17.16b, v18.16b, #8
    ext v21.16b, v18.16b, v19.16b, #8
    ext v22.16b, v19.16b, v16.16b, #8
    ext v23.16b, v16.16b, v17.16b, #8
    eor3 v24.16b, v0.16b, v4.16b, v20.16b
    eor3 v25.16b, v1.16b, v5.16b, v21.16b
    eor3 v26.16b, v2.16b, v6.16b, v22.16b
    eor3 v27.16b, v3.16b, v7.16b, v23.16b
    ext v28.16b, v27.16b, v24.16b, #8
    xar v29.2d, v28.2d, v31.2d, #28
    xar v30.2d, v28.2d, v29.2d, #44
    eor v0.16b, v0.16b, v30.16b
    eor v4.16b, v4.16b, v30.16b
    eor v20.16b, v20.16b, v30.16b
    ext v28.16b, v24.16b, v25.16b, #8
    xar v29.2d, v28.2d, v31.2d, #28
    xar v30.2d, v28.2d, v29.2d, #44
    eor v1.16b, v1.16b, v30.16b
    eor v5.16b, v5.16b, v30.16b
    eor v21.16b, v21.16b, v30.16b
    ext v28.16b, v25.16b, v26.16b, #8
    xar v29.2d, v28.2d, v31.2d, #28
    xar v30.2d, v28.2d, v29.2d, #44
    eor v2.16b, v2.16b, v30.16b
    eor v6.16b, v6.16b, v30.16b
    eor v22.16b, v22.16b, v30.16b
    ext v28.16b, v26.16b, v27.16b, #8
    xar v29.2d, v28.2d, v31.2d, #28
    xar v30.2d, v28.2d, v29.2d, #44
    eor v3.16b, v3.16b, v30.16b
    eor v7.16b, v7.16b, v30.16b
    eor v23.16b, v23.16b, v30.16b
    ext v24.16b, v6.16b, v7.16b, #8
    ext v25.16b, v7.16b, v4.16b, #8
    ext v26.16b, v4.16b, v5.16b, #8
    ext v27.16b, v5.16b, v6.16b, #8
    xar v4.2d, v24.2d, v31.2d, #61
    xar v5.2d, v25.2d, v31.2d, #61
    xar v6.2d, v26.2d, v31.2d, #61
    xar v7.2d, v27.2d, v31.2d, #61
    ext v16.16b, v21.16b, v22.16b, #8
    ext v17.16b, v22.16b, v23.16b, #8
    ext v18.16b, v23.16b, v20.16b, #8
    ext v19.16b, v20.16b, v21.16b, #8
    subs w2, w2, #1
    b.ne 1b
    stp q0, q1, [x0, #0]
    stp q2, q3, [x0, #32]
    stp q4, q5, [x0, #64]
    stp q6, q7, [x0, #96]
    stp q16, q17, [x0, #128]
    stp q18, q19, [x0, #160]
2:
    ret

#ifdef __APPLE__
#define FIXED _pqf_zcedmc1536_rounds_6
#else
#define FIXED pqf_zcedmc1536_rounds_6
#endif
.p2align 4
.globl FIXED
FIXED:
    sub sp, sp, #96
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldp x3, x4, [x0, #0]
    ldp x5, x6, [x0, #16]
    ldp x7, x8, [x0, #32]
    ldp x9, x10, [x0, #48]
    ldp x11, x12, [x0, #64]
    ldp x13, x14, [x0, #80]
    ldp x15, x16, [x0, #96]
    ldp x17, x19, [x0, #112]
    ldp x20, x21, [x0, #128]
    ldp x22, x23, [x0, #144]
    ldp x24, x25, [x0, #160]
    ldp x26, x27, [x0, #176]
    mov x28, #96
    eor x3, x3, x28
    bic x28, x20, x11
    eor x3, x3, x28
    bic x28, x3, x20
    eor x11, x11, x28
    bic x28, x11, x3
    eor x20, x20, x28
    bic x28, x21, x12
    eor x4, x4, x28
    bic x28, x4, x21
    eor x12, x12, x28
    bic x28, x12, x4
    eor x21, x21, x28
    bic x28, x22, x13
    eor x5, x5, x28
    bic x28, x5, x22
    eor x13, x13, x28
    bic x28, x13, x5
    eor x22, x22, x28
    bic x28, x23, x14
    eor x6, x6, x28
    bic x28, x6, x23
    eor x14, x14, x28
    bic x28, x14, x6
    eor x23, x23, x28
    bic x28, x24, x15
    eor x7, x7, x28
    bic x28, x7, x24
    eor x15, x15, x28
    bic x28, x15, x7
    eor x24, x24, x28
    bic x28, x25, x16
    eor x8, x8, x28
    bic x28, x8, x25
    eor x16, x16, x28
    bic x28, x16, x8
    eor x25, x25, x28
    bic x28, x26, x17
    eor x9, x9, x28
    bic x28, x9, x26
    eor x17, x17, x28
    bic x28, x17, x9
    eor x26, x26, x28
    bic x28, x27, x19
    eor x10, x10, x28
    bic x28, x10, x27
    eor x19, x19, x28
    bic x28, x19, x10
    eor x27, x27, x28
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    eor x28, x10, x15
    eor x28, x28, x22
    eor x29, x3, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x4, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x5, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x6, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x11, x11, x30
    eor x26, x26, x30
    eor x29, x7, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x8, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x9, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x10, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x15, x15, x30
    eor x22, x22, x30
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    mov x28, #44
    eor x3, x3, x28
    bic x28, x26, x13
    eor x3, x3, x28
    bic x28, x3, x26
    eor x13, x13, x28
    bic x28, x13, x3
    eor x26, x26, x28
    bic x28, x27, x14
    eor x4, x4, x28
    bic x28, x4, x27
    eor x14, x14, x28
    bic x28, x14, x4
    eor x27, x27, x28
    bic x28, x20, x15
    eor x5, x5, x28
    bic x28, x5, x20
    eor x15, x15, x28
    bic x28, x15, x5
    eor x20, x20, x28
    bic x28, x21, x16
    eor x6, x6, x28
    bic x28, x6, x21
    eor x16, x16, x28
    bic x28, x16, x6
    eor x21, x21, x28
    bic x28, x22, x17
    eor x7, x7, x28
    bic x28, x7, x22
    eor x17, x17, x28
    bic x28, x17, x7
    eor x22, x22, x28
    bic x28, x23, x19
    eor x8, x8, x28
    bic x28, x8, x23
    eor x19, x19, x28
    bic x28, x19, x8
    eor x23, x23, x28
    bic x28, x24, x11
    eor x9, x9, x28
    bic x28, x9, x24
    eor x11, x11, x28
    bic x28, x11, x9
    eor x24, x24, x28
    bic x28, x25, x12
    eor x10, x10, x28
    bic x28, x10, x25
    eor x12, x12, x28
    bic x28, x12, x10
    eor x25, x25, x28
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    eor x28, x10, x17
    eor x28, x28, x20
    eor x29, x3, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x4, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x5, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x6, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x13, x13, x30
    eor x24, x24, x30
    eor x29, x7, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x8, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x9, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x10, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x17, x17, x30
    eor x20, x20, x30
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    mov x28, #896
    eor x3, x3, x28
    bic x28, x24, x15
    eor x3, x3, x28
    bic x28, x3, x24
    eor x15, x15, x28
    bic x28, x15, x3
    eor x24, x24, x28
    bic x28, x25, x16
    eor x4, x4, x28
    bic x28, x4, x25
    eor x16, x16, x28
    bic x28, x16, x4
    eor x25, x25, x28
    bic x28, x26, x17
    eor x5, x5, x28
    bic x28, x5, x26
    eor x17, x17, x28
    bic x28, x17, x5
    eor x26, x26, x28
    bic x28, x27, x19
    eor x6, x6, x28
    bic x28, x6, x27
    eor x19, x19, x28
    bic x28, x19, x6
    eor x27, x27, x28
    bic x28, x20, x11
    eor x7, x7, x28
    bic x28, x7, x20
    eor x11, x11, x28
    bic x28, x11, x7
    eor x20, x20, x28
    bic x28, x21, x12
    eor x8, x8, x28
    bic x28, x8, x21
    eor x12, x12, x28
    bic x28, x12, x8
    eor x21, x21, x28
    bic x28, x22, x13
    eor x9, x9, x28
    bic x28, x9, x22
    eor x13, x13, x28
    bic x28, x13, x9
    eor x22, x22, x28
    bic x28, x23, x14
    eor x10, x10, x28
    bic x28, x10, x23
    eor x14, x14, x28
    bic x28, x14, x10
    eor x23, x23, x28
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    eor x28, x10, x11
    eor x28, x28, x26
    eor x29, x3, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x4, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x5, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x6, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x15, x15, x30
    eor x22, x22, x30
    eor x29, x7, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x8, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x9, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x10, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x11, x11, x30
    eor x26, x26, x30
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    mov x28, #240
    eor x3, x3, x28
    bic x28, x22, x17
    eor x3, x3, x28
    bic x28, x3, x22
    eor x17, x17, x28
    bic x28, x17, x3
    eor x22, x22, x28
    bic x28, x23, x19
    eor x4, x4, x28
    bic x28, x4, x23
    eor x19, x19, x28
    bic x28, x19, x4
    eor x23, x23, x28
    bic x28, x24, x11
    eor x5, x5, x28
    bic x28, x5, x24
    eor x11, x11, x28
    bic x28, x11, x5
    eor x24, x24, x28
    bic x28, x25, x12
    eor x6, x6, x28
    bic x28, x6, x25
    eor x12, x12, x28
    bic x28, x12, x6
    eor x25, x25, x28
    bic x28, x26, x13
    eor x7, x7, x28
    bic x28, x7, x26
    eor x13, x13, x28
    bic x28, x13, x7
    eor x26, x26, x28
    bic x28, x27, x14
    eor x8, x8, x28
    bic x28, x8, x27
    eor x14, x14, x28
    bic x28, x14, x8
    eor x27, x27, x28
    bic x28, x20, x15
    eor x9, x9, x28
    bic x28, x9, x20
    eor x15, x15, x28
    bic x28, x15, x9
    eor x20, x20, x28
    bic x28, x21, x16
    eor x10, x10, x28
    bic x28, x10, x21
    eor x16, x16, x28
    bic x28, x16, x10
    eor x21, x21, x28
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    eor x28, x10, x13
    eor x28, x28, x24
    eor x29, x3, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x4, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x5, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x6, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x17, x17, x30
    eor x20, x20, x30
    eor x29, x7, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x8, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x9, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x10, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x13, x13, x30
    eor x24, x24, x30
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    mov x28, #416
    eor x3, x3, x28
    bic x28, x20, x11
    eor x3, x3, x28
    bic x28, x3, x20
    eor x11, x11, x28
    bic x28, x11, x3
    eor x20, x20, x28
    bic x28, x21, x12
    eor x4, x4, x28
    bic x28, x4, x21
    eor x12, x12, x28
    bic x28, x12, x4
    eor x21, x21, x28
    bic x28, x22, x13
    eor x5, x5, x28
    bic x28, x5, x22
    eor x13, x13, x28
    bic x28, x13, x5
    eor x22, x22, x28
    bic x28, x23, x14
    eor x6, x6, x28
    bic x28, x6, x23
    eor x14, x14, x28
    bic x28, x14, x6
    eor x23, x23, x28
    bic x28, x24, x15
    eor x7, x7, x28
    bic x28, x7, x24
    eor x15, x15, x28
    bic x28, x15, x7
    eor x24, x24, x28
    bic x28, x25, x16
    eor x8, x8, x28
    bic x28, x8, x25
    eor x16, x16, x28
    bic x28, x16, x8
    eor x25, x25, x28
    bic x28, x26, x17
    eor x9, x9, x28
    bic x28, x9, x26
    eor x17, x17, x28
    bic x28, x17, x9
    eor x26, x26, x28
    bic x28, x27, x19
    eor x10, x10, x28
    bic x28, x10, x27
    eor x19, x19, x28
    bic x28, x19, x10
    eor x27, x27, x28
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    eor x28, x10, x15
    eor x28, x28, x22
    eor x29, x3, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x4, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x5, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x6, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x11, x11, x30
    eor x26, x26, x30
    eor x29, x7, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x8, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x9, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x10, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x15, x15, x30
    eor x22, x22, x30
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    mov x28, #18
    eor x3, x3, x28
    bic x28, x26, x13
    eor x3, x3, x28
    bic x28, x3, x26
    eor x13, x13, x28
    bic x28, x13, x3
    eor x26, x26, x28
    bic x28, x27, x14
    eor x4, x4, x28
    bic x28, x4, x27
    eor x14, x14, x28
    bic x28, x14, x4
    eor x27, x27, x28
    bic x28, x20, x15
    eor x5, x5, x28
    bic x28, x5, x20
    eor x15, x15, x28
    bic x28, x15, x5
    eor x20, x20, x28
    bic x28, x21, x16
    eor x6, x6, x28
    bic x28, x6, x21
    eor x16, x16, x28
    bic x28, x16, x6
    eor x21, x21, x28
    bic x28, x22, x17
    eor x7, x7, x28
    bic x28, x7, x22
    eor x17, x17, x28
    bic x28, x17, x7
    eor x22, x22, x28
    bic x28, x23, x19
    eor x8, x8, x28
    bic x28, x8, x23
    eor x19, x19, x28
    bic x28, x19, x8
    eor x23, x23, x28
    bic x28, x24, x11
    eor x9, x9, x28
    bic x28, x9, x24
    eor x11, x11, x28
    bic x28, x11, x9
    eor x24, x24, x28
    bic x28, x25, x12
    eor x10, x10, x28
    bic x28, x10, x25
    eor x12, x12, x28
    bic x28, x12, x10
    eor x25, x25, x28
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    eor x28, x10, x17
    eor x28, x28, x20
    eor x29, x3, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x4, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x5, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x6, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x13, x13, x30
    eor x24, x24, x30
    eor x29, x7, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x8, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x9, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x10, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x17, x17, x30
    eor x20, x20, x30
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    stp x7, x8, [x0, #32]
    stp x9, x10, [x0, #48]
    stp x15, x16, [x0, #64]
    stp x17, x19, [x0, #80]
    stp x11, x12, [x0, #96]
    stp x13, x14, [x0, #112]
    stp x24, x25, [x0, #128]
    stp x26, x27, [x0, #144]
    stp x20, x21, [x0, #160]
    stp x22, x23, [x0, #176]
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    add sp, sp, #96
    ret
#undef FIXED

#ifdef __APPLE__
#define FIXED _pqf_zcedmc1536_rounds_12
#else
#define FIXED pqf_zcedmc1536_rounds_12
#endif
.p2align 4
.globl FIXED
FIXED:
    sub sp, sp, #96
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldp x3, x4, [x0, #0]
    ldp x5, x6, [x0, #16]
    ldp x7, x8, [x0, #32]
    ldp x9, x10, [x0, #48]
    ldp x11, x12, [x0, #64]
    ldp x13, x14, [x0, #80]
    ldp x15, x16, [x0, #96]
    ldp x17, x19, [x0, #112]
    ldp x20, x21, [x0, #128]
    ldp x22, x23, [x0, #144]
    ldp x24, x25, [x0, #160]
    ldp x26, x27, [x0, #176]
    mov x28, #88
    eor x3, x3, x28
    bic x28, x20, x11
    eor x3, x3, x28
    bic x28, x3, x20
    eor x11, x11, x28
    bic x28, x11, x3
    eor x20, x20, x28
    bic x28, x21, x12
    eor x4, x4, x28
    bic x28, x4, x21
    eor x12, x12, x28
    bic x28, x12, x4
    eor x21, x21, x28
    bic x28, x22, x13
    eor x5, x5, x28
    bic x28, x5, x22
    eor x13, x13, x28
    bic x28, x13, x5
    eor x22, x22, x28
    bic x28, x23, x14
    eor x6, x6, x28
    bic x28, x6, x23
    eor x14, x14, x28
    bic x28, x14, x6
    eor x23, x23, x28
    bic x28, x24, x15
    eor x7, x7, x28
    bic x28, x7, x24
    eor x15, x15, x28
    bic x28, x15, x7
    eor x24, x24, x28
    bic x28, x25, x16
    eor x8, x8, x28
    bic x28, x8, x25
    eor x16, x16, x28
    bic x28, x16, x8
    eor x25, x25, x28
    bic x28, x26, x17
    eor x9, x9, x28
    bic x28, x9, x26
    eor x17, x17, x28
    bic x28, x17, x9
    eor x26, x26, x28
    bic x28, x27, x19
    eor x10, x10, x28
    bic x28, x10, x27
    eor x19, x19, x28
    bic x28, x19, x10
    eor x27, x27, x28
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    eor x28, x10, x15
    eor x28, x28, x22
    eor x29, x3, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x4, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x5, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x6, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x11, x11, x30
    eor x26, x26, x30
    eor x29, x7, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x8, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x9, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x10, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x15, x15, x30
    eor x22, x22, x30
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    mov x28, #56
    eor x3, x3, x28
    bic x28, x26, x13
    eor x3, x3, x28
    bic x28, x3, x26
    eor x13, x13, x28
    bic x28, x13, x3
    eor x26, x26, x28
    bic x28, x27, x14
    eor x4, x4, x28
    bic x28, x4, x27
    eor x14, x14, x28
    bic x28, x14, x4
    eor x27, x27, x28
    bic x28, x20, x15
    eor x5, x5, x28
    bic x28, x5, x20
    eor x15, x15, x28
    bic x28, x15, x5
    eor x20, x20, x28
    bic x28, x21, x16
    eor x6, x6, x28
    bic x28, x6, x21
    eor x16, x16, x28
    bic x28, x16, x6
    eor x21, x21, x28
    bic x28, x22, x17
    eor x7, x7, x28
    bic x28, x7, x22
    eor x17, x17, x28
    bic x28, x17, x7
    eor x22, x22, x28
    bic x28, x23, x19
    eor x8, x8, x28
    bic x28, x8, x23
    eor x19, x19, x28
    bic x28, x19, x8
    eor x23, x23, x28
    bic x28, x24, x11
    eor x9, x9, x28
    bic x28, x9, x24
    eor x11, x11, x28
    bic x28, x11, x9
    eor x24, x24, x28
    bic x28, x25, x12
    eor x10, x10, x28
    bic x28, x10, x25
    eor x12, x12, x28
    bic x28, x12, x10
    eor x25, x25, x28
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    eor x28, x10, x17
    eor x28, x28, x20
    eor x29, x3, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x4, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x5, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x6, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x13, x13, x30
    eor x24, x24, x30
    eor x29, x7, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x8, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x9, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x10, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x17, x17, x30
    eor x20, x20, x30
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    mov x28, #960
    eor x3, x3, x28
    bic x28, x24, x15
    eor x3, x3, x28
    bic x28, x3, x24
    eor x15, x15, x28
    bic x28, x15, x3
    eor x24, x24, x28
    bic x28, x25, x16
    eor x4, x4, x28
    bic x28, x4, x25
    eor x16, x16, x28
    bic x28, x16, x4
    eor x25, x25, x28
    bic x28, x26, x17
    eor x5, x5, x28
    bic x28, x5, x26
    eor x17, x17, x28
    bic x28, x17, x5
    eor x26, x26, x28
    bic x28, x27, x19
    eor x6, x6, x28
    bic x28, x6, x27
    eor x19, x19, x28
    bic x28, x19, x6
    eor x27, x27, x28
    bic x28, x20, x11
    eor x7, x7, x28
    bic x28, x7, x20
    eor x11, x11, x28
    bic x28, x11, x7
    eor x20, x20, x28
    bic x28, x21, x12
    eor x8, x8, x28
    bic x28, x8, x21
    eor x12, x12, x28
    bic x28, x12, x8
    eor x21, x21, x28
    bic x28, x22, x13
    eor x9, x9, x28
    bic x28, x9, x22
    eor x13, x13, x28
    bic x28, x13, x9
    eor x22, x22, x28
    bic x28, x23, x14
    eor x10, x10, x28
    bic x28, x10, x23
    eor x14, x14, x28
    bic x28, x14, x10
    eor x23, x23, x28
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    eor x28, x10, x11
    eor x28, x28, x26
    eor x29, x3, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x4, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x5, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x6, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x15, x15, x30
    eor x22, x22, x30
    eor x29, x7, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x8, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x9, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x10, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x11, x11, x30
    eor x26, x26, x30
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    mov x28, #208
    eor x3, x3, x28
    bic x28, x22, x17
    eor x3, x3, x28
    bic x28, x3, x22
    eor x17, x17, x28
    bic x28, x17, x3
    eor x22, x22, x28
    bic x28, x23, x19
    eor x4, x4, x28
    bic x28, x4, x23
    eor x19, x19, x28
    bic x28, x19, x4
    eor x23, x23, x28
    bic x28, x24, x11
    eor x5, x5, x28
    bic x28, x5, x24
    eor x11, x11, x28
    bic x28, x11, x5
    eor x24, x24, x28
    bic x28, x25, x12
    eor x6, x6, x28
    bic x28, x6, x25
    eor x12, x12, x28
    bic x28, x12, x6
    eor x25, x25, x28
    bic x28, x26, x13
    eor x7, x7, x28
    bic x28, x7, x26
    eor x13, x13, x28
    bic x28, x13, x7
    eor x26, x26, x28
    bic x28, x27, x14
    eor x8, x8, x28
    bic x28, x8, x27
    eor x14, x14, x28
    bic x28, x14, x8
    eor x27, x27, x28
    bic x28, x20, x15
    eor x9, x9, x28
    bic x28, x9, x20
    eor x15, x15, x28
    bic x28, x15, x9
    eor x20, x20, x28
    bic x28, x21, x16
    eor x10, x10, x28
    bic x28, x10, x21
    eor x16, x16, x28
    bic x28, x16, x10
    eor x21, x21, x28
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    eor x28, x10, x13
    eor x28, x28, x24
    eor x29, x3, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x4, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x5, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x6, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x17, x17, x30
    eor x20, x20, x30
    eor x29, x7, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x8, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x9, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x10, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x13, x13, x30
    eor x24, x24, x30
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    mov x28, #288
    eor x3, x3, x28
    bic x28, x20, x11
    eor x3, x3, x28
    bic x28, x3, x20
    eor x11, x11, x28
    bic x28, x11, x3
    eor x20, x20, x28
    bic x28, x21, x12
    eor x4, x4, x28
    bic x28, x4, x21
    eor x12, x12, x28
    bic x28, x12, x4
    eor x21, x21, x28
    bic x28, x22, x13
    eor x5, x5, x28
    bic x28, x5, x22
    eor x13, x13, x28
    bic x28, x13, x5
    eor x22, x22, x28
    bic x28, x23, x14
    eor x6, x6, x28
    bic x28, x6, x23
    eor x14, x14, x28
    bic x28, x14, x6
    eor x23, x23, x28
    bic x28, x24, x15
    eor x7, x7, x28
    bic x28, x7, x24
    eor x15, x15, x28
    bic x28, x15, x7
    eor x24, x24, x28
    bic x28, x25, x16
    eor x8, x8, x28
    bic x28, x8, x25
    eor x16, x16, x28
    bic x28, x16, x8
    eor x25, x25, x28
    bic x28, x26, x17
    eor x9, x9, x28
    bic x28, x9, x26
    eor x17, x17, x28
    bic x28, x17, x9
    eor x26, x26, x28
    bic x28, x27, x19
    eor x10, x10, x28
    bic x28, x10, x27
    eor x19, x19, x28
    bic x28, x19, x10
    eor x27, x27, x28
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    eor x28, x10, x15
    eor x28, x28, x22
    eor x29, x3, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x4, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x5, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x6, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x11, x11, x30
    eor x26, x26, x30
    eor x29, x7, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x8, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x9, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x10, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x15, x15, x30
    eor x22, x22, x30
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    mov x28, #20
    eor x3, x3, x28
    bic x28, x26, x13
    eor x3, x3, x28
    bic x28, x3, x26
    eor x13, x13, x28
    bic x28, x13, x3
    eor x26, x26, x28
    bic x28, x27, x14
    eor x4, x4, x28
    bic x28, x4, x27
    eor x14, x14, x28
    bic x28, x14, x4
    eor x27, x27, x28
    bic x28, x20, x15
    eor x5, x5, x28
    bic x28, x5, x20
    eor x15, x15, x28
    bic x28, x15, x5
    eor x20, x20, x28
    bic x28, x21, x16
    eor x6, x6, x28
    bic x28, x6, x21
    eor x16, x16, x28
    bic x28, x16, x6
    eor x21, x21, x28
    bic x28, x22, x17
    eor x7, x7, x28
    bic x28, x7, x22
    eor x17, x17, x28
    bic x28, x17, x7
    eor x22, x22, x28
    bic x28, x23, x19
    eor x8, x8, x28
    bic x28, x8, x23
    eor x19, x19, x28
    bic x28, x19, x8
    eor x23, x23, x28
    bic x28, x24, x11
    eor x9, x9, x28
    bic x28, x9, x24
    eor x11, x11, x28
    bic x28, x11, x9
    eor x24, x24, x28
    bic x28, x25, x12
    eor x10, x10, x28
    bic x28, x10, x25
    eor x12, x12, x28
    bic x28, x12, x10
    eor x25, x25, x28
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    eor x28, x10, x17
    eor x28, x28, x20
    eor x29, x3, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x4, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x5, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x6, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x13, x13, x30
    eor x24, x24, x30
    eor x29, x7, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x8, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x9, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x10, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x17, x17, x30
    eor x20, x20, x30
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    mov x28, #96
    eor x3, x3, x28
    bic x28, x24, x15
    eor x3, x3, x28
    bic x28, x3, x24
    eor x15, x15, x28
    bic x28, x15, x3
    eor x24, x24, x28
    bic x28, x25, x16
    eor x4, x4, x28
    bic x28, x4, x25
    eor x16, x16, x28
    bic x28, x16, x4
    eor x25, x25, x28
    bic x28, x26, x17
    eor x5, x5, x28
    bic x28, x5, x26
    eor x17, x17, x28
    bic x28, x17, x5
    eor x26, x26, x28
    bic x28, x27, x19
    eor x6, x6, x28
    bic x28, x6, x27
    eor x19, x19, x28
    bic x28, x19, x6
    eor x27, x27, x28
    bic x28, x20, x11
    eor x7, x7, x28
    bic x28, x7, x20
    eor x11, x11, x28
    bic x28, x11, x7
    eor x20, x20, x28
    bic x28, x21, x12
    eor x8, x8, x28
    bic x28, x8, x21
    eor x12, x12, x28
    bic x28, x12, x8
    eor x21, x21, x28
    bic x28, x22, x13
    eor x9, x9, x28
    bic x28, x9, x22
    eor x13, x13, x28
    bic x28, x13, x9
    eor x22, x22, x28
    bic x28, x23, x14
    eor x10, x10, x28
    bic x28, x10, x23
    eor x14, x14, x28
    bic x28, x14, x10
    eor x23, x23, x28
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    eor x28, x10, x11
    eor x28, x28, x26
    eor x29, x3, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x4, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x5, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x6, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x15, x15, x30
    eor x22, x22, x30
    eor x29, x7, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x8, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x9, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x10, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x11, x11, x30
    eor x26, x26, x30
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    mov x28, #44
    eor x3, x3, x28
    bic x28, x22, x17
    eor x3, x3, x28
    bic x28, x3, x22
    eor x17, x17, x28
    bic x28, x17, x3
    eor x22, x22, x28
    bic x28, x23, x19
    eor x4, x4, x28
    bic x28, x4, x23
    eor x19, x19, x28
    bic x28, x19, x4
    eor x23, x23, x28
    bic x28, x24, x11
    eor x5, x5, x28
    bic x28, x5, x24
    eor x11, x11, x28
    bic x28, x11, x5
    eor x24, x24, x28
    bic x28, x25, x12
    eor x6, x6, x28
    bic x28, x6, x25
    eor x12, x12, x28
    bic x28, x12, x6
    eor x25, x25, x28
    bic x28, x26, x13
    eor x7, x7, x28
    bic x28, x7, x26
    eor x13, x13, x28
    bic x28, x13, x7
    eor x26, x26, x28
    bic x28, x27, x14
    eor x8, x8, x28
    bic x28, x8, x27
    eor x14, x14, x28
    bic x28, x14, x8
    eor x27, x27, x28
    bic x28, x20, x15
    eor x9, x9, x28
    bic x28, x9, x20
    eor x15, x15, x28
    bic x28, x15, x9
    eor x20, x20, x28
    bic x28, x21, x16
    eor x10, x10, x28
    bic x28, x10, x21
    eor x16, x16, x28
    bic x28, x16, x10
    eor x21, x21, x28
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    eor x28, x10, x13
    eor x28, x28, x24
    eor x29, x3, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x4, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x5, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x6, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x17, x17, x30
    eor x20, x20, x30
    eor x29, x7, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x8, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x9, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x10, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x13, x13, x30
    eor x24, x24, x30
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    mov x28, #896
    eor x3, x3, x28
    bic x28, x20, x11
    eor x3, x3, x28
    bic x28, x3, x20
    eor x11, x11, x28
    bic x28, x11, x3
    eor x20, x20, x28
    bic x28, x21, x12
    eor x4, x4, x28
    bic x28, x4, x21
    eor x12, x12, x28
    bic x28, x12, x4
    eor x21, x21, x28
    bic x28, x22, x13
    eor x5, x5, x28
    bic x28, x5, x22
    eor x13, x13, x28
    bic x28, x13, x5
    eor x22, x22, x28
    bic x28, x23, x14
    eor x6, x6, x28
    bic x28, x6, x23
    eor x14, x14, x28
    bic x28, x14, x6
    eor x23, x23, x28
    bic x28, x24, x15
    eor x7, x7, x28
    bic x28, x7, x24
    eor x15, x15, x28
    bic x28, x15, x7
    eor x24, x24, x28
    bic x28, x25, x16
    eor x8, x8, x28
    bic x28, x8, x25
    eor x16, x16, x28
    bic x28, x16, x8
    eor x25, x25, x28
    bic x28, x26, x17
    eor x9, x9, x28
    bic x28, x9, x26
    eor x17, x17, x28
    bic x28, x17, x9
    eor x26, x26, x28
    bic x28, x27, x19
    eor x10, x10, x28
    bic x28, x10, x27
    eor x19, x19, x28
    bic x28, x19, x10
    eor x27, x27, x28
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    eor x28, x10, x15
    eor x28, x28, x22
    eor x29, x3, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x4, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x5, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x6, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x11, x11, x30
    eor x26, x26, x30
    eor x29, x7, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x8, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x9, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x10, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x15, x15, x30
    eor x22, x22, x30
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    mov x28, #240
    eor x3, x3, x28
    bic x28, x26, x13
    eor x3, x3, x28
    bic x28, x3, x26
    eor x13, x13, x28
    bic x28, x13, x3
    eor x26, x26, x28
    bic x28, x27, x14
    eor x4, x4, x28
    bic x28, x4, x27
    eor x14, x14, x28
    bic x28, x14, x4
    eor x27, x27, x28
    bic x28, x20, x15
    eor x5, x5, x28
    bic x28, x5, x20
    eor x15, x15, x28
    bic x28, x15, x5
    eor x20, x20, x28
    bic x28, x21, x16
    eor x6, x6, x28
    bic x28, x6, x21
    eor x16, x16, x28
    bic x28, x16, x6
    eor x21, x21, x28
    bic x28, x22, x17
    eor x7, x7, x28
    bic x28, x7, x22
    eor x17, x17, x28
    bic x28, x17, x7
    eor x22, x22, x28
    bic x28, x23, x19
    eor x8, x8, x28
    bic x28, x8, x23
    eor x19, x19, x28
    bic x28, x19, x8
    eor x23, x23, x28
    bic x28, x24, x11
    eor x9, x9, x28
    bic x28, x9, x24
    eor x11, x11, x28
    bic x28, x11, x9
    eor x24, x24, x28
    bic x28, x25, x12
    eor x10, x10, x28
    bic x28, x10, x25
    eor x12, x12, x28
    bic x28, x12, x10
    eor x25, x25, x28
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    eor x28, x10, x17
    eor x28, x28, x20
    eor x29, x3, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x4, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x5, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x6, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x13, x13, x30
    eor x24, x24, x30
    eor x29, x7, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x8, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x9, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x10, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x17, x17, x30
    eor x20, x20, x30
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    mov x28, #416
    eor x3, x3, x28
    bic x28, x24, x15
    eor x3, x3, x28
    bic x28, x3, x24
    eor x15, x15, x28
    bic x28, x15, x3
    eor x24, x24, x28
    bic x28, x25, x16
    eor x4, x4, x28
    bic x28, x4, x25
    eor x16, x16, x28
    bic x28, x16, x4
    eor x25, x25, x28
    bic x28, x26, x17
    eor x5, x5, x28
    bic x28, x5, x26
    eor x17, x17, x28
    bic x28, x17, x5
    eor x26, x26, x28
    bic x28, x27, x19
    eor x6, x6, x28
    bic x28, x6, x27
    eor x19, x19, x28
    bic x28, x19, x6
    eor x27, x27, x28
    bic x28, x20, x11
    eor x7, x7, x28
    bic x28, x7, x20
    eor x11, x11, x28
    bic x28, x11, x7
    eor x20, x20, x28
    bic x28, x21, x12
    eor x8, x8, x28
    bic x28, x8, x21
    eor x12, x12, x28
    bic x28, x12, x8
    eor x21, x21, x28
    bic x28, x22, x13
    eor x9, x9, x28
    bic x28, x9, x22
    eor x13, x13, x28
    bic x28, x13, x9
    eor x22, x22, x28
    bic x28, x23, x14
    eor x10, x10, x28
    bic x28, x10, x23
    eor x14, x14, x28
    bic x28, x14, x10
    eor x23, x23, x28
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    eor x28, x10, x11
    eor x28, x28, x26
    eor x29, x3, x12
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x12, x12, x30
    eor x27, x27, x30
    eor x28, x4, x13
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x13, x13, x30
    eor x20, x20, x30
    eor x29, x5, x14
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x14, x14, x30
    eor x21, x21, x30
    eor x28, x6, x15
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x15, x15, x30
    eor x22, x22, x30
    eor x29, x7, x16
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x16, x16, x30
    eor x23, x23, x30
    eor x28, x8, x17
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x17, x17, x30
    eor x24, x24, x30
    eor x29, x9, x19
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x19, x19, x30
    eor x25, x25, x30
    eor x28, x10, x11
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x11, x11, x30
    eor x26, x26, x30
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    mov x28, #18
    eor x3, x3, x28
    bic x28, x22, x17
    eor x3, x3, x28
    bic x28, x3, x22
    eor x17, x17, x28
    bic x28, x17, x3
    eor x22, x22, x28
    bic x28, x23, x19
    eor x4, x4, x28
    bic x28, x4, x23
    eor x19, x19, x28
    bic x28, x19, x4
    eor x23, x23, x28
    bic x28, x24, x11
    eor x5, x5, x28
    bic x28, x5, x24
    eor x11, x11, x28
    bic x28, x11, x5
    eor x24, x24, x28
    bic x28, x25, x12
    eor x6, x6, x28
    bic x28, x6, x25
    eor x12, x12, x28
    bic x28, x12, x6
    eor x25, x25, x28
    bic x28, x26, x13
    eor x7, x7, x28
    bic x28, x7, x26
    eor x13, x13, x28
    bic x28, x13, x7
    eor x26, x26, x28
    bic x28, x27, x14
    eor x8, x8, x28
    bic x28, x8, x27
    eor x14, x14, x28
    bic x28, x14, x8
    eor x27, x27, x28
    bic x28, x20, x15
    eor x9, x9, x28
    bic x28, x9, x20
    eor x15, x15, x28
    bic x28, x15, x9
    eor x20, x20, x28
    bic x28, x21, x16
    eor x10, x10, x28
    bic x28, x10, x21
    eor x16, x16, x28
    bic x28, x16, x10
    eor x21, x21, x28
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    eor x28, x10, x13
    eor x28, x28, x24
    eor x29, x3, x14
    eor x29, x29, x25
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x3, x3, x30
    eor x14, x14, x30
    eor x25, x25, x30
    eor x28, x4, x15
    eor x28, x28, x26
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x4, x4, x30
    eor x15, x15, x30
    eor x26, x26, x30
    eor x29, x5, x16
    eor x29, x29, x27
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x5, x5, x30
    eor x16, x16, x30
    eor x27, x27, x30
    eor x28, x6, x17
    eor x28, x28, x20
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x6, x6, x30
    eor x17, x17, x30
    eor x20, x20, x30
    eor x29, x7, x19
    eor x29, x29, x21
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x7, x7, x30
    eor x19, x19, x30
    eor x21, x21, x30
    eor x28, x8, x11
    eor x28, x28, x22
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x8, x8, x30
    eor x11, x11, x30
    eor x22, x22, x30
    eor x29, x9, x12
    eor x29, x29, x23
    ror x30, x28, #44
    eor x30, x30, x28, ror #8
    eor x9, x9, x30
    eor x12, x12, x30
    eor x23, x23, x30
    eor x28, x10, x13
    eor x28, x28, x24
    ror x30, x29, #44
    eor x30, x30, x29, ror #8
    eor x10, x10, x30
    eor x13, x13, x30
    eor x24, x24, x30
    ror x14, x14, #61
    ror x15, x15, #61
    ror x16, x16, #61
    ror x17, x17, #61
    ror x19, x19, #61
    ror x11, x11, #61
    ror x12, x12, #61
    ror x13, x13, #61
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    stp x7, x8, [x0, #32]
    stp x9, x10, [x0, #48]
    stp x11, x12, [x0, #64]
    stp x13, x14, [x0, #80]
    stp x15, x16, [x0, #96]
    stp x17, x19, [x0, #112]
    stp x20, x21, [x0, #128]
    stp x22, x23, [x0, #144]
    stp x24, x25, [x0, #160]
    stp x26, x27, [x0, #176]
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    add sp, sp, #96
    ret
#undef FIXED
