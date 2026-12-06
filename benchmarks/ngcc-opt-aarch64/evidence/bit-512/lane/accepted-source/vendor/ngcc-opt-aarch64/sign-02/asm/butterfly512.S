#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
.p2align 4

// Four signed products, unsigned radix correction, exact fixed corrections.
.macro mont4 input
    smull v2.2d, \input\().2s, v16.2s
    smull2 v3.2d, \input\().4s, v16.4s
    mul v4.4s, \input\().4s, v16.4s
    mul v4.4s, v4.4s, v17.4s
    umull v5.2d, v4.2s, v18.2s
    umull2 v6.2d, v4.4s, v18.4s
    sub v2.2d, v2.2d, v5.2d
    sub v3.2d, v3.2d, v6.2d
    sshr v2.2d, v2.2d, #32
    sshr v3.2d, v3.2d, #32
    xtn v4.2s, v2.2d
    xtn2 v4.4s, v3.2d
    sshr v5.4s, v4.4s, #31
    and v5.16b, v5.16b, v18.16b
    add v4.4s, v4.4s, v5.4s
    sshr v5.4s, v4.4s, #31
    and v5.16b, v5.16b, v18.16b
    add v4.4s, v4.4s, v5.4s
    sub v4.4s, v4.4s, v18.4s
    sshr v5.4s, v4.4s, #31
    and v5.16b, v5.16b, v18.16b
    add v4.4s, v4.4s, v5.4s
.endm

.macro setup
    dup v16.4s, w2
    mov w5, #(3876559873 & 65535)
    movk w5, #(3876559873 >> 16), lsl #16
    dup v17.4s, w5
    mov w5, #25601
    dup v18.4s, w5
.endm

.macro forward4
    ldr q0, [x0]
    ldr q1, [x1]
    mont4 v1
    add v1.4s, v0.4s, v4.4s
    sub v0.4s, v0.4s, v4.4s
    add v0.4s, v0.4s, v18.4s
    str q1, [x0], #16
    str q0, [x1], #16
.endm

.macro inverse4
    ldr q0, [x0]
    ldr q1, [x1]
    add v19.4s, v0.4s, v1.4s
    sub v1.4s, v0.4s, v1.4s
    mont4 v1
    str q19, [x0], #16
    str q4, [x1], #16
.endm

// x0/x1: disjoint int32 blocks; w2: canonical root; w3: positive multiple of 8.
.globl SYM(bit512_forward_block)
SYM(bit512_forward_block):
    setup
1:
    forward4
    forward4
    subs w3, w3, #8
    b.ne 1b
    ret

.p2align 4
.globl SYM(bit512_inverse_block)
SYM(bit512_inverse_block):
    setup
2:
    inverse4
    inverse4
    subs w3, w3, #8
    b.ne 2b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
