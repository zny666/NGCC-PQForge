#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
.arch armv8.4-a+sha3
#endif
.text
.macro SROT dst,src,n
    shl v\dst\().4s, v\src\().4s, #\n
    sri v\dst\().4s, v\src\().4s, #(32-\n)
.endm
.macro EXPAND a,b,c,d,e
    SROT 8,\c,15
    eor3 v9.16b, v\a\().16b, v\b\().16b, v8.16b
    SROT 10,9,15
    SROT 11,9,23
    SROT 12,\d,7
    eor3 v9.16b, v9.16b, v10.16b, v11.16b
    eor3 v\a\().16b, v9.16b, v12.16b, v\e\().16b
.endm
.macro SROUND a,b,c,d,e,f,g,h,late,wi,wp
    ld1r {v8.4s}, [x2], #4
    SROT 9,\a,12
    add v10.4s, v9.4s, v\e\().4s
    add v10.4s, v10.4s, v8.4s
    SROT 14,10,7
    mov v10.16b, v14.16b
    eor v11.16b, v10.16b, v9.16b
    eor v8.16b, v\wi\().16b, v\wp\().16b
.if \late
    eor v12.16b, v\a\().16b, v\b\().16b
    and v13.16b, v\a\().16b, v\b\().16b
    and v12.16b, v12.16b, v\c\().16b
    orr v12.16b, v12.16b, v13.16b
    eor v13.16b, v\f\().16b, v\g\().16b
    and v13.16b, v13.16b, v\e\().16b
    eor v13.16b, v13.16b, v\g\().16b
.else
    eor3 v12.16b, v\a\().16b, v\b\().16b, v\c\().16b
    eor3 v13.16b, v\e\().16b, v\f\().16b, v\g\().16b
.endif
    add v12.4s, v12.4s, v\d\().4s
    add v12.4s, v12.4s, v11.4s
    add v\d\().4s, v12.4s, v8.4s
    add v13.4s, v13.4s, v\h\().4s
    add v13.4s, v13.4s, v10.4s
    add v13.4s, v13.4s, v\wi\().4s
    SROT 14,13,9
    SROT 15,13,17
    eor3 v\h\().16b, v13.16b, v14.16b, v15.16b
    SROT 14,\b,9
    mov v\b\().16b, v14.16b
    SROT 15,\f,19
    mov v\f\().16b, v15.16b
.endm
.p2align 4
.globl SYM(pqf_scloud_sm3_compress4)
/* x0: native word-major state[8][4]; x1: BE-decoded words[16][4].
 * Four independent blocks. AdvSIMD + SHA3 Boolean instructions, no SM3. */
SYM(pqf_scloud_sm3_compress4):
    sub sp, sp, #64
    stp d8, d9, [sp]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q16, q17, [x1]
    ldp q18, q19, [x1, #32]
    ldp q20, q21, [x1, #64]
    ldp q22, q23, [x1, #96]
    ldp q24, q25, [x1, #128]
    ldp q26, q27, [x1, #160]
    ldp q28, q29, [x1, #192]
    ldp q30, q31, [x1, #224]
#if defined(__APPLE__)
    adrp x2, Ltj@PAGE
    add x2, x2, Ltj@PAGEOFF
#else
    adrp x2, Ltj
    add x2, x2, :lo12:Ltj
#endif
    SROUND 0,1,2,3,4,5,6,7,0,16,20
    SROUND 3,0,1,2,7,4,5,6,0,17,21
    SROUND 2,3,0,1,6,7,4,5,0,18,22
    SROUND 1,2,3,0,5,6,7,4,0,19,23
    SROUND 0,1,2,3,4,5,6,7,0,20,24
    SROUND 3,0,1,2,7,4,5,6,0,21,25
    SROUND 2,3,0,1,6,7,4,5,0,22,26
    SROUND 1,2,3,0,5,6,7,4,0,23,27
    SROUND 0,1,2,3,4,5,6,7,0,24,28
    SROUND 3,0,1,2,7,4,5,6,0,25,29
    SROUND 2,3,0,1,6,7,4,5,0,26,30
    SROUND 1,2,3,0,5,6,7,4,0,27,31
    EXPAND 16,23,29,19,26
    SROUND 0,1,2,3,4,5,6,7,0,28,16
    EXPAND 17,24,30,20,27
    SROUND 3,0,1,2,7,4,5,6,0,29,17
    EXPAND 18,25,31,21,28
    SROUND 2,3,0,1,6,7,4,5,0,30,18
    EXPAND 19,26,16,22,29
    SROUND 1,2,3,0,5,6,7,4,0,31,19
    /* A 16-word resident ring; expand W[j+4] just before its first use. */
    .rept 3
    EXPAND 20,27,17,23,30
    SROUND 0,1,2,3,4,5,6,7,1,16,20
    EXPAND 21,28,18,24,31
    SROUND 3,0,1,2,7,4,5,6,1,17,21
    EXPAND 22,29,19,25,16
    SROUND 2,3,0,1,6,7,4,5,1,18,22
    EXPAND 23,30,20,26,17
    SROUND 1,2,3,0,5,6,7,4,1,19,23
    EXPAND 24,31,21,27,18
    SROUND 0,1,2,3,4,5,6,7,1,20,24
    EXPAND 25,16,22,28,19
    SROUND 3,0,1,2,7,4,5,6,1,21,25
    EXPAND 26,17,23,29,20
    SROUND 2,3,0,1,6,7,4,5,1,22,26
    EXPAND 27,18,24,30,21
    SROUND 1,2,3,0,5,6,7,4,1,23,27
    EXPAND 28,19,25,31,22
    SROUND 0,1,2,3,4,5,6,7,1,24,28
    EXPAND 29,20,26,16,23
    SROUND 3,0,1,2,7,4,5,6,1,25,29
    EXPAND 30,21,27,17,24
    SROUND 2,3,0,1,6,7,4,5,1,26,30
    EXPAND 31,22,28,18,25
    SROUND 1,2,3,0,5,6,7,4,1,27,31
    EXPAND 16,23,29,19,26
    SROUND 0,1,2,3,4,5,6,7,1,28,16
    EXPAND 17,24,30,20,27
    SROUND 3,0,1,2,7,4,5,6,1,29,17
    EXPAND 18,25,31,21,28
    SROUND 2,3,0,1,6,7,4,5,1,30,18
    EXPAND 19,26,16,22,29
    SROUND 1,2,3,0,5,6,7,4,1,31,19
    .endr
    ldp q16, q17, [x0]
    ldp q18, q19, [x0, #32]
    ldp q20, q21, [x0, #64]
    ldp q22, q23, [x0, #96]
    eor v0.16b, v0.16b, v16.16b
    eor v1.16b, v1.16b, v17.16b
    eor v2.16b, v2.16b, v18.16b
    eor v3.16b, v3.16b, v19.16b
    eor v4.16b, v4.16b, v20.16b
    eor v5.16b, v5.16b, v21.16b
    eor v6.16b, v6.16b, v22.16b
    eor v7.16b, v7.16b, v23.16b
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    stp q4, q5, [x0, #64]
    stp q6, q7, [x0, #96]
    ldp d8, d9, [sp]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret
.p2align 4
Ltj:
    .word 0x79cc4519,0xf3988a32,0xe7311465,0xce6228cb
    .word 0x9cc45197,0x3988a32f,0x7311465e,0xe6228cbc
    .word 0xcc451979,0x988a32f3,0x311465e7,0x6228cbce
    .word 0xc451979c,0x88a32f39,0x11465e73,0x228cbce6
    .word 0x9d8a7a87,0x3b14f50f,0x7629ea1e,0xec53d43c
    .word 0xd8a7a879,0xb14f50f3,0x629ea1e7,0xc53d43ce
    .word 0x8a7a879d,0x14f50f3b,0x29ea1e76,0x53d43cec
    .word 0xa7a879d8,0x4f50f3b1,0x9ea1e762,0x3d43cec5
    .word 0x7a879d8a,0xf50f3b14,0xea1e7629,0xd43cec53
    .word 0xa879d8a7,0x50f3b14f,0xa1e7629e,0x43cec53d
    .word 0x879d8a7a,0x0f3b14f5,0x1e7629ea,0x3cec53d4
    .word 0x79d8a7a8,0xf3b14f50,0xe7629ea1,0xcec53d43
    .word 0x9d8a7a87,0x3b14f50f,0x7629ea1e,0xec53d43c
    .word 0xd8a7a879,0xb14f50f3,0x629ea1e7,0xc53d43ce
    .word 0x8a7a879d,0x14f50f3b,0x29ea1e76,0x53d43cec
    .word 0xa7a879d8,0x4f50f3b1,0x9ea1e762,0x3d43cec5
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
