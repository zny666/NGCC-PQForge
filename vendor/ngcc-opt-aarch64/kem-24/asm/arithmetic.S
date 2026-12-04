/* Scabbard: all operations wrap modulo 2^16; no prime reduction.
 * Convolution scheduling is adapted from kem-21 pqf_viper_conv64.
 * Only caller-saved registers are used; x18 and v8-v15 are untouched.
 */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_scabbard_eval)
/* x0=9*m halfwords, x1=4*m halfwords, w2=m (16/32/64). */
SYM(pqf_scabbard_eval):
    mov w2, w2
    lsl x3, x2, #1
    mov x4, #0
1:
    add x5, x1, x4
    ldr q0, [x5]
    add x5, x5, x3
    ldr q1, [x5]
    add x5, x5, x3
    ldr q2, [x5]
    add x5, x5, x3
    ldr q3, [x5]
    add v4.8h, v0.8h, v2.8h
    add v5.8h, v1.8h, v3.8h
    add x5, x0, x4
    str q3, [x5]
    add x5, x5, x3
    add v6.8h, v2.8h, v3.8h
    str q6, [x5]
    add x5, x5, x3
    str q2, [x5]
    add x5, x5, x3
    str q5, [x5]
    add x5, x5, x3
    add v6.8h, v4.8h, v5.8h
    str q6, [x5]
    add x5, x5, x3
    str q4, [x5]
    add x5, x5, x3
    str q1, [x5]
    add x5, x5, x3
    add v6.8h, v0.8h, v1.8h
    str q6, [x5]
    add x5, x5, x3
    str q0, [x5]
    add x4, x4, #16
    cmp x4, x3
    b.ne 1b
    ret

.macro convolution name, n
.p2align 4
.globl \name
/* Overwrite 2*n halfwords, final coefficient zero; load exactly n inputs. */
\name:
    ld1 {v16.8h-v17.8h}, [x2], #32
.if \n >= 32
    ld1 {v18.8h-v19.8h}, [x2], #32
.endif
.if \n == 64
    ld1 {v20.8h-v23.8h}, [x2]
.endif
    movi v0.8h, #0
    mov x3, x0
    mov x4, #(\n / 4)
2:
    str q0, [x3], #16
    subs x4, x4, #1
    b.ne 2b
    mov x3, x0
    mov x4, #\n
3:
    ld1r {v24.8h}, [x1], #2
    ldp q0, q1, [x3]
.if \n >= 32
    ldp q2, q3, [x3, #32]
.endif
.if \n == 64
    ldp q4, q5, [x3, #64]
    ldp q6, q7, [x3, #96]
.endif
    mla v0.8h, v16.8h, v24.8h
    mla v1.8h, v17.8h, v24.8h
.if \n >= 32
    mla v2.8h, v18.8h, v24.8h
    mla v3.8h, v19.8h, v24.8h
.endif
.if \n == 64
    mla v4.8h, v20.8h, v24.8h
    mla v5.8h, v21.8h, v24.8h
    mla v6.8h, v22.8h, v24.8h
    mla v7.8h, v23.8h, v24.8h
.endif
    stp q0, q1, [x3]
.if \n >= 32
    stp q2, q3, [x3, #32]
.endif
.if \n == 64
    stp q4, q5, [x3, #64]
    stp q6, q7, [x3, #96]
.endif
    add x3, x3, #2
    subs x4, x4, #1
    b.ne 3b
    ret
.endm
convolution SYM(pqf_scabbard_conv16), 16
convolution SYM(pqf_scabbard_conv32), 32
convolution SYM(pqf_scabbard_conv64), 64

.p2align 4
.globl SYM(pqf_scabbard_add)
/* x0+=x1, exactly w2 halfwords; no reads/writes of the implicit padding. */
SYM(pqf_scabbard_add):
    cmp w2, #8
    b.lo 5f
4:
    ldr q0, [x0]
    ldr q1, [x1], #16
    add v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    sub w2, w2, #8
    cmp w2, #8
    b.hs 4b
5:
    cbz w2, 7f
6:
    ldrh w3, [x0]
    ldrh w4, [x1], #2
    add w3, w3, w4
    strh w3, [x0], #2
    subs w2, w2, #1
    b.ne 6b
7:
    ret

.p2align 4
.globl SYM(pqf_scabbard_merge)
/* dst += low + (sum-high-low)*x^m + high*x^(2*m).
 * x0=dst,x1=high,x2=sum,x3=low,w4=count,w5=m.
 * m>=16, disjoint input arrays, dst initially zero or accumulated.
 */
SYM(pqf_scabbard_merge):
    mov w5, w5
    add x6, x0, x5, lsl #1
    add x7, x6, x5, lsl #1
    cmp w4, #8
    b.lo 9f
8:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    ldr q2, [x3], #16
    sub v1.8h, v1.8h, v0.8h
    sub v1.8h, v1.8h, v2.8h
    ldr q3, [x0]
    ldr q4, [x6]
    ldr q5, [x7]
    add v3.8h, v3.8h, v2.8h
    add v4.8h, v4.8h, v1.8h
    add v5.8h, v5.8h, v0.8h
    str q3, [x0], #16
    str q4, [x6], #16
    str q5, [x7], #16
    sub w4, w4, #8
    cmp w4, #8
    b.hs 8b
9:
    cbz w4, 11f
10:
    ldrh w9, [x1], #2
    ldrh w10, [x2], #2
    ldrh w11, [x3], #2
    sub w10, w10, w9
    sub w10, w10, w11
    ldrh w12, [x0]
    ldrh w13, [x6]
    ldrh w14, [x7]
    add w12, w12, w11
    add w13, w13, w10
    add w14, w14, w9
    strh w12, [x0], #2
    strh w13, [x6], #2
    strh w14, [x7], #2
    subs w4, w4, #1
    b.ne 10b
11:
    ret

.p2align 4
.globl SYM(pqf_scabbard_fold)
/* x0=out, x1=2*N product, w2=N (64/128/256), x^N=-1. */
SYM(pqf_scabbard_fold):
    mov w2, w2
    add x3, x1, x2, lsl #1
12:
    ldr q0, [x1], #16
    ldr q1, [x3], #16
    sub v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    subs w2, w2, #8
    b.ne 12b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
