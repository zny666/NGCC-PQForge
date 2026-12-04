#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
/* v0-v6 hold the reference r0-r6 as zero-extended 32-bit lanes.
 * Mask at each uint16_t assignment; inverse products wrap at 32 bits.
 */
.macro wrap reg
    and \reg\().16b, \reg\().16b, v27.16b
.endm

.macro accumulate reg, offset
    ldr d16, [x4, #\offset]
    ushll v16.4s, v16.4h, #0
    add v16.4s, v16.4s, \reg\().4s
    xtn v17.4h, v16.4s
    str d17, [x4, #\offset]
.endm

.p2align 4
.globl SYM(pqf_viper_interpolate)
/* x0: zeroed 512-halfword product; x1: seven 128-halfword convolutions. */
SYM(pqf_viper_interpolate):
    mov w2, #43691
    dup v24.4s, w2
    mov w2, #36409
    dup v25.4s, w2
    mov w2, #61167
    dup v26.4s, w2
    mov w2, #65535
    dup v27.4s, w2
    movi v28.4s, #45
    movi v29.4s, #30
    mov x2, #0
1:
    add x3, x1, x2
    add x4, x0, x2
    ldr d0, [x3]
    ldr d1, [x3, #256]
    ldr d2, [x3, #512]
    ldr d3, [x3, #768]
    ldr d4, [x3, #1024]
    ldr d5, [x3, #1280]
    ldr d6, [x3, #1536]
    ushll v0.4s, v0.4h, #0
    ushll v1.4s, v1.4h, #0
    ushll v2.4s, v2.4h, #0
    ushll v3.4s, v3.4h, #0
    ushll v4.4s, v4.4h, #0
    ushll v5.4s, v5.4h, #0
    ushll v6.4s, v6.4h, #0
    add v1.4s, v1.4s, v4.4s
    wrap v1
    sub v5.4s, v5.4s, v4.4s
    wrap v5
    sub v3.4s, v3.4s, v2.4s
    sshr v3.4s, v3.4s, #1
    wrap v3
    sub v4.4s, v4.4s, v0.4s
    wrap v4
    shl v7.4s, v6.4s, #6
    sub v4.4s, v4.4s, v7.4s
    wrap v4
    shl v4.4s, v4.4s, #1
    add v4.4s, v4.4s, v5.4s
    wrap v4
    add v2.4s, v2.4s, v3.4s
    wrap v2
    shl v7.4s, v2.4s, #6
    sub v1.4s, v1.4s, v7.4s
    sub v1.4s, v1.4s, v2.4s
    wrap v1
    sub v2.4s, v2.4s, v6.4s
    wrap v2
    sub v2.4s, v2.4s, v0.4s
    wrap v2
    mla v1.4s, v2.4s, v28.4s
    wrap v1
    shl v7.4s, v2.4s, #3
    sub v4.4s, v4.4s, v7.4s
    mul v4.4s, v4.4s, v24.4s
    ushr v4.4s, v4.4s, #3
    wrap v4
    add v5.4s, v5.4s, v1.4s
    wrap v5
    shl v7.4s, v3.4s, #4
    add v1.4s, v1.4s, v7.4s
    mul v1.4s, v1.4s, v25.4s
    ushr v1.4s, v1.4s, #1
    wrap v1
    add v3.4s, v3.4s, v1.4s
    neg v3.4s, v3.4s
    wrap v3
    mul v7.4s, v1.4s, v29.4s
    sub v5.4s, v7.4s, v5.4s
    mul v5.4s, v5.4s, v26.4s
    ushr v5.4s, v5.4s, #2
    wrap v5
    sub v2.4s, v2.4s, v4.4s
    wrap v2
    sub v1.4s, v1.4s, v5.4s
    wrap v1
    accumulate v6, 0
    accumulate v5, 128
    accumulate v4, 256
    accumulate v3, 384
    accumulate v2, 512
    accumulate v1, 640
    accumulate v0, 768
    add x2, x2, #8
    cmp x2, #256
    b.ne 1b
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
