#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.macro mix d, s
    eor v\d\().16b, v\d\().16b, v\s\().16b
.endm
.macro linear a,b,c,d,n
.if \n == 16
    eor v25.16b, v\a\().16b, v\c\().16b
    eor v26.16b, v\b\().16b, v\d\().16b
    eor v\a\().16b, v\a\().16b, v26.16b
    eor v\b\().16b, v\b\().16b, v25.16b
    eor v27.16b, v\c\().16b, v26.16b
    eor v28.16b, v\d\().16b, v25.16b
    ext v\c\().16b, v28.16b, v27.16b, #15
    ext v\d\().16b, v27.16b, v28.16b, #15
.else
    eor v25.16b, v\a\().16b, v\c\().16b
    eor v26.16b, v\b\().16b, v\d\().16b
.if \n < 16
    ext v27.16b, v25.16b, v26.16b, #\n
    ext v28.16b, v26.16b, v25.16b, #\n
.elseif \n == 16
    mov v27.16b, v26.16b
    mov v28.16b, v25.16b
.else
    ext v27.16b, v26.16b, v25.16b, #(\n-16)
    ext v28.16b, v25.16b, v26.16b, #(\n-16)
.endif
    eor v\a\().16b, v\a\().16b, v27.16b
    eor v\b\().16b, v\b\().16b, v28.16b
    eor v25.16b, v\c\().16b, v27.16b
    eor v26.16b, v\d\().16b, v28.16b
    ext v\c\().16b, v26.16b, v25.16b, #15
    ext v\d\().16b, v25.16b, v26.16b, #15
.endif
.endm
.macro unpack a,b,c,d,off
    ldp q25, q26, [x0, #\off]
    ushr v27.16b, v25.16b, #4
    and v25.16b, v25.16b, v30.16b
    ushr v28.16b, v26.16b, #4
    and v26.16b, v26.16b, v30.16b
    zip1 v\a\().16b, v27.16b, v25.16b
    zip2 v\b\().16b, v27.16b, v25.16b
    zip1 v\c\().16b, v28.16b, v26.16b
    zip2 v\d\().16b, v28.16b, v26.16b
.endm
.macro pack a,b,c,d,off
    uzp1 v25.16b, v\a\().16b, v\b\().16b
    uzp2 v26.16b, v\a\().16b, v\b\().16b
    shl v25.16b, v25.16b, #4
    orr v25.16b, v25.16b, v26.16b
    uzp1 v27.16b, v\c\().16b, v\d\().16b
    uzp2 v28.16b, v\c\().16b, v\d\().16b
    shl v27.16b, v27.16b, #4
    orr v27.16b, v27.16b, v28.16b
    stp q25, q27, [x0, #\off]
.endm
.macro rowconst a,b,c,d,n
    movi v25.16b, #\n
    eor v\a\().16b, v\a\().16b, v25.16b
    eor v\b\().16b, v\b\().16b, v25.16b
    eor v\c\().16b, v\c\().16b, v25.16b
    eor v\d\().16b, v\d\().16b, v25.16b
.endm
.globl SYM(pqf_chash_permute)
SYM(pqf_chash_permute):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    movi v30.16b, #15
    adr x2, .Lsbox
    ldr q24, [x2]
    adr x3, .Lfused_sboxes
    unpack 0,1,2,3,0
    unpack 4,5,6,7,32
    unpack 8,9,10,11,64
    unpack 12,13,14,15,96
    unpack 16,17,18,19,128
    unpack 20,21,22,23,160
    ldp q29, q30, [x3]
    ldr q31, [x3, #32]
    mov w2, #28
.Lround:
.irp r,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23
    tbl v\r\().16b, {v24.16b}, v\r\().16b
.endr
    mix 12,8
    mix 13,9
    mix 14,10
    mix 15,11
    mix 16,0
    mix 17,1
    mix 18,2
    mix 19,3
    mix 20,4
    mix 21,5
    mix 22,6
    mix 23,7
    mix 0,12
    mix 1,13
    mix 2,14
    mix 3,15
    mix 4,16
    mix 5,17
    mix 6,18
    mix 7,19
    mix 8,20
    mix 9,21
    mix 10,22
    mix 11,23
    mix 12,4
    mix 13,5
    mix 14,6
    mix 15,7
    mix 16,8
    mix 17,9
    mix 18,10
    mix 19,11
    mix 20,0
    mix 21,1
    mix 22,2
    mix 23,3
    tbl v0.16b, {v29.16b}, v0.16b
    tbl v1.16b, {v29.16b}, v1.16b
    tbl v2.16b, {v29.16b}, v2.16b
    tbl v3.16b, {v29.16b}, v3.16b
    tbl v4.16b, {v30.16b}, v4.16b
    tbl v5.16b, {v30.16b}, v5.16b
    tbl v6.16b, {v30.16b}, v6.16b
    tbl v7.16b, {v30.16b}, v7.16b
    tbl v8.16b, {v31.16b}, v8.16b
    tbl v9.16b, {v31.16b}, v9.16b
    tbl v10.16b, {v31.16b}, v10.16b
    tbl v11.16b, {v31.16b}, v11.16b
    ldr q25, [x3, #48]
    tbl v12.16b, {v25.16b}, v12.16b
    tbl v13.16b, {v25.16b}, v13.16b
    tbl v14.16b, {v25.16b}, v14.16b
    tbl v15.16b, {v25.16b}, v15.16b
    ldr q25, [x3, #64]
    tbl v16.16b, {v25.16b}, v16.16b
    tbl v17.16b, {v25.16b}, v17.16b
    tbl v18.16b, {v25.16b}, v18.16b
    tbl v19.16b, {v25.16b}, v19.16b
    ldr q25, [x3, #80]
    tbl v20.16b, {v25.16b}, v20.16b
    tbl v21.16b, {v25.16b}, v21.16b
    tbl v22.16b, {v25.16b}, v22.16b
    tbl v23.16b, {v25.16b}, v23.16b
.irp n,15,7,23,16
    linear 0,1,2,3,\n
    linear 4,5,6,7,\n
    linear 8,9,10,11,\n
    linear 12,13,14,15,\n
    linear 16,17,18,19,\n
    linear 20,21,22,23,\n
.endr
    ldr q25, [x1], #16
    eor v0.16b, v0.16b, v25.16b
    subs w2, w2, #1
    b.ne .Lround
    pack 0,1,2,3,0
    pack 4,5,6,7,32
    pack 8,9,10,11,64
    pack 12,13,14,15,96
    pack 16,17,18,19,128
    pack 20,21,22,23,160
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.Lsbox:
    .byte 1,4,0,12,3,2,5,11,10,8,6,15,7,9,13,14

.p2align 4
.Lfused_sboxes:
    .byte 7,9,13,14,10,8,6,15,3,2,5,11,1,4,0,12
    .byte 8,10,15,6,9,7,14,13,4,1,12,0,2,3,11,5
    .byte 1,4,0,12,3,2,5,11,10,8,6,15,7,9,13,14
    .byte 10,8,6,15,7,9,13,14,1,4,0,12,3,2,5,11
    .byte 15,6,8,10,14,13,9,7,12,0,4,1,11,5,2,3
    .byte 0,12,1,4,5,11,3,2,6,15,10,8,13,14,7,9
