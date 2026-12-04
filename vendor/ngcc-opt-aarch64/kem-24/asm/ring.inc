/* Sixteen schedule vectors in a register ring. Expand W[j+4] just before
 * consuming it, keeping all independent streams in their original lanes.
 * AAPCS64 requires preserving the low 64 bits of v8-v15. */
.p2align 4
.globl SYM(pqf_sm3_compress4)
SYM(pqf_sm3_compress4):
    trace_call SYM(pqf_sm3_vector_calls)
#ifdef __APPLE__
    adrp x2, Lpqf_sm3_tj@PAGE
    add x2, x2, Lpqf_sm3_tj@PAGEOFF
#else
    adrp x2, Lpqf_sm3_tj
    add x2, x2, :lo12:Lpqf_sm3_tj
#endif
    sub sp, sp, #64
    stp d8, d9, [sp]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp q8, q9, [x1]
    ldp q10, q11, [x1, #32]
    ldp q12, q13, [x1, #64]
    ldp q14, q15, [x1, #96]
    ldp q24, q25, [x1, #128]
    ldp q26, q27, [x1, #160]
    ldp q28, q29, [x1, #192]
    ldp q30, q31, [x1, #224]
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    .macro ring_round a,b,c,d,e,f,g,h,w,w4,x9,x3,x13,x6
    .if rj >= 12
        rol v16, \x3, 15, v18
        eor3 v16.16b, v16.16b, \w4\().16b, \x9\().16b
        rol v17, v16, 15, v18
        rol v19, v16, 23, v18
        eor3 v16.16b, v16.16b, v17.16b, v19.16b
        rol v17, \x13, 7, v18
        eor3 \w4\().16b, v16.16b, v17.16b, \x6\().16b
    .endif
    ld1r {v16.4s}, [x2], #4
    add v16.4s, v16.4s, \e\().4s    /* T + E before rol12(A) */
    rol v17, \a, 12, v18
    add v16.4s, v16.4s, v17.4s
    rol v19, v16, 7, v18
    eor v17.16b, v17.16b, v19.16b
    .if rj < 16
        eor3 v20.16b, \a\().16b, \b\().16b, \c\().16b
        eor3 v21.16b, \e\().16b, \f\().16b, \g\().16b
    .else
        eor v20.16b, \a\().16b, \c\().16b
        bsl v20.16b, \b\().16b, \c\().16b
        mov v21.16b, \e\().16b
        bsl v21.16b, \f\().16b, \g\().16b
    .endif
    eor v23.16b, \w\().16b, \w4\().16b
    add v20.4s, v20.4s, \d\().4s
    add v20.4s, v20.4s, v23.4s      /* D + W' before SS2 */
    add \d\().4s, v20.4s, v17.4s    /* only one add after SS2 */
    add v21.4s, v21.4s, \h\().4s
    add v21.4s, v21.4s, \w\().4s    /* H + W before SS1 */
    add v21.4s, v21.4s, v19.4s      /* only one add after SS1 */
    rol v16, \b, 9, v18
    mov \b\().16b, v16.16b
    rol v16, \f, 19, v18
    mov \f\().16b, v16.16b
    rol v16, v21, 9, v18
    rol v17, v21, 17, v18
    eor3 \h\().16b, v21.16b, v16.16b, v17.16b
    .set rj, rj+1
    .endm
    .set rj, 0
    .rept 4
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v8,v12,v27,v9,v15,v30
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v9,v13,v28,v10,v24,v31
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v10,v14,v29,v11,v25,v8
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v11,v15,v30,v12,v26,v9
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v12,v24,v31,v13,v27,v10
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v13,v25,v8,v14,v28,v11
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v14,v26,v9,v15,v29,v12
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v15,v27,v10,v24,v30,v13
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v24,v28,v11,v25,v31,v14
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v25,v29,v12,v26,v8,v15
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v26,v30,v13,v27,v9,v24
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v27,v31,v14,v28,v10,v25
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v28,v8,v15,v29,v11,v26
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v29,v9,v24,v30,v12,v27
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v30,v10,v25,v31,v13,v28
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v31,v11,v26,v8,v14,v29
    .endr
    ldp q16, q17, [x0]
    eor v0.16b, v0.16b, v16.16b
    eor v1.16b, v1.16b, v17.16b
    stp q0, q1, [x0]
    ldp q16, q17, [x0, #32]
    eor v2.16b, v2.16b, v16.16b
    eor v3.16b, v3.16b, v17.16b
    stp q2, q3, [x0, #32]
    ldp q16, q17, [x0, #64]
    eor v4.16b, v4.16b, v16.16b
    eor v5.16b, v5.16b, v17.16b
    stp q4, q5, [x0, #64]
    ldp q16, q17, [x0, #96]
    eor v6.16b, v6.16b, v16.16b
    eor v7.16b, v7.16b, v17.16b
    stp q6, q7, [x0, #96]
    ldp d8, d9, [sp]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret
/* Tj = T_j rotated left by (j mod 32), one word per round. */
.p2align 4
Lpqf_sm3_tj:
    .long 0x79cc4519, 0xf3988a32, 0xe7311465, 0xce6228cb
    .long 0x9cc45197, 0x3988a32f, 0x7311465e, 0xe6228cbc
    .long 0xcc451979, 0x988a32f3, 0x311465e7, 0x6228cbce
    .long 0xc451979c, 0x88a32f39, 0x11465e73, 0x228cbce6
    .long 0x9d8a7a87, 0x3b14f50f, 0x7629ea1e, 0xec53d43c
    .long 0xd8a7a879, 0xb14f50f3, 0x629ea1e7, 0xc53d43ce
    .long 0x8a7a879d, 0x14f50f3b, 0x29ea1e76, 0x53d43cec
    .long 0xa7a879d8, 0x4f50f3b1, 0x9ea1e762, 0x3d43cec5
    .long 0x7a879d8a, 0xf50f3b14, 0xea1e7629, 0xd43cec53
    .long 0xa879d8a7, 0x50f3b14f, 0xa1e7629e, 0x43cec53d
    .long 0x879d8a7a, 0x0f3b14f5, 0x1e7629ea, 0x3cec53d4
    .long 0x79d8a7a8, 0xf3b14f50, 0xe7629ea1, 0xcec53d43
    .long 0x9d8a7a87, 0x3b14f50f, 0x7629ea1e, 0xec53d43c
    .long 0xd8a7a879, 0xb14f50f3, 0x629ea1e7, 0xc53d43ce
    .long 0x8a7a879d, 0x14f50f3b, 0x29ea1e76, 0x53d43cec
    .long 0xa7a879d8, 0x4f50f3b1, 0x9ea1e762, 0x3d43cec5
