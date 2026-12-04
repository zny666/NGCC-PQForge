#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
// out[n] = Horner(coeff[degree], points[n]). No out/coeff overlap.
.globl SYM(pqf_uvw_horner)
SYM(pqf_uvw_horner):
    cbz x2, 9f
    dup v16.4s, w5
    mov w6, #-1
    udiv w6, w6, w5
    dup v17.4s, w6
1:
    cmp x2, #8
    b.lo 5f
    ldr q0, [x1], #16
    movi v1.8h, #0
    mov x6, x4
2:
    cbz x6, 4f
    sub x6, x6, #1
    ldrh w7, [x3, x6, lsl #1]
    umull v2.4s, v1.4h, v0.4h
    umull2 v3.4s, v1.8h, v0.8h
    // Keep coefficients canonical; x*point+coeff < 2^32 even for
    // full uint16 points. The reciprocal correction remains exact.
    dup v18.4s, w7
    add v2.4s, v2.4s, v18.4s
    add v3.4s, v3.4s, v18.4s
    umull v26.2d, v2.2s, v17.2s
    umull2 v27.2d, v2.4s, v17.4s
    shrn v26.2s, v26.2d, #32
    shrn2 v26.4s, v27.2d, #32
    mls v2.4s, v26.4s, v16.4s
    cmhs v27.4s, v2.4s, v16.4s
    and v27.16b, v27.16b, v16.16b
    sub v2.4s, v2.4s, v27.4s
    umull v26.2d, v3.2s, v17.2s
    umull2 v27.2d, v3.4s, v17.4s
    shrn v26.2s, v26.2d, #32
    shrn2 v26.4s, v27.2d, #32
    mls v3.4s, v26.4s, v16.4s
    cmhs v27.4s, v3.4s, v16.4s
    and v27.16b, v27.16b, v16.16b
    sub v3.4s, v3.4s, v27.4s
    xtn v1.4h, v2.4s
    xtn2 v1.8h, v3.4s
    b 2b
4:
    str q1, [x0], #16
    sub x2, x2, #8
    b 1b
5:
    cbz x2, 9f
    ldrh w6, [x1], #2
    mov w7, #0
    mov x8, x4
6:
    cbz x8, 7f
    sub x8, x8, #1
    ldrh w9, [x3, x8, lsl #1]
    madd w7, w7, w6, w9
    udiv w10, w7, w5
    msub w7, w10, w5, w7
    b 6b
7:
    strh w7, [x0], #2
    sub x2, x2, #1
    b 5b
9:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
