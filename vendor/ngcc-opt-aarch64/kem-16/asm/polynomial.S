/* Karatsuba leaf: x0=zeroed 2*n-word result, x1=a, x2=b, x3=n.
 * No SVE. Unaligned loads/stores are supported; no read past 2*n words. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_hare_product)
SYM(pqf_hare_product):
    cbz x3, 3f
    mov x4, #0
1:
    ldr d0, [x1], #8
    add x5, x0, x4, lsl #3
    mov x6, x2
    mov x7, x3
2:
    ldr d1, [x6], #8
    pmull v2.1q, v0.1d, v1.1d
    ldr q3, [x5]
    eor v3.16b, v3.16b, v2.16b
    str q3, [x5]
    add x5, x5, #8
    subs x7, x7, #1
    b.ne 2b
    add x4, x4, #1
    cmp x4, x3
    b.ne 1b
3:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
