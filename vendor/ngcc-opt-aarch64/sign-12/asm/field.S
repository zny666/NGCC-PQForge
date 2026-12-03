/* Polynomial products, little-endian limbs. All loop bounds are public. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.global SYM(pqf_galas_product)
SYM(pqf_galas_product):
    lsl x4, x3, #1
    mov x5, #0
1:
    str xzr, [x0, x5, lsl #3]
    add x5, x5, #1
    cmp x5, x4
    b.lo 1b
    mov x4, #0
2:
    ldr d0, [x1, x4, lsl #3]
    mov x5, #0
3:
    ldr d1, [x2, x5, lsl #3]
    pmull v2.1q, v0.1d, v1.1d
    add x6, x4, x5
    add x7, x0, x6, lsl #3
    ldr q3, [x7]
    eor v3.16b, v3.16b, v2.16b
    str q3, [x7]
    add x5, x5, #1
    cmp x5, x3
    b.lo 3b
    add x4, x4, #1
    cmp x4, x3
    b.lo 2b
    ret
.p2align 4
.global SYM(pqf_galas_square)
SYM(pqf_galas_square):
    mov x3, #0
4:
    ldr d0, [x1, x3, lsl #3]
    pmull v1.1q, v0.1d, v0.1d
    str q1, [x0], #16
    add x3, x3, #1
    cmp x3, x2
    b.lo 4b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",@progbits
#endif
