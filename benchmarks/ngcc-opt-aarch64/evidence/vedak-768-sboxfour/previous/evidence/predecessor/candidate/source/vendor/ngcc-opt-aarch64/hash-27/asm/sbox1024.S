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
    mov w2, #20
.Lloop:
    ldr q2, [x0]
    and v3.16b, v2.16b, v1.16b
    ushr v2.16b, v2.16b, #4
    tbl v3.16b, {v0.16b}, v3.16b
    tbl v2.16b, {v0.16b}, v2.16b
    shl v2.16b, v2.16b, #4
    orr v2.16b, v2.16b, v3.16b
    str q2, [x0], #16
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
