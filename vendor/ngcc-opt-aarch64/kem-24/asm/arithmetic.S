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

/* Fused Toom-Cook pointwise accumulation:
 *   acc[9][2m-1] += sum over nine independent (a[9][m], b[9][m]) products.
 * Nine accumulator rows are interleaved per i so a row's store has drained
 * before the same row is reloaded; the previous product-then-add path paid a
 * store-to-load forwarding stall on every 2-byte shift. */
.macro pointacc name, m
.p2align 4
.globl \name
\name:
    sub sp, sp, #160
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    str x27, [sp, #64]
    stp x28, x29, [sp, #72]
    stp d8, d9, [sp, #88]
    stp d10, d11, [sp, #104]
    stp d12, d13, [sp, #120]
    stp d14, d15, [sp, #136]
    mov x19, x0
    add x20, x0, #(4*\m-2)
    add x21, x0, #(8*\m-4)
    add x22, x0, #(12*\m-6)
    add x23, x0, #(16*\m-8)
    add x24, x0, #(20*\m-10)
    add x25, x0, #(24*\m-12)
    add x26, x0, #(28*\m-14)
    add x27, x0, #(32*\m-16)
    mov x9, x1
    add x10, x1, #(2*\m)
    add x11, x1, #(4*\m)
    add x12, x1, #(6*\m)
    add x13, x1, #(8*\m)
    add x14, x1, #(10*\m)
    add x15, x1, #(12*\m)
    add x16, x1, #(14*\m)
    add x17, x1, #(16*\m)
    add x29, x1, #(2*\m)
    mov x0, x2
    add x1, x2, #(2*\m)
    add x3, x2, #(4*\m)
    add x4, x2, #(6*\m)
    add x5, x2, #(8*\m)
    add x6, x2, #(10*\m)
    add x7, x2, #(12*\m)
    add x8, x2, #(14*\m)
    mov x2, x8
    add x8, x2, #(2*\m)
    mov x28, #0
1:
    ld1r {v8.8h}, [x9], #2
    ld1r {v9.8h}, [x10], #2
    ld1r {v10.8h}, [x11], #2
    ld1r {v2.8h}, [x12], #2
    ld1r {v3.8h}, [x13], #2
    ld1r {v4.8h}, [x14], #2
    ld1r {v5.8h}, [x15], #2
    ld1r {v6.8h}, [x16], #2
    ld1r {v7.8h}, [x17], #2
    .set jb, 0
    .rept (\m / 8)
    ldr q16, [x0, #(16*jb)]
    ldr q17, [x1, #(16*jb)]
    ldr q18, [x3, #(16*jb)]
    ldr q19, [x4, #(16*jb)]
    ldr q20, [x5, #(16*jb)]
    ldr q21, [x6, #(16*jb)]
    ldr q22, [x7, #(16*jb)]
    ldr q23, [x2, #(16*jb)]
    ldr q24, [x8, #(16*jb)]
    ldr q25, [x19, x28]
    ldr q26, [x20, x28]
    ldr q27, [x21, x28]
    ldr q28, [x22, x28]
    ldr q29, [x23, x28]
    ldr q30, [x24, x28]
    ldr q31, [x25, x28]
    ldr q0, [x26, x28]
    ldr q1, [x27, x28]
    mla v25.8h, v16.8h, v8.8h
    mla v26.8h, v17.8h, v9.8h
    mla v27.8h, v18.8h, v10.8h
    mla v28.8h, v19.8h, v2.8h
    mla v29.8h, v20.8h, v3.8h
    mla v30.8h, v21.8h, v4.8h
    mla v31.8h, v22.8h, v5.8h
    mla v0.8h, v23.8h, v6.8h
    mla v1.8h, v24.8h, v7.8h
    str q25, [x19, x28]
    str q26, [x20, x28]
    str q27, [x21, x28]
    str q28, [x22, x28]
    str q29, [x23, x28]
    str q30, [x24, x28]
    str q31, [x25, x28]
    str q0, [x26, x28]
    str q1, [x27, x28]
    add x28, x28, #16
    .set jb, jb+1
    .endr
    sub x28, x28, #(16*(\m/8)-2)
    cmp x9, x29
    b.ne 1b
    ldp d8, d9, [sp, #88]
    ldp d10, d11, [sp, #104]
    ldp d12, d13, [sp, #120]
    ldp d14, d15, [sp, #136]
    ldr x27, [sp, #64]
    ldp x28, x29, [sp, #72]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp, #0]
    add sp, sp, #160
    ret
.endm
pointacc SYM(pqf_scabbard_pointacc16), 16
pointacc SYM(pqf_scabbard_pointacc32), 32
pointacc SYM(pqf_scabbard_pointacc64), 64

/* Single-row convolution with the product held in registers: eight output
 * vectors slide over the input, so only one store per output vector and one
 * padding copy of b are needed.  x0=out (2m-1 halfwords, accumulated),
 * x1=a (m), x2=b (m). */
.macro roll_i s, m
    ld1r {v10.8h}, [x1], #2
    .if \s == 0
        mov v11.16b, v1.16b
        mla v16.8h, v11.8h, v10.8h
        mov v11.16b, v2.16b
        mla v17.8h, v11.8h, v10.8h
        mov v11.16b, v3.16b
        mla v18.8h, v11.8h, v10.8h
        mov v11.16b, v4.16b
        mla v19.8h, v11.8h, v10.8h
        .if \m >= 32
        mov v11.16b, v5.16b
        mla v20.8h, v11.8h, v10.8h
        .endif
        .if \m >= 64
        mov v11.16b, v6.16b
        mla v21.8h, v11.8h, v10.8h
        mov v11.16b, v7.16b
        mla v22.8h, v11.8h, v10.8h
        mov v11.16b, v8.16b
        mla v23.8h, v11.8h, v10.8h
        mov v11.16b, v9.16b
        mla v24.8h, v11.8h, v10.8h
        .endif
    .else
        ext v11.16b, v0.16b, v1.16b, #(2*(8-\s))
        mla v16.8h, v11.8h, v10.8h
        ext v11.16b, v1.16b, v2.16b, #(2*(8-\s))
        mla v17.8h, v11.8h, v10.8h
        ext v11.16b, v2.16b, v3.16b, #(2*(8-\s))
        mla v18.8h, v11.8h, v10.8h
        ext v11.16b, v3.16b, v4.16b, #(2*(8-\s))
        mla v19.8h, v11.8h, v10.8h
        .if \m >= 32
        ext v11.16b, v4.16b, v5.16b, #(2*(8-\s))
        mla v20.8h, v11.8h, v10.8h
        .endif
        .if \m >= 64
        ext v11.16b, v5.16b, v6.16b, #(2*(8-\s))
        mla v21.8h, v11.8h, v10.8h
        ext v11.16b, v6.16b, v7.16b, #(2*(8-\s))
        mla v22.8h, v11.8h, v10.8h
        ext v11.16b, v7.16b, v8.16b, #(2*(8-\s))
        mla v23.8h, v11.8h, v10.8h
        ext v11.16b, v8.16b, v9.16b, #(2*(8-\s))
        mla v24.8h, v11.8h, v10.8h
        .endif
    .endif
.endm

.macro rollrow name, m
.p2align 4
.globl \name
\name:
    sub sp, sp, #256
    stp d8, d9, [sp, #160]
    stp d10, d11, [sp, #176]
    stp d12, d13, [sp, #192]
    stp d14, d15, [sp, #208]
    /* b padded with eight leading and trailing zero halfwords */
    movi v11.8h, #0
    str q11, [sp]
    mov x3, x2
    mov x4, sp
    add x4, x4, #16
    .set cpy, 0
    .rept (\m/8)
    ldr q11, [x3], #16
    str q11, [x4], #16
    .set cpy, cpy+1
    .endr
    movi v11.8h, #0
    str q11, [x4]
    ldr q0, [sp, #0]
    ldr q1, [sp, #16]
    ldr q2, [sp, #32]
    ldr q3, [sp, #48]
    .if \m >= 32
    ldr q4, [sp, #64]
    ldr q5, [sp, #80]
    .endif
    .if \m >= 64
    ldr q6, [sp, #96]
    ldr q7, [sp, #112]
    ldr q8, [sp, #128]
    ldr q9, [sp, #144]
    .endif
    movi v16.8h, #0
    movi v17.8h, #0
    movi v18.8h, #0
    movi v19.8h, #0
    .if \m >= 32
    movi v20.8h, #0
    .endif
    .if \m >= 64
    movi v21.8h, #0
    movi v22.8h, #0
    movi v23.8h, #0
    movi v24.8h, #0
    .endif
    mov w5, #(\m/8)
1:
    roll_i 0, \m
    roll_i 1, \m
    roll_i 2, \m
    roll_i 3, \m
    roll_i 4, \m
    roll_i 5, \m
    roll_i 6, \m
    roll_i 7, \m
    ldr q11, [x0]
    add v16.8h, v16.8h, v11.8h
    str q16, [x0], #16
    mov v16.16b, v17.16b
    mov v17.16b, v18.16b
    mov v18.16b, v19.16b
    .if \m >= 32
    mov v19.16b, v20.16b
    .endif
    .if \m >= 64
    mov v20.16b, v21.16b
    mov v21.16b, v22.16b
    mov v22.16b, v23.16b
    mov v23.16b, v24.16b
    .endif
    .if \m >= 64
    movi v24.8h, #0
    .else
    movi v20.8h, #0
    .endif
    subs w5, w5, #1
    b.ne 1b
    /* Drain the remaining output vectors (G = m/8 groups). */
    ldr q11, [x0]
    add v16.8h, v16.8h, v11.8h
    str q16, [x0], #16
    ldr q11, [x0]
    add v17.8h, v17.8h, v11.8h
    str q17, [x0], #16
    .if \m == 32
    ldr q11, [x0]
    add v18.8h, v18.8h, v11.8h
    str q18, [x0], #16
    str q19, [sp, #224]
    .else
    ldr q11, [x0]
    add v18.8h, v18.8h, v11.8h
    str q18, [x0], #16
    ldr q11, [x0]
    add v19.8h, v19.8h, v11.8h
    str q19, [x0], #16
    ldr q11, [x0]
    add v20.8h, v20.8h, v11.8h
    str q20, [x0], #16
    ldr q11, [x0]
    add v21.8h, v21.8h, v11.8h
    str q21, [x0], #16
    ldr q11, [x0]
    add v22.8h, v22.8h, v11.8h
    str q22, [x0], #16
    str q23, [sp, #224]
    .endif
    /* Final group holds only 2m-1 halfwords; keep the last lane out. */
    .set lane, 0
    .rept 7
    ldrh w6, [sp, #(224 + 2*lane)]
    ldrh w7, [x0, #(2*lane)]
    add w6, w6, w7
    strh w6, [x0, #(2*lane)]
    .set lane, lane+1
    .endr
    ldp d8, d9, [sp, #160]
    ldp d10, d11, [sp, #176]
    ldp d12, d13, [sp, #192]
    ldp d14, d15, [sp, #208]
    add sp, sp, #256
    ret
.endm
rollrow SYM(pqf_scabbard_rollrow32), 32
rollrow SYM(pqf_scabbard_rollrow64), 64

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
