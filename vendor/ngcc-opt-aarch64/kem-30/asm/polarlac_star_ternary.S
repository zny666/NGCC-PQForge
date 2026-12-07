#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
/* out, exact n/2 input bytes, coefficient count n (positive multiple of 32).
 * Submitted bit planes: bits 0&2 - 4&6, then bits 1&3 - 5&7. */
.globl SYM(pqf_polarlac_star_ternary32)
SYM(pqf_polarlac_star_ternary32):
    add x3, x0, x2
    lsr x2, x2, #1
    movi v16.16b, #1
Lstar_sample:
    ldr q0, [x1], #16
    ushr v1.16b, v0.16b, #2
    and v1.16b, v1.16b, v0.16b
    ushr v2.16b, v0.16b, #4
    ushr v3.16b, v0.16b, #6
    and v2.16b, v2.16b, v3.16b
    and v4.16b, v1.16b, v16.16b
    and v5.16b, v2.16b, v16.16b
    sub v4.16b, v4.16b, v5.16b
    ushr v1.16b, v1.16b, #1
    ushr v2.16b, v2.16b, #1
    and v1.16b, v1.16b, v16.16b
    and v2.16b, v2.16b, v16.16b
    sub v1.16b, v1.16b, v2.16b
    sshll v2.8h, v4.8b, #0
    sshll2 v3.8h, v4.16b, #0
    stp q2, q3, [x0], #32
    sshll v2.8h, v1.8b, #0
    sshll2 v3.8h, v1.16b, #0
    stp q2, q3, [x3], #32
    subs x2, x2, #16
    b.ne Lstar_sample
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
