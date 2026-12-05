/* BiT-256 q=7681, incomplete N=512: eight butterflies per iteration.
 * x0=u, x1=v, w2=Montgomery twiddle, w3=count (positive multiple of 8),
 * w4=public reduce-layer flag. Only caller-saved SIMD registers are used.
 */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4

/* v1 * v2 -> canonical v1, preserving both signed corrections.
 * The radix multiplier is unsigned even when the input product is signed.
 */
.macro mont
    smull v16.4s, v1.4h, v2.4h
    smull2 v17.4s, v1.8h, v2.8h
    mul v18.8h, v1.8h, v2.8h
    mul v18.8h, v18.8h, v3.8h
    umull v19.4s, v18.4h, v4.4h
    umull2 v20.4s, v18.8h, v4.8h
    sshr v16.4s, v16.4s, #16
    sshr v17.4s, v17.4s, #16
    ushr v19.4s, v19.4s, #16
    ushr v20.4s, v20.4s, #16
    sub v16.4s, v16.4s, v19.4s
    sub v17.4s, v17.4s, v20.4s
    xtn v1.4h, v16.4s
    xtn2 v1.8h, v17.4s
    sshr v18.8h, v1.8h, #15
    and v18.16b, v18.16b, v4.16b
    add v1.8h, v1.8h, v18.8h
    sshr v18.8h, v1.8h, #15
    and v18.16b, v18.16b, v4.16b
    add v1.8h, v1.8h, v18.8h
.endm

.macro reduce reg
    sub \reg\().8h, \reg\().8h, v5.8h
    sshr v18.8h, \reg\().8h, #15
    and v18.16b, v18.16b, v5.16b
    add \reg\().8h, \reg\().8h, v18.8h
    sub \reg\().8h, \reg\().8h, v4.8h
    sshr v18.8h, \reg\().8h, #15
    and v18.16b, v18.16b, v4.16b
    add \reg\().8h, \reg\().8h, v18.8h
.endm

.macro constants
    dup v2.8h, w2
    mov w5, #57857
    dup v3.8h, w5
    mov w5, #7681
    dup v4.8h, w5
    add v5.8h, v4.8h, v4.8h
.endm

.globl SYM(bit256_forward_block)
SYM(bit256_forward_block):
    constants
1:
    ldr q0, [x0]
    ldr q1, [x1]
    mont
    sub v6.8h, v0.8h, v1.8h
    add v6.8h, v6.8h, v4.8h
    add v0.8h, v0.8h, v1.8h
    cbz w4, 2f
    reduce v0
    reduce v6
2:
    str q0, [x0], #16
    str q6, [x1], #16
    subs w3, w3, #8
    b.ne 1b
    ret

.p2align 4
.globl SYM(bit256_inverse_block)
SYM(bit256_inverse_block):
    constants
1:
    ldr q0, [x0]
    ldr q1, [x1]
    sub v6.8h, v0.8h, v1.8h
    add v6.8h, v6.8h, v5.8h
    add v0.8h, v0.8h, v1.8h
    mov v1.16b, v6.16b
    mont
    cbz w4, 2f
    reduce v0
2:
    str q0, [x0], #16
    str q1, [x1], #16
    subs w3, w3, #8
    b.ne 1b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
