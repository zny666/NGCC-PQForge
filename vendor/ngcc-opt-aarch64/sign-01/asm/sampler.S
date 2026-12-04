#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
/* (out, cur, n, bytes, blen) -> consumed bytes.
 * Exactly four 22-bit LE candidates per eleven input bytes. A partially
 * accepted final group still consumes all eleven bytes, as in the source. */
.globl SYM(pqf_aigis_reject_uniform)
SYM(pqf_aigis_reject_uniform):
    ldr w5, [x1]
    mov w6, #0
    mov w12, #43009
    movk w12, #63, lsl #16
1:
    cmp w5, w2
    b.ge 4f
    add w7, w6, #11
    cmp w7, w4
    b.gt 4f
    add x8, x3, w6, uxtw
    ldr x9, [x8]
    ldrh w10, [x8, #8]
    ldrb w11, [x8, #10]
    mov w6, w7
    ubfx w13, w9, #0, #22
    cmp w13, w12
    b.hs 2f
    str w13, [x0, w5, sxtw #2]
    add w5, w5, #1
    cmp w5, w2
    b.eq 4f
2:
    ubfx x13, x9, #22, #22
    cmp w13, w12
    b.hs 3f
    str w13, [x0, w5, sxtw #2]
    add w5, w5, #1
    cmp w5, w2
    b.eq 4f
3:
    lsr x13, x9, #44
    orr w13, w13, w10, lsl #20
    and w13, w13, #0x3fffff
    cmp w13, w12
    b.hs 5f
    str w13, [x0, w5, sxtw #2]
    add w5, w5, #1
    cmp w5, w2
    b.eq 4f
5:
    lsr w13, w10, #2
    orr w13, w13, w11, lsl #14
    cmp w13, w12
    b.hs 1b
    str w13, [x0, w5, sxtw #2]
    add w5, w5, #1
    b 1b
4:
    str w5, [x1]
    mov w0, w6
    ret

/* Each eta byte is consumed once, including a final partially used byte. */
.macro eta name, bits, mask, eta, limit, chunks
.p2align 4
.globl \name
\name:
    ldr w5, [x1]
    mov w6, #0
    mov w11, #\eta
1:
    cmp w5, w2
    b.ge 4f
    cmp w6, w4
    b.ge 4f
    ldrb w7, [x3, w6, uxtw]
    add w6, w6, #1
    mov w8, #\chunks
2:
    and w9, w7, #\mask
    lsr w7, w7, #\bits
    cmp w9, #\limit
    b.hi 3f
    sub w9, w11, w9
    str w9, [x0, w5, sxtw #2]
    add w5, w5, #1
    cmp w5, w2
    b.eq 4f
3:
    subs w8, w8, #1
    b.ne 2b
    b 1b
4:
    str w5, [x1]
    mov w0, w6
    ret
.endm
eta SYM(pqf_aigis_rej_eta1), 2, 3, 1, 2, 4
eta SYM(pqf_aigis_rej_eta5), 4, 15, 5, 10, 2
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
