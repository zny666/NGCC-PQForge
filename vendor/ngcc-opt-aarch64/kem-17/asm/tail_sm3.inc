#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* One fixed SM3 tail: zero[16] || BE32(1) || 0x80 || zero[35]
 * || BE64(1696). The schedule is generated from those exact bytes. */
.p2align 4
.globl SYM(pqf_hep_sm3_tail208)
SYM(pqf_hep_sm3_tail208):
1:
    ldp w5, w6, [x0]
    ldp w7, w8, [x0, #8]
    ldp w9, w10, [x0, #16]
    ldp w11, w12, [x0, #24]
    .macro tail_round a,b,c,d,e,f,g,h,w,wp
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
    .if \wp != 0
        movz w2, #(\wp & 65535)
        movk w2, #((\wp >> 16) & 65535), lsl #16
        add w16, w16, w2
    .endif
    add \d, w16, w14
    add w17, w17, \h
    .if \w != 0
        movz w2, #(\w & 65535)
        movk w2, #((\w >> 16) & 65535), lsl #16
        add w17, w17, w2
    .endif
    add w17, w17, w15
    ror \b, \b, #23
    ror \f, \f, #13
    eor \h, w17, w17, ror #23
    eor \h, \h, w17, ror #15
    .set zj, zj+1
    .endm
    .set zj, 0
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00000000,0x00000001
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x00000000,0x80000000
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x00000000,0x00000000
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x00000000,0x00000000
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00000001,0x00000001
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x80000000,0x80000000
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x00000000,0x00000000
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x00000000,0x00000000
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00000000,0x00000000
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x00000000,0x00000000
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x00000000,0x00000000
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x00000000,0x000006a0
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00000000,0x00000000
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x00000000,0x00000080
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x00000000,0x0351a9e8
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x000006a0,0x000006a0
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00000000,0x00c0a021
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x00000080,0x800a57f2
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x0351a9e8,0x0351a9e8
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x00000000,0x2008a0a8
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00c0a021,0xd9ef0613
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x800a5772,0x800a5772
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x00000000,0x1afeb287
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x2008a0a8,0xad1dfee3
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0xd92fa632,0xd92cf632
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x00000000,0x400860a1
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x1afeb287,0xd8154512
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x8d155e4b,0xde4578e8
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00035000,0x5cfbc607
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x400860a1,0xcfda8a7c
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0xc2ebf795,0xf7eb1695
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x535026a3,0xb1700c89
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x5cf89607,0x3fc5adc0
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x8fd2eadd,0xcc59f42a
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x3500e100,0x6c9742b0
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0xe2202a2a,0x4f455a2a
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x633d3bc7,0x633e5ec7
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x438b1ef7,0x160358dc
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x5997a3b0,0x60d446ae
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0xad657000,0xeb2054c9
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x00036500,0x2fa6bc04
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x5588462b,0x951747bc
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x3943e51e,0xc6182f3e
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x464524c9,0xdc6ba1d2
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x2fa5d904,0x50b9bc8b
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0xc09f0197,0xb28b6307
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0xff5bca20,0x9c7b110e
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x9a2e851b,0x1ded8af0
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x7f1c658f,0x37c79bf6
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x72146290,0x2280cdcf
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x6320db2e,0x950ebb03
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x87c30feb,0xd0d7aba4
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x48dbfe79,0xc8252e40
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x5094af5f,0x2aed363d
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0xf62e602d,0xfc0bcd1e
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x5714a44f,0xb4f6bed4
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x80fed039,0x191e0f94
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x7a799962,0x3ed3c1bd
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x0a25ad33,0x2f7eb1b6
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0xe3e21a9b,0xfdc2d7f1
    tail_round w5,w6,w7,w8,w9,w10,w11,w12,0x99e0dfad,0x0d6d554a
    tail_round w8,w5,w6,w7,w12,w9,w10,w11,0x44aa58df,0xa42334a0
    tail_round w7,w8,w5,w6,w11,w12,w9,w10,0x255b1c85,0x0191e80c
    tail_round w6,w7,w8,w5,w10,w11,w12,w9,0x1e20cd6a,0xfe44852e
    .purgem tail_round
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
2:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
