#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_polar_transform)
SYM(pqf_polar_transform):
    adr x9, .Lpolar_masks
    ld1 {v16.16b, v17.16b, v18.16b, v19.16b}, [x9]
    movi v20.16b, #1
    mov x9, x0
    mov w10, w1
/* The first four binary butterfly stages stay in one vector register. */
1:
    ldr q0, [x9]
    ext v1.16b, v0.16b, v0.16b, #1
    eor v1.16b, v0.16b, v1.16b
    and v1.16b, v1.16b, v20.16b
    bit v0.16b, v1.16b, v16.16b
    ext v1.16b, v0.16b, v0.16b, #2
    eor v1.16b, v0.16b, v1.16b
    and v1.16b, v1.16b, v20.16b
    bit v0.16b, v1.16b, v17.16b
    ext v1.16b, v0.16b, v0.16b, #4
    eor v1.16b, v0.16b, v1.16b
    and v1.16b, v1.16b, v20.16b
    bit v0.16b, v1.16b, v18.16b
    ext v1.16b, v0.16b, v0.16b, #8
    eor v1.16b, v0.16b, v1.16b
    and v1.16b, v1.16b, v20.16b
    bit v0.16b, v1.16b, v19.16b
    str q0, [x9], #16
    subs w10, w10, #16
    b.ne 1b
    mov w9, #16
2:
    mov w10, #0
3:
    add x11, x0, x10
    add x12, x11, x9
    mov w13, w9
4:
    ldr q0, [x11]
    ldr q1, [x12], #16
    eor v0.16b, v0.16b, v1.16b
    and v0.16b, v0.16b, v20.16b
    str q0, [x11], #16
    subs w13, w13, #16
    b.ne 4b
    add w10, w10, w9, lsl #1
    cmp w10, w1
    b.lo 3b
    lsl w9, w9, #1
    cmp w9, w1
    b.lo 2b
    ret
.p2align 4
.Lpolar_masks:
    .byte 255,0,255,0,255,0,255,0,255,0,255,0,255,0,255,0
    .byte 255,255,0,0,255,255,0,0,255,255,0,0,255,255,0,0
    .byte 255,255,255,255,0,0,0,0,255,255,255,255,0,0,0,0
    .byte 255,255,255,255,255,255,255,255,0,0,0,0,0,0,0,0
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
