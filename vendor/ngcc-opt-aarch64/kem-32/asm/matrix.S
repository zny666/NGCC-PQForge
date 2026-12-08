#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_qctm_xor_words)
/* x0 destination, x1 source, w2 count of 64-bit words.
 * Only caller-saved registers; unaligned inputs and exact tails supported. */
SYM(pqf_qctm_xor_words):
    cmp w2, #4
    b.lt 2f
1:
    ldp q0, q1, [x0]
    ldp q2, q3, [x1], #32
    eor v0.16b, v0.16b, v2.16b
    eor v1.16b, v1.16b, v3.16b
    stp q0, q1, [x0], #32
    sub w2, w2, #4
    cmp w2, #4
    b.ge 1b
2:
    cbz w2, 4f
    cmp w2, #0
    b.lt 4f
3:
    ldr x3, [x0]
    ldr x4, [x1], #8
    eor x3, x3, x4
    str x3, [x0], #8
    subs w2, w2, #1
    b.ne 3b
4:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
