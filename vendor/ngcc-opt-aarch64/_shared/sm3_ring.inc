/* Four-lane register-ring schedule: 16 message registers, eight state
 * registers, eight temporaries. Saves only the ABI-preserved low 64 bits. */
.altmacro
.macro rrol dst, src, n
    shl v\dst\().4s, v\src\().4s, #\n
    usra v\dst\().4s, v\src\().4s, #(32-\n)
.endm
.macro expand dst, a, b, c, d, e
    rrol 8, \c, 15
    eor v8.16b, v8.16b, v\a\().16b
    eor v8.16b, v8.16b, v\b\().16b
    rrol 9, 8, 15
    rrol 10, 8, 23
    eor v9.16b, v9.16b, v8.16b
    eor v9.16b, v9.16b, v10.16b
    rrol 10, \d, 7
    eor v9.16b, v9.16b, v10.16b
    eor v\dst\().16b, v9.16b, v\e\().16b
.endm
.macro rr a, b, c, d, e, f, g, h, w, wp, round
    .if \round < 16
        .set t, 0x79cc4519
    .else
        .set t, 0x7a879d8a
    .endif
    .set tj, ((t << (\round%32)) | (t >> ((32-(\round%32))%32))) & 0xffffffff
    movz w2, #(tj & 65535)
    movk w2, #((tj >> 16) & 65535), lsl #16
    dup v15.4s, w2
    rrol 8, \a, 12
    add v9.4s, v8.4s, v\e\().4s
    add v9.4s, v9.4s, v15.4s
    rrol 10, 9, 7
    eor v11.16b, v10.16b, v8.16b
    .if \round < 16
        eor v12.16b, v\a\().16b, v\b\().16b
        eor v12.16b, v12.16b, v\c\().16b
        eor v13.16b, v\e\().16b, v\f\().16b
        eor v13.16b, v13.16b, v\g\().16b
    .else
        eor v12.16b, v\b\().16b, v\c\().16b
        and v12.16b, v12.16b, v\a\().16b
        and v14.16b, v\b\().16b, v\c\().16b
        eor v12.16b, v12.16b, v14.16b
        eor v13.16b, v\f\().16b, v\g\().16b
        and v13.16b, v13.16b, v\e\().16b
        eor v13.16b, v13.16b, v\g\().16b
    .endif
    eor v14.16b, v\w\().16b, v\wp\().16b
    add v12.4s, v12.4s, v\d\().4s
    add v12.4s, v12.4s, v11.4s
    add v\d\().4s, v12.4s, v14.4s
    add v13.4s, v13.4s, v\h\().4s
    add v13.4s, v13.4s, v10.4s
    add v13.4s, v13.4s, v\w\().4s
    rrol 14, \b, 9
    mov v\b\().16b, v14.16b
    rrol 15, \f, 19
    mov v\f\().16b, v15.16b
    rrol 14, 13, 9
    rrol 15, 13, 17
    eor v\h\().16b, v13.16b, v14.16b
    eor v\h\().16b, v\h\().16b, v15.16b
.endm
.macro next a,b,c,d,e,f,g,h,round
    .if \round >= 12
        expand %(16+((\round+4)%16)), %(16+((\round-12)%16)), %(16+((\round-5)%16)), %(16+((\round+1)%16)), %(16+((\round-9)%16)), %(16+((\round-2)%16))
    .endif
    rr \a,\b,\c,\d,\e,\f,\g,\h,%(16+(\round%16)),%(16+((\round+4)%16)),\round
.endm
.p2align 4
.globl SYM(pqf_sm3_compress4)
SYM(pqf_sm3_compress4):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp q16, q17, [x1]
    ldp q18, q19, [x1, #32]
    ldp q20, q21, [x1, #64]
    ldp q22, q23, [x1, #96]
    ldp q24, q25, [x1, #128]
    ldp q26, q27, [x1, #160]
    ldp q28, q29, [x1, #192]
    ldp q30, q31, [x1, #224]
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    .set j,0
    .rept 16
        next 0,1,2,3,4,5,6,7,%j
        .set j,j+1
        next 3,0,1,2,7,4,5,6,%j
        .set j,j+1
        next 2,3,0,1,6,7,4,5,%j
        .set j,j+1
        next 1,2,3,0,5,6,7,4,%j
        .set j,j+1
    .endr
    ldp q8, q9, [x0]
    eor v0.16b, v0.16b, v8.16b
    eor v1.16b, v1.16b, v9.16b
    stp q0, q1, [x0]
    ldp q8, q9, [x0, #32]
    eor v2.16b, v2.16b, v8.16b
    eor v3.16b, v3.16b, v9.16b
    stp q2, q3, [x0, #32]
    ldp q8, q9, [x0, #64]
    eor v4.16b, v4.16b, v8.16b
    eor v5.16b, v5.16b, v9.16b
    stp q4, q5, [x0, #64]
    ldp q8, q9, [x0, #96]
    eor v6.16b, v6.16b, v8.16b
    eor v7.16b, v7.16b, v9.16b
    stp q6, q7, [x0, #96]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.noaltmacro
