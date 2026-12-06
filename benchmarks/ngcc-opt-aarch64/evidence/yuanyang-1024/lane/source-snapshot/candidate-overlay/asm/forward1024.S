#ifdef __APPLE__
#define FN _yy1024_forward4
#else
#define FN yy1024_forward4
#endif
.text
.p2align 4
.globl FN
#ifndef __APPLE__
.type FN,%function
#endif
/* x0=lower, x1=upper, x2=count (positive multiple of 4), w3=Monty root.
 * Both arrays contain canonical residues modulo 2147352577.
 * Leaf AAPCS64: only caller-saved registers, no stack or x18 use.
 */
FN:
    mov w4, #1
    movk w4, #0x7ffe, lsl #16
    dup v16.4s, w4
    sub w4, w4, #2
    dup v17.4s, w4
    dup v2.4s, w3
1:
    ldr q0, [x0]
    ldr q1, [x1]
    umull v4.2d, v1.2s, v2.2s
    umull2 v5.2d, v1.4s, v2.4s
    mul v6.4s, v1.4s, v2.4s
    mul v6.4s, v6.4s, v17.4s
    umlal v4.2d, v6.2s, v16.2s
    umlal2 v5.2d, v6.4s, v16.4s
    uzp2 v1.4s, v4.4s, v5.4s
    sub v1.4s, v1.4s, v16.4s
    sshr v6.4s, v1.4s, #31
    and v6.16b, v6.16b, v16.16b
    add v1.4s, v1.4s, v6.4s
    add v4.4s, v0.4s, v1.4s
    sub v4.4s, v4.4s, v16.4s
    sshr v6.4s, v4.4s, #31
    and v6.16b, v6.16b, v16.16b
    add v4.4s, v4.4s, v6.4s
    sub v5.4s, v0.4s, v1.4s
    sshr v6.4s, v5.4s, #31
    and v6.16b, v6.16b, v16.16b
    add v5.4s, v5.4s, v6.4s
    str q4, [x0], #16
    str q5, [x1], #16
    subs x2, x2, #4
    b.ne 1b
    ret
#ifndef __APPLE__
.size FN,.-FN
.section .note.GNU-stack,"",%progbits
#endif
