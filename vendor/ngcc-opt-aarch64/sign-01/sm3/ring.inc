/* Sixteen schedule vectors in a register ring. Expand W[j+4] just before
 * consuming it, keeping all independent streams in their original lanes.
 * AAPCS64 requires preserving the low 64 bits of v8-v15. */
.p2align 4
.globl SYM(pqf_aigis_sm3_compress4)
SYM(pqf_aigis_sm3_compress4):
    trace_call SYM(pqf_aigis_sm3_vector_calls)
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
    .if rj < 16
        .set rt, 0x79cc4519
    .else
        .set rt, 0x7a879d8a
    .endif
    .set rtj, ((rt << (rj%32)) | (rt >> ((32-(rj%32))%32))) & 0xffffffff
    movz w4, #(rtj & 65535)
    movk w4, #((rtj >> 16) & 65535), lsl #16
    dup v16.4s, w4
    rol v17, \a, 12, v18
    add v16.4s, v16.4s, v17.4s
    add v16.4s, v16.4s, \e\().4s
    rol v19, v16, 7, v18
    eor v17.16b, v17.16b, v19.16b
    .if rj < 16
        eor3 v20.16b, \a\().16b, \b\().16b, \c\().16b
        eor3 v21.16b, \e\().16b, \f\().16b, \g\().16b
    .else
        eor v20.16b, \b\().16b, \c\().16b
        and v20.16b, v20.16b, \a\().16b
        and v22.16b, \b\().16b, \c\().16b
        eor v20.16b, v20.16b, v22.16b
        eor v21.16b, \f\().16b, \g\().16b
        and v21.16b, v21.16b, \e\().16b
        eor v21.16b, v21.16b, \g\().16b
    .endif
    eor v23.16b, \w\().16b, \w4\().16b
    add v20.4s, v20.4s, \d\().4s
    add v20.4s, v20.4s, v17.4s
    add \d\().4s, v20.4s, v23.4s
    add v21.4s, v21.4s, \h\().4s
    add v21.4s, v21.4s, v19.4s
    add v21.4s, v21.4s, \w\().4s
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
