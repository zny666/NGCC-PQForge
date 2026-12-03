#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.macro sub r
    and v25.16b, v\r\().16b, v30.16b
    ushr v26.16b, v\r\().16b, #4
    tbl v27.16b, {v24.16b}, v25.16b
    eor v27.16b, v27.16b, v26.16b
    tbl v28.16b, {v24.16b}, v27.16b
    eor v28.16b, v28.16b, v25.16b
    tbl v29.16b, {v24.16b}, v28.16b
    eor v29.16b, v29.16b, v27.16b
    shl v\r\().16b, v28.16b, #4
    orr v\r\().16b, v\r\().16b, v29.16b
.endm
// AES MixColumns identity: y_i = x_i ^ total ^ xtime(x_i ^ x_next).
.macro mds a,b,c,d
    eor v25.16b, v\a\().16b, v\b\().16b
    eor v26.16b, v\c\().16b, v\d\().16b
    eor v25.16b, v25.16b, v26.16b
    mov v29.16b, v\a\().16b
.irp pair,0,1,2,3
.if \pair == 0
    eor v26.16b, v\a\().16b, v\b\().16b
.elseif \pair == 1
    eor v26.16b, v\b\().16b, v\c\().16b
.elseif \pair == 2
    eor v26.16b, v\c\().16b, v\d\().16b
.else
    eor v26.16b, v\d\().16b, v29.16b
.endif
    sshr v27.16b, v26.16b, #7
    shl v26.16b, v26.16b, #1
    and v27.16b, v27.16b, v31.16b
    eor v26.16b, v26.16b, v27.16b
    eor v26.16b, v26.16b, v25.16b
.if \pair == 0
    eor v\a\().16b, v\a\().16b, v26.16b
.elseif \pair == 1
    eor v\b\().16b, v\b\().16b, v26.16b
.elseif \pair == 2
    eor v\c\().16b, v\c\().16b, v26.16b
.else
    eor v\d\().16b, v\d\().16b, v26.16b
.endif
.endr
.endm
.macro shift a,b,n
    ext v\a\().16b, v\a\().16b, v\a\().16b, #\n
    ext v\b\().16b, v\b\().16b, v\b\().16b, #\n
.endm
.macro pair a,b,c,d
    mov v25.16b, v\a\().16b
    mov v\a\().16b, v\b\().16b
    mov v\b\().16b, v\c\().16b
    mov v\c\().16b, v\d\().16b
    mov v\d\().16b, v25.16b
.endm
.globl SYM(pqf_juzi_permute)
SYM(pqf_juzi_permute):
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q16, q17, [x0, #128]
    ldp q18, q19, [x0, #160]
    ldp q20, q21, [x0, #192]
    ldp q22, q23, [x0, #224]
    adr x2, .Lsbox
    ldr q24, [x2]
    movi v30.16b, #15
    movi v31.16b, #27
    mov w3, #0
    mov w4, #0
.Lround:
    tst w3, #3
    b.ne .Lsub
    ldp q25, q26, [x1], #32
    eor v0.16b, v0.16b, v25.16b
    eor v1.16b, v1.16b, v26.16b
    ldp q25, q26, [x1], #32
    eor v2.16b, v2.16b, v25.16b
    eor v3.16b, v3.16b, v26.16b
.Lsub:
.irp r,0,1,2,3,4,5,6,7,16,17,18,19,20,21,22,23
    sub \r
.endr
    mds 0,2,4,6
    mds 1,3,5,7
    mds 16,18,20,22
    mds 17,19,21,23
    cbz w4, .Lmode0
    cmp w4, #1
    b.eq .Lmode1
    pair 2,3,18,19
    mov v25.16b, v4.16b
    mov v26.16b, v5.16b
    mov v4.16b, v20.16b
    mov v5.16b, v21.16b
    mov v20.16b, v25.16b
    mov v21.16b, v26.16b
    pair 23,22,7,6
    mov w4, #0
    b .Lnext
.Lmode1:
    shift 2,3,4
    shift 4,5,8
    shift 6,7,12
    shift 18,19,4
    shift 20,21,8
    shift 22,23,12
    mov w4, #2
    b .Lnext
.Lmode0:
    adr x2, .Lmaps
    ldr q25, [x2]
    tbl v2.16b, {v2.16b}, v25.16b
    tbl v3.16b, {v3.16b}, v25.16b
    tbl v18.16b, {v18.16b}, v25.16b
    tbl v19.16b, {v19.16b}, v25.16b
    ldr q25, [x2, #16]
    tbl v4.16b, {v4.16b}, v25.16b
    tbl v5.16b, {v5.16b}, v25.16b
    tbl v20.16b, {v20.16b}, v25.16b
    tbl v21.16b, {v21.16b}, v25.16b
    ldr q25, [x2, #32]
    tbl v6.16b, {v6.16b}, v25.16b
    tbl v7.16b, {v7.16b}, v25.16b
    tbl v22.16b, {v22.16b}, v25.16b
    tbl v23.16b, {v23.16b}, v25.16b
    mov w4, #1
.Lnext:
    add w3, w3, #1
    cmp w3, #24
    b.ne .Lround
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    stp q4, q5, [x0, #64]
    stp q6, q7, [x0, #96]
    stp q16, q17, [x0, #128]
    stp q18, q19, [x0, #160]
    stp q20, q21, [x0, #192]
    stp q22, q23, [x0, #224]
    ret
.p2align 4
.Lsbox:
    .byte 9,0,4,11,13,12,3,15,1,10,2,6,7,5,8,14
.Lmaps:
    .byte 1,2,3,0,5,6,7,4,9,10,11,8,13,14,15,12
    .byte 2,3,0,1,6,7,4,5,10,11,8,9,14,15,12,13
    .byte 3,0,1,2,7,4,5,6,11,8,9,10,15,12,13,14
