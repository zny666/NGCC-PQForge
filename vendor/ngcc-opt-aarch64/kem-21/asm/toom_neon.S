/* All arithmetic is modulo 2^16. No ordinary SVE or streaming mode. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
.p2align 4
.globl SYM(pqf_viper_eval)
/* x0: seven contiguous 64-halfword evaluations; x1: 256 halfwords.
 * Order: infinity, 2, 1, -1, scaled 1/2, scaled -1/2, 0.
 */
SYM(pqf_viper_eval):
    mov x2, #0
1:
    add x3, x1, x2
    ldr q0, [x3]
    ldr q1, [x3, #128]
    ldr q2, [x3, #256]
    ldr q3, [x3, #384]
    add x4, x0, x2
    str q3, [x4]
    str q0, [x4, #768]
    add v4.8h, v0.8h, v2.8h
    add v5.8h, v1.8h, v3.8h
    add v6.8h, v4.8h, v5.8h
    sub v7.8h, v4.8h, v5.8h
    str q6, [x4, #256]
    str q7, [x4, #384]
    shl v4.8h, v0.8h, #2
    add v4.8h, v4.8h, v2.8h
    shl v4.8h, v4.8h, #1
    shl v5.8h, v1.8h, #2
    add v5.8h, v5.8h, v3.8h
    add v6.8h, v4.8h, v5.8h
    sub v7.8h, v4.8h, v5.8h
    str q6, [x4, #512]
    str q7, [x4, #640]
    shl v4.8h, v3.8h, #3
    shl v5.8h, v2.8h, #2
    add v4.8h, v4.8h, v5.8h
    shl v5.8h, v1.8h, #1
    add v4.8h, v4.8h, v5.8h
    add v4.8h, v4.8h, v0.8h
    str q4, [x4, #128]
    add x2, x2, #16
    cmp x2, #128
    b.ne 1b
    ret

.p2align 4
.globl SYM(pqf_viper_conv64)
/* x0: 128 halfwords (last coefficient zero), x1/x2: 64 halfwords.
 * The frozen Karatsuba is an exact convolution modulo 2^16.
 * Keep all of b in caller-saved registers; unaligned output is intentional.
 */
SYM(pqf_viper_conv64):
    ld1 {v16.8h-v19.8h}, [x2], #64
    ld1 {v20.8h-v23.8h}, [x2]
    movi v0.8h, #0
    mov x3, x0
    mov x4, #16
2:
    str q0, [x3], #16
    subs x4, x4, #1
    b.ne 2b
    mov x3, x0
    mov x4, #64
3:
    ld1r {v24.8h}, [x1], #2
    ldp q0, q1, [x3]
    ldp q2, q3, [x3, #32]
    ldp q4, q5, [x3, #64]
    ldp q6, q7, [x3, #96]
    mla v0.8h, v16.8h, v24.8h
    mla v1.8h, v17.8h, v24.8h
    mla v2.8h, v18.8h, v24.8h
    mla v3.8h, v19.8h, v24.8h
    mla v4.8h, v20.8h, v24.8h
    mla v5.8h, v21.8h, v24.8h
    mla v6.8h, v22.8h, v24.8h
    mla v7.8h, v23.8h, v24.8h
    stp q0, q1, [x3]
    stp q2, q3, [x3, #32]
    stp q4, q5, [x3, #64]
    stp q6, q7, [x3, #96]
    add x3, x3, #2
    subs x4, x4, #1
    b.ne 3b
    ret

.p2align 4
.globl SYM(pqf_viper_reduce_acc)
/* x0: 256-halfword accumulator; x1: 512-halfword product. */
SYM(pqf_viper_reduce_acc):
    add x2, x1, #512
    mov x3, #32
4:
    ldr q0, [x0]
    ldr q1, [x1], #16
    ldr q2, [x2], #16
    sub v1.8h, v1.8h, v2.8h
    add v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    subs x3, x3, #1
    b.ne 4b
    ret

.p2align 4
.globl SYM(pqf_viper_mask)
/* x0: accumulator; w1: q-1. */
SYM(pqf_viper_mask):
    dup v1.8h, w1
    mov x2, #32
5:
    ldr q0, [x0]
    and v0.16b, v0.16b, v1.16b
    str q0, [x0], #16
    subs x2, x2, #1
    b.ne 5b
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
