#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* Compress complete all-zero message blocks. Their expanded words and
 * W[j]^W[j+4] are also zero. All registers are caller-saved. */
.p2align 4
.globl SYM(pqf_hep_sm3_zero)
SYM(pqf_hep_sm3_zero):
    cbz x1, 2f
1:
    ldp w5, w6, [x0]
    ldp w7, w8, [x0, #8]
    ldp w9, w10, [x0, #16]
    ldp w11, w12, [x0, #24]
    .macro zero_round a,b,c,d,e,f,g,h
    .if zj < 16
        .set zt, 0x79cc4519
    .else
        .set zt, 0x7a879d8a
    .endif
    .set ztj, ((zt << (zj%32)) | (zt >> ((32-(zj%32))%32))) & 0xffffffff
    movz w13, #(ztj & 65535)
    movk w13, #((ztj >> 16) & 65535), lsl #16
    ror w14, \a, #20
    add w15, w14, \e
    add w15, w15, w13
    ror w15, w15, #25
    eor w14, w14, w15
    .if zj < 16
        eor w16, \a, \b
        eor w16, w16, \c
        eor w17, \e, \f
        eor w17, w17, \g
    .else
        and w16, \a, \b
        orr w3, \a, \b
        and w3, w3, \c
        orr w16, w16, w3
        eor w17, \f, \g
        and w17, w17, \e
        eor w17, w17, \g
    .endif
    add w16, w16, \d
    add \d, w16, w14
    add w17, w17, \h
    add w17, w17, w15
    ror \b, \b, #23
    ror \f, \f, #13
    eor \h, w17, w17, ror #23
    eor \h, \h, w17, ror #15
    .set zj, zj+1
    .endm
    .set zj, 0
    .rept 16
        zero_round w5,w6,w7,w8,w9,w10,w11,w12
        zero_round w8,w5,w6,w7,w12,w9,w10,w11
        zero_round w7,w8,w5,w6,w11,w12,w9,w10
        zero_round w6,w7,w8,w5,w10,w11,w12,w9
    .endr
    ldp w13, w14, [x0]
    eor w5, w5, w13
    eor w6, w6, w14
    stp w5, w6, [x0]
    ldp w13, w14, [x0, #8]
    eor w7, w7, w13
    eor w8, w8, w14
    stp w7, w8, [x0, #8]
    ldp w13, w14, [x0, #16]
    eor w9, w9, w13
    eor w10, w10, w14
    stp w9, w10, [x0, #16]
    ldp w13, w14, [x0, #24]
    eor w11, w11, w13
    eor w12, w12, w14
    stp w11, w12, [x0, #24]
    subs x1, x1, #1
    b.ne 1b
2:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
