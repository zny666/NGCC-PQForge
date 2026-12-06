/* Fixed-layout AdvSIMD core. MDS rotations are compile-time register routing. */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text

/* Rotate four complete 128-bit words, not four pairs of independent lanes. */
.macro mozi_rotate4 p0, p1, p2, p3, amount
    .if (\amount % 8) == 0
        ext \p0\().16b, \p0\().16b, \p0\().16b, #(\amount / 8)
        ext \p1\().16b, \p1\().16b, \p1\().16b, #(\amount / 8)
        ext \p2\().16b, \p2\().16b, \p2\().16b, #(\amount / 8)
        ext \p3\().16b, \p3\().16b, \p3\().16b, #(\amount / 8)
    .else
        ext v24.16b, \p0\().16b, \p0\().16b, #8
        ext v25.16b, \p1\().16b, \p1\().16b, #8
        ext v26.16b, \p2\().16b, \p2\().16b, #8
        ext v27.16b, \p3\().16b, \p3\().16b, #8
        .if \amount < 64
            ushr \p0\().2d, \p0\().2d, #\amount
            ushr \p1\().2d, \p1\().2d, #\amount
            ushr \p2\().2d, \p2\().2d, #\amount
            ushr \p3\().2d, \p3\().2d, #\amount
            sli \p0\().2d, v24.2d, #(64 - \amount)
            sli \p1\().2d, v25.2d, #(64 - \amount)
            sli \p2\().2d, v26.2d, #(64 - \amount)
            sli \p3\().2d, v27.2d, #(64 - \amount)
        .else
            shl \p0\().2d, \p0\().2d, #(128 - \amount)
            shl \p1\().2d, \p1\().2d, #(128 - \amount)
            shl \p2\().2d, \p2\().2d, #(128 - \amount)
            shl \p3\().2d, \p3\().2d, #(128 - \amount)
            sri \p0\().2d, v24.2d, #(\amount - 64)
            sri \p1\().2d, v25.2d, #(\amount - 64)
            sri \p2\().2d, v26.2d, #(\amount - 64)
            sri \p3\().2d, v27.2d, #(\amount - 64)
        .endif
    .endif
.endm

/* Inputs name logical A/B/C/D planes; outputs route A/C by two, B/D by one. */
.macro mozi_round a0, a1, a2, a3, b0, b1, b2, b3, c0, c1, c2, c3, d0, d1, d2, d3, rb, rc, rd
    ldr x3, [x5, x2, lsl #3]
    fmov d31, x3

    /* Four independent S-box chains; retain old plane 3 until both consumers. */
    and v16.16b, \a3\().16b, \a2\().16b
    and v17.16b, \b3\().16b, \b2\().16b
    and v18.16b, \c3\().16b, \c2\().16b
    and v19.16b, \d3\().16b, \d2\().16b
    orr v20.16b, \a2\().16b, \a1\().16b
    orr v21.16b, \b2\().16b, \b1\().16b
    orr v22.16b, \c2\().16b, \c1\().16b
    orr v23.16b, \d2\().16b, \d1\().16b
    eor v16.16b, v16.16b, \a1\().16b
    eor v17.16b, v17.16b, \b1\().16b
    eor v18.16b, v18.16b, \c1\().16b
    eor v19.16b, v19.16b, \d1\().16b
    eor v20.16b, v20.16b, \a0\().16b
    eor v21.16b, v21.16b, \b0\().16b
    eor v22.16b, v22.16b, \c0\().16b
    eor v23.16b, v23.16b, \d0\().16b
    and \a0\().16b, v16.16b, \a0\().16b
    and \b0\().16b, v17.16b, \b0\().16b
    and \c0\().16b, v18.16b, \c0\().16b
    and \d0\().16b, v19.16b, \d0\().16b
    eor \a0\().16b, \a0\().16b, \a3\().16b
    eor \b0\().16b, \b0\().16b, \b3\().16b
    eor \c0\().16b, \c0\().16b, \c3\().16b
    eor \d0\().16b, \d0\().16b, \d3\().16b
    and \a1\().16b, v20.16b, \a3\().16b
    and \b1\().16b, v21.16b, \b3\().16b
    and \c1\().16b, v22.16b, \c3\().16b
    and \d1\().16b, v23.16b, \d3\().16b
    eor \a2\().16b, \a1\().16b, \a2\().16b
    eor \b2\().16b, \b1\().16b, \b2\().16b
    eor \c2\().16b, \c1\().16b, \c2\().16b
    eor \d2\().16b, \d1\().16b, \d2\().16b
    mov \a1\().16b, v20.16b
    mov \b1\().16b, v21.16b
    mov \c1\().16b, v22.16b
    mov \d1\().16b, v23.16b
    mov \a3\().16b, v16.16b
    mov \b3\().16b, v17.16b
    mov \c3\().16b, v18.16b
    mov \d3\().16b, v19.16b

    eor \c0\().16b, \c0\().16b, \d0\().16b
    eor \c1\().16b, \c1\().16b, \d1\().16b
    eor \c2\().16b, \c2\().16b, \d2\().16b
    eor \c3\().16b, \c3\().16b, \d3\().16b
    eor \a0\().16b, \a0\().16b, \b0\().16b
    eor \a1\().16b, \a1\().16b, \b1\().16b
    eor \a2\().16b, \a2\().16b, \b2\().16b
    eor \a3\().16b, \a3\().16b, \b3\().16b
    /* MUL(B/D): logical planes now (3,0,1,2), with plane 0 ^= plane 3. */
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MOZI_FORCE_NEON)
    eor3 \b0\().16b, \b0\().16b, \b3\().16b, \c1\().16b
#else
    eor \b0\().16b, \b0\().16b, \b3\().16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MOZI_FORCE_NEON)
    eor3 \d0\().16b, \d0\().16b, \d3\().16b, \a1\().16b
#else
    eor \d0\().16b, \d0\().16b, \d3\().16b
#endif
    eor \b3\().16b, \b3\().16b, \c0\().16b
#if !defined(__ARM_FEATURE_SHA3) || defined(PQF_MOZI_FORCE_NEON)
    eor \b0\().16b, \b0\().16b, \c1\().16b
#endif
    eor \b1\().16b, \b1\().16b, \c2\().16b
    eor \b2\().16b, \b2\().16b, \c3\().16b
    eor \d3\().16b, \d3\().16b, \a0\().16b
#if !defined(__ARM_FEATURE_SHA3) || defined(PQF_MOZI_FORCE_NEON)
    eor \d0\().16b, \d0\().16b, \a1\().16b
#endif
    eor \d1\().16b, \d1\().16b, \a2\().16b
    eor \d2\().16b, \d2\().16b, \a3\().16b
    /* MUL(MUL(A/C)): (2,3,0,1), using two XORs and no register copies. */
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MOZI_FORCE_NEON)
    eor3 \a0\().16b, \a0\().16b, \a3\().16b, \b1\().16b
#else
    eor \a0\().16b, \a0\().16b, \a3\().16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MOZI_FORCE_NEON)
    eor3 \c0\().16b, \c0\().16b, \c3\().16b, \d1\().16b
#else
    eor \c0\().16b, \c0\().16b, \c3\().16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MOZI_FORCE_NEON)
    eor3 \a3\().16b, \a3\().16b, \a2\().16b, \b0\().16b
#else
    eor \a3\().16b, \a3\().16b, \a2\().16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MOZI_FORCE_NEON)
    eor3 \c3\().16b, \c3\().16b, \c2\().16b, \d0\().16b
#else
    eor \c3\().16b, \c3\().16b, \c2\().16b
#endif
    eor \c2\().16b, \c2\().16b, \d3\().16b
#if !defined(__ARM_FEATURE_SHA3) || defined(PQF_MOZI_FORCE_NEON)
    eor \c3\().16b, \c3\().16b, \d0\().16b
#endif
#if !defined(__ARM_FEATURE_SHA3) || defined(PQF_MOZI_FORCE_NEON)
    eor \c0\().16b, \c0\().16b, \d1\().16b
#endif
    eor \c1\().16b, \c1\().16b, \d2\().16b
    eor \a2\().16b, \a2\().16b, \b3\().16b
#if !defined(__ARM_FEATURE_SHA3) || defined(PQF_MOZI_FORCE_NEON)
    eor \a3\().16b, \a3\().16b, \b0\().16b
#endif
#if !defined(__ARM_FEATURE_SHA3) || defined(PQF_MOZI_FORCE_NEON)
    eor \a0\().16b, \a0\().16b, \b1\().16b
#endif
    eor \a1\().16b, \a1\().16b, \b2\().16b
    eor \b3\().16b, \b3\().16b, \c2\().16b
    eor \b0\().16b, \b0\().16b, \c3\().16b
    eor \b1\().16b, \b1\().16b, \c0\().16b
    eor \b2\().16b, \b2\().16b, \c1\().16b
    eor \d3\().16b, \d3\().16b, \a2\().16b
    eor \d0\().16b, \d0\().16b, \a3\().16b
    eor \d1\().16b, \d1\().16b, \a0\().16b
    eor \d2\().16b, \d2\().16b, \a1\().16b

    mozi_rotate4 \b3, \b0, \b1, \b2, \rb
    mozi_rotate4 \c2, \c3, \c0, \c1, \rc
    mozi_rotate4 \d3, \d0, \d1, \d2, \rd
    eor \d2\().16b, \d2\().16b, v31.16b
    add w2, w2, #1
    cmp w2, w1
.endm

.macro mozi_store a0, a1, a2, a3, b0, b1, b2, b3, c0, c1, c2, c3, d0, d1, d2, d3
    str \a0, [x0, #0]
    str \b0, [x0, #16]
    str \c0, [x0, #32]
    str \d0, [x0, #48]
    str \a1, [x0, #64]
    str \b1, [x0, #80]
    str \c1, [x0, #96]
    str \d1, [x0, #112]
    str \a2, [x0, #128]
    str \b2, [x0, #144]
    str \c2, [x0, #160]
    str \d2, [x0, #176]
    str \a3, [x0, #192]
    str \b3, [x0, #208]
    str \c3, [x0, #224]
    str \d3, [x0, #240]
.endm

.p2align 4
.globl FN(pqf_mozi)
FN(pqf_mozi):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q8, [x0, #128]
    ldr q9, [x0, #144]
    ldr q10, [x0, #160]
    ldr q11, [x0, #176]
    ldr q12, [x0, #192]
    ldr q13, [x0, #208]
    ldr q14, [x0, #224]
    ldr q15, [x0, #240]
    mov x5, x2
    cbz w1, .Lmozi_done0
    mov w2, #0
.Lmozi_cycle:
    mozi_round v0, v4, v8, v12, v1, v5, v9, v13, v2, v6, v10, v14, v3, v7, v11, v15, 14, 20, 22
    b.ge .Lmozi_done1
    mozi_round v8, v12, v0, v4, v13, v1, v5, v9, v10, v14, v2, v6, v15, v3, v7, v11, 13, 68, 91
    b.ge .Lmozi_done2
    mozi_round v0, v4, v8, v12, v9, v13, v1, v5, v2, v6, v10, v14, v11, v15, v3, v7, 27, 42, 106
    b.ge .Lmozi_done3
    mozi_round v8, v12, v0, v4, v5, v9, v13, v1, v10, v14, v2, v6, v7, v11, v15, v3, 32, 48, 80
    b.ge .Lmozi_done0
    b .Lmozi_cycle
.Lmozi_done1:
    mozi_store q8, q12, q0, q4, q13, q1, q5, q9, q10, q14, q2, q6, q15, q3, q7, q11
    b .Lmozi_restore
.Lmozi_done2:
    mozi_store q0, q4, q8, q12, q9, q13, q1, q5, q2, q6, q10, q14, q11, q15, q3, q7
    b .Lmozi_restore
.Lmozi_done3:
    mozi_store q8, q12, q0, q4, q5, q9, q13, q1, q10, q14, q2, q6, q7, q11, q15, q3
    b .Lmozi_restore
.Lmozi_done0:
    mozi_store q0, q4, q8, q12, q1, q5, q9, q13, q2, q6, q10, q14, q3, q7, q11, q15
.Lmozi_restore:
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
