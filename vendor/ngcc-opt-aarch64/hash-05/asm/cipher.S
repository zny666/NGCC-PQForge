#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.macro nibperm dst,src,hi,lo
    ushr v4.16b, v\src\().16b, #4
    and v5.16b, v\src\().16b, v24.16b
    zip1 v6.16b, v4.16b, v5.16b
    zip2 v7.16b, v4.16b, v5.16b
    tbl v4.16b, {v6.16b,v7.16b}, v\hi\().16b
    tbl v5.16b, {v6.16b,v7.16b}, v\lo\().16b
    shl v4.16b, v4.16b, #4
    orr v\dst\().16b, v4.16b, v5.16b
.endm
.macro sbox r
    ushr v2.16b, v\r\().16b, #4
    and v3.16b, v\r\().16b, v24.16b
    tbl v2.16b, {v16.16b}, v2.16b
    tbl v3.16b, {v16.16b}, v3.16b
    shl v2.16b, v2.16b, #4
    orr v\r\().16b, v2.16b, v3.16b
.endm
.globl SYM(pqf_uhash_nibbleperm)
SYM(pqf_uhash_nibbleperm):
    ldr q0, [x0]
    ldp q2, q3, [x2]
    uzp1 v20.16b, v2.16b, v3.16b
    uzp2 v21.16b, v2.16b, v3.16b
    movi v24.16b, #15
    nibperm 0,0,20,21
    str q0, [x1]
    ret
.globl SYM(pqf_uhash_cipher)
SYM(pqf_uhash_cipher):
    ldp q0, q1, [x0]
    adr x3, .Ltables
    ldp q16, q17, [x3]
    ldp q18, q19, [x3, #32]
    ldp q20, q21, [x3, #64]
    ldp q22, q23, [x3, #96]
    movi v24.16b, #15
    mov w3, #52
.Lround:
    ldp q2, q3, [x2], #32
    eor v0.16b, v0.16b, v2.16b
    eor v1.16b, v1.16b, v3.16b
    sbox 0
    sbox 1
    eor v1.16b, v1.16b, v0.16b
    tbl v2.16b, {v1.16b}, v17.16b
    ushr v2.16b, v2.16b, #4
    shl v3.16b, v1.16b, #4
    orr v2.16b, v2.16b, v3.16b
    eor v0.16b, v0.16b, v2.16b
    tbl v2.16b, {v0.16b}, v17.16b
    eor v1.16b, v1.16b, v2.16b
    tbl v2.16b, {v1.16b}, v17.16b
    eor v0.16b, v0.16b, v2.16b
    tbl v2.16b, {v0.16b}, v18.16b
    tbl v3.16b, {v0.16b}, v19.16b
    shl v2.16b, v2.16b, #4
    ushr v3.16b, v3.16b, #4
    orr v2.16b, v2.16b, v3.16b
    eor v1.16b, v1.16b, v2.16b
    eor v0.16b, v0.16b, v1.16b
    nibperm 0,0,20,21
    nibperm 1,1,22,23
    subs w3, w3, #1
    b.ne .Lround
    stp q0, q1, [x0]
    stp q0, q1, [x1]
    ret
.p2align 4
.Ltables:
    .byte 3,0,6,2,5,4,15,14,10,8,7,9,1,12,13,11
    .byte 1,2,3,0,5,6,7,4,9,10,11,8,13,14,15,12
    .byte 2,3,0,1,6,7,4,5,10,11,8,9,14,15,12,13
    .byte 3,0,1,2,7,4,5,6,11,8,9,10,15,12,13,14
    .byte 28,16,30,29,27,24,25,21,3,4,14,7,12,11,9,6
    .byte 18,26,22,23,17,31,19,20,10,15,5,13,0,1,2,8
    .byte 0,1,11,13,10,6,3,9,22,27,24,20,29,16,25,26
    .byte 2,12,8,7,4,5,14,15,18,23,31,28,17,19,30,21
