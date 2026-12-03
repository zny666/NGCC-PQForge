/* Exact signed R=2^16 Montgomery forward butterfly.
 * (a, b, count, int16 zeta, q, qinv, special_half_split).
 * Eight halfwords per NEON iteration, then bounded scalar tails.
 */
#ifdef __APPLE__
#define PQF_SYMBOL(x) _##x
#else
#define PQF_SYMBOL(x) x
#endif
.text
.p2align 4
.globl PQF_SYMBOL(pqf_dtru_forward16)
PQF_SYMBOL(pqf_dtru_forward16):
    sxth w3, w3
    dup v16.8h, w3
    dup v17.8h, w4
    dup v18.8h, w5
    cmp w2, #8
    b.lo 3f
1:
    ldr q0, [x0]
    ldr q1, [x1]
    smull v2.4s, v1.4h, v16.4h
    smull2 v3.4s, v1.8h, v16.8h
    mul v4.8h, v1.8h, v16.8h
    mul v4.8h, v4.8h, v18.8h
    smlsl v2.4s, v4.4h, v17.4h
    smlsl2 v3.4s, v4.8h, v17.8h
    shrn v5.4h, v2.4s, #16
    shrn2 v5.8h, v3.4s, #16
    cbz w6, 2f
    add v1.8h, v0.8h, v1.8h
    sub v1.8h, v1.8h, v5.8h
    b 4f
2:
    sub v1.8h, v0.8h, v5.8h
4:
    add v0.8h, v0.8h, v5.8h
    str q0, [x0], #16
    str q1, [x1], #16
    sub w2, w2, #8
    cmp w2, #8
    b.hs 1b
3:
    cbz w2, 7f
5:
    ldrsh w7, [x0]
    ldrsh w8, [x1]
    mul w9, w8, w3
    mul w10, w9, w5
    sxth w10, w10
    msub w9, w10, w4, w9
    asr w9, w9, #16
    cbz w6, 6f
    add w8, w7, w8
    sub w8, w8, w9
    b 8f
6:
    sub w8, w7, w9
8:
    add w7, w7, w9
    strh w7, [x0], #2
    strh w8, [x1], #2
    subs w2, w2, #1
    b.ne 5b
7:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
