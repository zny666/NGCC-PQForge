#if defined(__APPLE__)
#define SYMBOL _pqf_vedak1024_sbox
#else
#define SYMBOL pqf_vedak1024_sbox
#endif
.text
.p2align 4
.globl SYMBOL
#if defined(__APPLE__)
.private_extern SYMBOL
#else
.hidden SYMBOL
.type SYMBOL, %function
#endif
// Exactly 40 uint64_t words; only caller-saved registers are touched.
SYMBOL:
    adr x1, .Lnibbles
    ldr q0, [x1]
    movi v1.16b, #15
    mov w2, #5
.Lloop:
    ldp q2, q4, [x0]
    ldp q6, q16, [x0, #32]
    and v3.16b, v2.16b, v1.16b
    and v5.16b, v4.16b, v1.16b
    and v7.16b, v6.16b, v1.16b
    and v17.16b, v16.16b, v1.16b
    ushr v2.16b, v2.16b, #4
    ushr v4.16b, v4.16b, #4
    ushr v6.16b, v6.16b, #4
    ushr v16.16b, v16.16b, #4
    tbl v3.16b, {v0.16b}, v3.16b
    tbl v5.16b, {v0.16b}, v5.16b
    tbl v7.16b, {v0.16b}, v7.16b
    tbl v17.16b, {v0.16b}, v17.16b
    tbl v2.16b, {v0.16b}, v2.16b
    tbl v4.16b, {v0.16b}, v4.16b
    tbl v6.16b, {v0.16b}, v6.16b
    tbl v16.16b, {v0.16b}, v16.16b
    shl v2.16b, v2.16b, #4
    shl v4.16b, v4.16b, #4
    shl v6.16b, v6.16b, #4
    shl v16.16b, v16.16b, #4
    orr v2.16b, v2.16b, v3.16b
    orr v4.16b, v4.16b, v5.16b
    orr v6.16b, v6.16b, v7.16b
    orr v16.16b, v16.16b, v17.16b
    stp q2, q4, [x0]
    stp q6, q16, [x0, #32]
    add x0, x0, #64
    subs w2, w2, #1
    b.ne .Lloop
    ret
.p2align 4
.Lnibbles:
    .byte 1,0,5,6,12,9,2,8,10,7,3,15,14,11,4,13
#if !defined(__APPLE__)
.size SYMBOL, .-SYMBOL
.section .note.GNU-stack,"",%progbits
#endif
