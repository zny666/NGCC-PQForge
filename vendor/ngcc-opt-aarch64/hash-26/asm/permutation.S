/* Generated fixed instruction schedule; materializer stays in external cache. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text

.p2align 4
.globl SYM(pqf_chime_permute)
SYM(pqf_chime_permute):
    cmp w1, #0
    b.le L_chime_ret
    mov w2, #0
    mov w3, #0
#ifdef __APPLE__
    adrp x4, L_chime_rc@PAGE
    add x4, x4, L_chime_rc@PAGEOFF
#else
    adrp x4, L_chime_rc
    add x4, x4, :lo12:L_chime_rc
#endif
    ldp q0, q1, [x0, #0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q16, q17, [x0, #128]
    ldp q18, q19, [x0, #160]
L_chime_round:
    ext v20.16b, v18.16b, v18.16b, #4
    eor v6.16b, v6.16b, v20.16b
    eor v4.16b, v4.16b, v2.16b
    shl v20.2d, v0.2d, #29
    sri v20.2d, v0.2d, #35
    eor v16.16b, v16.16b, v20.16b
    shl v20.2d, v2.2d, #31
    sri v20.2d, v2.2d, #33
    eor v6.16b, v6.16b, v20.16b
    shl v20.2d, v0.2d, #13
    sri v20.2d, v0.2d, #51
    eor v18.16b, v18.16b, v20.16b
    eor v16.16b, v16.16b, v6.16b
    ext v20.16b, v19.16b, v19.16b, #4
    eor v7.16b, v7.16b, v20.16b
    eor v5.16b, v5.16b, v3.16b
    shl v20.2d, v1.2d, #29
    sri v20.2d, v1.2d, #35
    eor v17.16b, v17.16b, v20.16b
    shl v20.2d, v3.2d, #31
    sri v20.2d, v3.2d, #33
    eor v7.16b, v7.16b, v20.16b
    shl v20.2d, v1.2d, #13
    sri v20.2d, v1.2d, #51
    eor v19.16b, v19.16b, v20.16b
    eor v17.16b, v17.16b, v7.16b
    ext v20.16b, v1.16b, v0.16b, #8
    ext v1.16b, v0.16b, v1.16b, #8
    mov v0.16b, v20.16b
    mov v20.16b, v2.16b
    mov v2.16b, v3.16b
    mov v3.16b, v20.16b
    ext v20.16b, v16.16b, v16.16b, #8
    eor v0.16b, v0.16b, v20.16b
    ext v20.16b, v6.16b, v6.16b, #4
    eor v18.16b, v18.16b, v20.16b
    ext v20.16b, v4.16b, v4.16b, #4
    eor v2.16b, v2.16b, v20.16b
    shl v20.2d, v0.2d, #7
    eor v6.16b, v6.16b, v20.16b
    ushr v20.2d, v2.2d, #5
    eor v18.16b, v18.16b, v20.16b
    ext v20.16b, v17.16b, v17.16b, #8
    eor v1.16b, v1.16b, v20.16b
    ext v20.16b, v7.16b, v7.16b, #4
    eor v19.16b, v19.16b, v20.16b
    ext v20.16b, v5.16b, v5.16b, #4
    eor v3.16b, v3.16b, v20.16b
    shl v20.2d, v1.2d, #7
    eor v7.16b, v7.16b, v20.16b
    ushr v20.2d, v3.2d, #5
    eor v19.16b, v19.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v0.16b, v0.16b, v20.16b
    eor v1.16b, v1.16b, v20.16b
    tbnz w2, #0, L_chime_odd
    bic v20.16b, v16.16b, v4.16b
    bic v21.16b, v0.16b, v16.16b
    bic v22.16b, v4.16b, v0.16b
    eor v0.16b, v0.16b, v20.16b
    eor v4.16b, v4.16b, v21.16b
    eor v16.16b, v16.16b, v22.16b
    bic v20.16b, v17.16b, v5.16b
    bic v21.16b, v1.16b, v17.16b
    bic v22.16b, v5.16b, v1.16b
    eor v1.16b, v1.16b, v20.16b
    eor v5.16b, v5.16b, v21.16b
    eor v17.16b, v17.16b, v22.16b
    bic v20.16b, v18.16b, v6.16b
    bic v21.16b, v2.16b, v18.16b
    bic v22.16b, v6.16b, v2.16b
    eor v2.16b, v2.16b, v20.16b
    eor v6.16b, v6.16b, v21.16b
    eor v18.16b, v18.16b, v22.16b
    bic v20.16b, v19.16b, v7.16b
    bic v21.16b, v3.16b, v19.16b
    bic v22.16b, v7.16b, v3.16b
    eor v3.16b, v3.16b, v20.16b
    eor v7.16b, v7.16b, v21.16b
    eor v19.16b, v19.16b, v22.16b
    b L_chime_swap
L_chime_odd:
    bic v20.16b, v18.16b, v6.16b
    bic v21.16b, v0.16b, v18.16b
    bic v22.16b, v6.16b, v0.16b
    eor v0.16b, v0.16b, v20.16b
    eor v6.16b, v6.16b, v21.16b
    eor v18.16b, v18.16b, v22.16b
    bic v20.16b, v19.16b, v7.16b
    bic v21.16b, v1.16b, v19.16b
    bic v22.16b, v7.16b, v1.16b
    eor v1.16b, v1.16b, v20.16b
    eor v7.16b, v7.16b, v21.16b
    eor v19.16b, v19.16b, v22.16b
    bic v20.16b, v16.16b, v4.16b
    bic v21.16b, v2.16b, v16.16b
    bic v22.16b, v4.16b, v2.16b
    eor v2.16b, v2.16b, v20.16b
    eor v4.16b, v4.16b, v21.16b
    eor v16.16b, v16.16b, v22.16b
    bic v20.16b, v17.16b, v5.16b
    bic v21.16b, v3.16b, v17.16b
    bic v22.16b, v5.16b, v3.16b
    eor v3.16b, v3.16b, v20.16b
    eor v5.16b, v5.16b, v21.16b
    eor v17.16b, v17.16b, v22.16b
L_chime_swap:
    cmp w3, #3
    b.hs L_chime_reverse
    mov v20.16b, v0.16b
    mov v0.16b, v18.16b
    mov v18.16b, v16.16b
    mov v16.16b, v6.16b
    mov v6.16b, v4.16b
    mov v4.16b, v2.16b
    mov v2.16b, v20.16b
    mov v20.16b, v1.16b
    mov v1.16b, v19.16b
    mov v19.16b, v17.16b
    mov v17.16b, v7.16b
    mov v7.16b, v5.16b
    mov v5.16b, v3.16b
    mov v3.16b, v20.16b
    b L_chime_next
L_chime_reverse:
    mov v20.16b, v0.16b
    mov v0.16b, v2.16b
    mov v2.16b, v4.16b
    mov v4.16b, v6.16b
    mov v6.16b, v16.16b
    mov v16.16b, v18.16b
    mov v18.16b, v20.16b
    mov v20.16b, v1.16b
    mov v1.16b, v3.16b
    mov v3.16b, v5.16b
    mov v5.16b, v7.16b
    mov v7.16b, v17.16b
    mov v17.16b, v19.16b
    mov v19.16b, v20.16b
L_chime_next:
    add w3, w3, #1
    cmp w3, #6
    csel w3, wzr, w3, eq
    add w2, w2, #1
    cmp w2, w1
    b.lt L_chime_round
    stp q0, q1, [x0, #0]
    stp q2, q3, [x0, #32]
    stp q4, q5, [x0, #64]
    stp q6, q7, [x0, #96]
    stp q16, q17, [x0, #128]
    stp q18, q19, [x0, #160]
L_chime_ret:
    ret
.p2align 3
L_chime_rc:
    .quad 0x409ac7567f4a7c15
    .quad 0xe2c34d9dfe94f82b
    .quad 0x40bd3c37ddf743d
    .quad 0xa670580afd29f057
    .quad 0xc9b8de707c746c6d
    .quad 0x6be164b7fbbee87b
    .quad 0x8d29eafd7b096495
    .quad 0x2f167324fa53e0af
    .quad 0x515ef96a799e5cb5
    .quad 0xf0877fd1f8e8d8db
    .quad 0x12cf8417783354ed
    .quad 0xb4340a5ef77dd0f7
    .quad 0xd67c908476c84d1d
    .quad 0x79a516cbf612c92b
    .quad 0x9bed9f31755d4535
    .quad 0x3dda2578f4a7c15f
    .quad 0x5f02abbe73f23d75
    .quad 0xc14b31e5f33cb96b
    .quad 0x60b3b62b7287359d
    .quad 0x82f83c92f1d1b1b7
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
