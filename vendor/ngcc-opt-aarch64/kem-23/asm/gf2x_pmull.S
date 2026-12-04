/* PQForge kem-23: carry-less polynomial multiplication over GF(2) with PMULL.
 *
 * void pqf_gf2x_mul(uint64_t *r, const uint64_t *a, const uint64_t *b, uint64_t n)
 *   r: 2*n words, zeroed then accumulated (x0)
 *   a: n words (x1), b: n words (x2)
 *
 * The output row for each a[i] is accumulated as 128-bit lane pairs.  A
 * two-word tile produces [A0, A1^B0] plus the carry B1 that is folded into
 * the next tile, so every load/store is a single aligned 16-byte access and
 * never partially overlaps the preceding store. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 2
.globl SYM(pqf_gf2x_mul)
SYM(pqf_gf2x_mul):
    movi v0.16b, #0
    mov x8, x0
    mov x9, x3
1:
    str q0, [x8], #16
    subs x9, x9, #1
    b.ne 1b
    movi v7.16b, #0
    movi v6.16b, #0
    mov x4, x3
    mov x5, x0
2:
    ldr x10, [x1], #8
    dup v0.2d, x10
    lsr x11, x3, #1
    mov x12, x2
    mov x13, x5
    movi v6.16b, #0
3:
    ldr q1, [x12], #16
    pmull v2.1q, v1.1d, v0.1d
    pmull2 v3.1q, v1.2d, v0.2d
    zip1 v4.2d, v7.2d, v3.2d
    eor v2.16b, v2.16b, v4.16b
    eor v2.16b, v2.16b, v6.16b
    ldr q5, [x13]
    eor v5.16b, v5.16b, v2.16b
    str q5, [x13], #16
    ext v6.16b, v3.16b, v7.16b, #8
    subs x11, x11, #1
    b.ne 3b
    tbz x3, #0, 4f
    ldr d1, [x12]
    pmull v2.1q, v1.1d, v0.1d
    eor v2.16b, v2.16b, v6.16b
    ldr q5, [x13]
    eor v5.16b, v5.16b, v2.16b
    str q5, [x13]
    b 5f
4:
    umov x10, v6.d[0]
    ldr x11, [x13]
    eor x11, x11, x10
    str x11, [x13]
5:
    add x5, x5, #8
    subs x4, x4, #1
    b.ne 2b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
