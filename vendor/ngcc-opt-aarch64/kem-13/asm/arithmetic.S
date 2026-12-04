/* Natural-order Montgomery arithmetic, exact signed 16-bit intermediates.
 * All SIMD registers used here are caller-saved. No SVE or SM3 ISA needed. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
/* v30 = q, v31 = qinv; scratch v24-v27. */
.macro mont dst, a, b
    smull v24.4s, \a\().4h, \b\().4h
    smull2 v25.4s, \a\().8h, \b\().8h
    mul v26.8h, \a\().8h, \b\().8h
    mul v26.8h, v26.8h, v31.8h
    smlsl v24.4s, v26.4h, v30.4h
    smlsl2 v25.4s, v26.8h, v30.8h
    shrn \dst\().4h, v24.4s, #16
    shrn2 \dst\().8h, v25.4s, #16
.endm
/* Bounded twiddles/constants cannot saturate SQDMULH. The two products have
 * identical low 16 bits, so SHSUB of their doubled highs is exact. */
.macro mont_const dst, a, b
    sqdmulh v24.8h, \a\().8h, \b\().8h
    mul v26.8h, \a\().8h, \b\().8h
    mul v26.8h, v26.8h, v31.8h
    sqdmulh v25.8h, v26.8h, v30.8h
    shsub \dst\().8h, v24.8h, v25.8h
.endm
/* v29 = Barrett reciprocal. Rounding exactly matches (v*a+2^25)>>26. */
.macro barrett dst, a
    smull v24.4s, \a\().4h, v29.4h
    smull2 v25.4s, \a\().8h, v29.8h
    srshr v24.4s, v24.4s, #26
    srshr v25.4s, v25.4s, #26
    xtn v26.4h, v24.4s
    xtn2 v26.8h, v25.4s
    mov \dst\().16b, \a\().16b
    mls \dst\().8h, v26.8h, v30.8h
.endm

.globl SYM(pqf_ntt)
SYM(pqf_ntt):
    mov w17, #0
    b Lntt_start
.globl SYM(pqf_dkem512_ntt)
SYM(pqf_dkem512_ntt):
    mov w17, #1
    mov w16, #8737
    dup v29.8h, w16
Lntt_start:
    dup v30.8h, w3
    dup v31.8h, w4
    add x6, x1, #2
    add x8, x0, x2, lsl #1
    mov x5, x2
1:
    mov x7, x0
    cmp x5, #16
    b.lo 30f
2:
    ldrsh w11, [x6], #2
    dup v28.8h, w11
    add x9, x7, x5
    mov x10, x9
    cmp x5, #16
    b.lo 4f
3:
    ldr q0, [x7]
    ldr q1, [x9]
    mont_const v2, v1, v28
    sub v1.8h, v0.8h, v2.8h
    add v0.8h, v0.8h, v2.8h
    str q0, [x7], #16
    str q1, [x9], #16
    cmp x7, x10
    b.lo 3b
    b 6f
4:
    ldrsh w12, [x7]
    ldrsh w13, [x9]
    mul w14, w13, w11
    mul w15, w14, w4
    sxth w15, w15
    msub w14, w15, w3, w14
    asr w14, w14, #16
    sub w13, w12, w14
    add w12, w12, w14
    strh w12, [x7], #2
    strh w13, [x9], #2
    cmp x7, x10
    b.lo 4b
6:
    mov x7, x9
    cmp x7, x8
    b.lo 2b
    /* x5 is the half-group span in bytes: len=64 and len=8. */
    cbz w17, Lntt_next
    cmp x5, #128
    b.eq Lntt_reduce
    cmp x5, #16
    b.ne Lntt_next
Lntt_reduce:
    mov x7, x0
Lntt_reduce_loop:
    ldr q0, [x7]
    barrett v0, v0
    str q0, [x7], #16
    cmp x7, x8
    b.lo Lntt_reduce_loop
Lntt_next:
    lsr x5, x5, #1
    cmp x5, #4
    b.hs 1b
    ret

/* Bottom stages batch several independent groups, preserving natural order. */
30:
    cmp x5, #4
    b.eq 32f
31:
    ld2 {v0.2d, v1.2d}, [x7]
    ldr s28, [x6], #4
    dup v27.8h, v28.h[0]
    dup v28.8h, v28.h[1]
    zip1 v28.2d, v27.2d, v28.2d
    mont_const v2, v1, v28
    sub v1.8h, v0.8h, v2.8h
    add v0.8h, v0.8h, v2.8h
    st2 {v0.2d, v1.2d}, [x7], #32
    cmp x7, x8
    b.lo 31b
    lsr x5, x5, #1
    b 1b
32:
    ld2 {v0.4s, v1.4s}, [x7]
    ldr d28, [x6], #8
    zip1 v28.8h, v28.8h, v28.8h
    mont_const v2, v1, v28
    sub v1.8h, v0.8h, v2.8h
    add v0.8h, v0.8h, v2.8h
    st2 {v0.4s, v1.4s}, [x7], #32
    cmp x7, x8
    b.lo 32b
    ret

.p2align 4
.globl SYM(pqf_invntt)
SYM(pqf_invntt):
    dup v30.8h, w3
    dup v31.8h, w4
    mov w17, #20159
    cmp w3, #3329
    mov w16, #8737
    csel w17, w17, w16, eq
    dup v29.8h, w17
    dup v28.8h, w5
    add x6, x1, x2
    sub x6, x6, #2
    add x8, x0, x2, lsl #1
    mov x5, #4
7:
    mov x7, x0
    cmp x5, #16
    b.lo 33f
8:
    ldrsh w11, [x6], #-2
    dup v27.8h, w11
    add x9, x7, x5
    mov x10, x9
    cmp x5, #16
    b.lo 10f
9:
    ldr q0, [x7]
    ldr q1, [x9]
    add v2.8h, v0.8h, v1.8h
    sub v1.8h, v1.8h, v0.8h
    barrett v0, v2
    mont_const v1, v1, v27
    str q0, [x7], #16
    str q1, [x9], #16
    cmp x7, x10
    b.lo 9b
    b 11f
10:
    ldrsh w12, [x7]
    ldrsh w13, [x9]
    add w14, w12, w13
    sxth w14, w14
    mul w15, w14, w17
    mov w16, #0x2000000
    add w15, w15, w16
    asr w15, w15, #26
    msub w14, w15, w3, w14
    sub w13, w13, w12
    sxth w13, w13
    mul w13, w13, w11
    mul w15, w13, w4
    sxth w15, w15
    msub w13, w15, w3, w13
    asr w13, w13, #16
    strh w14, [x7], #2
    strh w13, [x9], #2
    cmp x7, x10
    b.lo 10b
11:
    mov x7, x9
    cmp x7, x8
    b.lo 8b
    lsl x5, x5, #1
    cmp x5, x2
    b.ls 7b
    mov x7, x0
12:
    ldr q0, [x7]
    mont_const v0, v0, v28
    str q0, [x7], #16
    cmp x7, x8
    b.lo 12b
    ret

33:
    cmp x5, #4
    b.eq 35f
34:
    ld2 {v0.2d, v1.2d}, [x7]
    ldr s27, [x6, #-2]
    sub x6, x6, #4
    rev32 v27.8h, v27.8h
    dup v3.8h, v27.h[0]
    dup v27.8h, v27.h[1]
    zip1 v27.2d, v3.2d, v27.2d
    add v2.8h, v0.8h, v1.8h
    sub v1.8h, v1.8h, v0.8h
    barrett v0, v2
    mont_const v1, v1, v27
    st2 {v0.2d, v1.2d}, [x7], #32
    cmp x7, x8
    b.lo 34b
    lsl x5, x5, #1
    b 7b
35:
    ld2 {v0.4s, v1.4s}, [x7]
    ldr d27, [x6, #-6]
    sub x6, x6, #8
    rev64 v27.8h, v27.8h
    zip1 v27.8h, v27.8h, v27.8h
    add v2.8h, v0.8h, v1.8h
    sub v1.8h, v1.8h, v0.8h
    barrett v0, v2
    mont_const v1, v1, v27
    st2 {v0.4s, v1.4s}, [x7], #32
    cmp x7, x8
    b.lo 35b
    lsl x5, x5, #1
    b 7b

.p2align 4
.globl SYM(pqf_reduce)
SYM(pqf_reduce):
    dup v30.8h, w2
    dup v29.8h, w3
13:
    ldr q0, [x0]
    barrett v0, v0
    str q0, [x0], #16
    subs w1, w1, #8
    b.ne 13b
    ret

.p2align 4
.globl SYM(pqf_tomont)
SYM(pqf_tomont):
    dup v30.8h, w2
    dup v31.8h, w3
    dup v28.8h, w4
14:
    ldr q0, [x0]
    mont_const v0, v0, v28
    str q0, [x0], #16
    subs w1, w1, #8
    b.ne 14b
    ret

.p2align 4
.globl SYM(pqf_add)
SYM(pqf_add):
15:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    add v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    subs w3, w3, #8
    b.ne 15b
    ret

.p2align 4
.globl SYM(pqf_sub)
SYM(pqf_sub):
16:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    sub v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    subs w3, w3, #8
    b.ne 16b
    ret

.p2align 4
.globl SYM(pqf_basemul)
SYM(pqf_basemul):
    dup v30.8h, w5
    dup v31.8h, w6
17:
    ld2 {v0.8h, v1.8h}, [x1], #32
    ld2 {v2.8h, v3.8h}, [x2], #32
    ldr d28, [x3], #8
    neg v27.8h, v28.8h
    zip1 v28.8h, v28.8h, v27.8h
    mont v4, v1, v3
    mont_const v4, v4, v28
    mont v5, v0, v2
    add v4.8h, v4.8h, v5.8h
    mont v5, v0, v3
    mont v6, v1, v2
    add v5.8h, v5.8h, v6.8h
    st2 {v4.8h, v5.8h}, [x0], #32
    subs w4, w4, #16
    b.ne 17b
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
