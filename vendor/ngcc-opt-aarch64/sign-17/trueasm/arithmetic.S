#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4

/* Signed product, UNSIGNED low-word correction. Q is positive.
 * UMLSL is essential: signed donor correction differs by Q when t>>31=1.
 * The high-word extraction is exact because the low word cancels to zero. */
.macro mont4
    smull v20.2d, v1.2s, v16.2s
    smull2 v21.2d, v1.4s, v16.4s
    mul v22.4s, v1.4s, v16.4s
    mul v22.4s, v22.4s, v18.4s
    umlsl v20.2d, v22.2s, v17.2s
    umlsl2 v21.2d, v22.4s, v17.4s
    uzp2 v23.4s, v20.4s, v21.4s
.endm

/* Exact source reduce32, including 32-bit wrap under -fwrapv.
 * v19 holds 2^25; scratch v24. No reduction is elided. */
.macro reduce4 a
    add v24.4s, \a\().4s, v19.4s
    sshr v24.4s, v24.4s, #26
    mls \a\().4s, v24.4s, v17.4s
.endm

/* (a, first_zeta, N, len, Q, QINV, inverse).
 * Forward zetas advance; inverse zetas descend and are negated. */
.globl SYM(pqf_ops_stage)
SYM(pqf_ops_stage):
    dup v17.4s, w4
    dup v18.4s, w5
    mov w12, #0x2000000
    dup v19.4s, w12
    cmp x3, #2
    b.ls Lsmall_stage
    mov x7, #0
Lgroup:
    ldr w8, [x1]
    cbnz w6, Linverse_zeta
    add x1, x1, #4
    b Lzeta_ready
Linverse_zeta:
    sub x1, x1, #4
    neg w8, w8
Lzeta_ready:
    dup v16.4s, w8
    add x9, x0, x7, lsl #2
    add x10, x9, x3, lsl #2
    mov x11, x3
    cmp x11, #4
    b.lo Lscalar
    cbnz w6, Linverse4
Lforward4:
    ldr q0, [x9]
    ldr q1, [x10]
    mont4
    add v2.4s, v0.4s, v23.4s
    sub v3.4s, v0.4s, v23.4s
    reduce4 v2
    reduce4 v3
    str q2, [x9], #16
    str q3, [x10], #16
    subs x11, x11, #4
    b.ne Lforward4
    b Lnext_group
Linverse4:
    ldr q0, [x9]
    ldr q1, [x10]
    add v2.4s, v0.4s, v1.4s
    sub v1.4s, v0.4s, v1.4s
    reduce4 v2
    mont4
    str q2, [x9], #16
    str q23, [x10], #16
    subs x11, x11, #4
    b.ne Linverse4
    b Lnext_group
Lscalar:
    ldr w12, [x9]
    ldr w13, [x10]
    cbz w6, Lscalar_forward
    add w14, w12, w13
    sub w13, w12, w13
    smull x15, w13, w8
    mul w16, w15, w5
    umsubl x15, w16, w4, x15
    asr x15, x15, #32
    mov w16, #0x2000000
    add w16, w14, w16
    asr w16, w16, #26
    msub w14, w16, w4, w14
    str w14, [x9], #4
    str w15, [x10], #4
    b Lscalar_next
Lscalar_forward:
    smull x15, w13, w8
    mul w16, w15, w5
    umsubl x15, w16, w4, x15
    asr x15, x15, #32
    add w14, w12, w15
    sub w13, w12, w15
    mov w16, #0x2000000
    add w12, w14, w16
    asr w12, w12, #26
    msub w14, w12, w4, w14
    add w12, w13, w16
    asr w12, w12, #26
    msub w13, w12, w4, w13
    str w14, [x9], #4
    str w13, [x10], #4
Lscalar_next:
    subs x11, x11, #1
    b.ne Lscalar
Lnext_group:
    add x7, x7, x3, lsl #1
    cmp x7, x2
    b.lo Lgroup
    ret

/* The last two forward / first two inverse layers batch independent
 * butterflies. All lane zetas retain the submission's exact order. */
Lsmall_stage:
    cmp x3, #1
    b.eq Lsmall1
Lsmall2:
    cbnz w6, Lsmall2_inverse_zeta
    ldr d16, [x1], #8
    b Lsmall2_zeta
Lsmall2_inverse_zeta:
    sub x12, x1, #4
    ldr d16, [x12]
    sub x1, x1, #8
    rev64 v16.2s, v16.2s
    neg v16.2s, v16.2s
Lsmall2_zeta:
    zip1 v16.4s, v16.4s, v16.4s
    ldp q2, q3, [x0]
    uzp1 v0.2d, v2.2d, v3.2d
    uzp2 v1.2d, v2.2d, v3.2d
    cbnz w6, Lsmall2_inverse
    mont4
    add v2.4s, v0.4s, v23.4s
    sub v3.4s, v0.4s, v23.4s
    reduce4 v2
    reduce4 v3
    b Lsmall2_store
Lsmall2_inverse:
    add v2.4s, v0.4s, v1.4s
    sub v1.4s, v0.4s, v1.4s
    reduce4 v2
    mont4
    mov v3.16b, v23.16b
Lsmall2_store:
    zip1 v0.2d, v2.2d, v3.2d
    zip2 v1.2d, v2.2d, v3.2d
    stp q0, q1, [x0], #32
    subs x2, x2, #8
    b.ne Lsmall2
    ret
Lsmall1:
    cbnz w6, Lsmall1_inverse_zeta
    ldr q16, [x1], #16
    b Lsmall1_zeta
Lsmall1_inverse_zeta:
    sub x12, x1, #12
    ldr q16, [x12]
    sub x1, x1, #16
    rev64 v16.4s, v16.4s
    ext v16.16b, v16.16b, v16.16b, #8
    neg v16.4s, v16.4s
Lsmall1_zeta:
    ld2 {v0.4s, v1.4s}, [x0]
    cbnz w6, Lsmall1_inverse
    mont4
    add v2.4s, v0.4s, v23.4s
    sub v3.4s, v0.4s, v23.4s
    reduce4 v2
    reduce4 v3
    b Lsmall1_store
Lsmall1_inverse:
    add v2.4s, v0.4s, v1.4s
    sub v1.4s, v0.4s, v1.4s
    reduce4 v2
    mont4
    mov v3.16b, v23.16b
Lsmall1_store:
    st2 {v2.4s, v3.4s}, [x0], #32
    subs x2, x2, #8
    b.ne Lsmall1
    ret

/* (out, a, b, N, Q, QINV). Exact full-buffer aliases are supported. */
.p2align 4
.globl SYM(pqf_ops_pointwise)
SYM(pqf_ops_pointwise):
    dup v17.4s, w4
    dup v18.4s, w5
Lpointwise:
    ldr q1, [x1], #16
    ldr q16, [x2], #16
    mont4
    str q23, [x0], #16
    subs x3, x3, #4
    b.ne Lpointwise
    ret

/* (a, N, factor, Q, QINV). The bridge passes the literal target factor. */
.p2align 4
.globl SYM(pqf_ops_scale)
SYM(pqf_ops_scale):
    dup v16.4s, w2
    dup v17.4s, w3
    dup v18.4s, w4
Lscale:
    ldr q1, [x0]
    mont4
    str q23, [x0], #16
    subs x1, x1, #4
    b.ne Lscale
    ret

/* (a,N,Q): source reduction and conditional add, without canonicalization. */
.p2align 4
.globl SYM(pqf_ops_reduce)
SYM(pqf_ops_reduce):
    dup v17.4s, w2
    mov w3, #0x2000000
    dup v19.4s, w3
Lreduce:
    ldr q0, [x0]
    reduce4 v0
    str q0, [x0], #16
    subs x1, x1, #4
    b.ne Lreduce
    ret
.p2align 4
.globl SYM(pqf_ops_caddq)
SYM(pqf_ops_caddq):
    dup v17.4s, w2
Lcaddq:
    ldr q0, [x0]
    sshr v1.4s, v0.4s, #31
    and v1.16b, v1.16b, v17.16b
    add v0.4s, v0.4s, v1.4s
    str q0, [x0], #16
    subs x1, x1, #4
    b.ne Lcaddq
    ret
.macro binary op
1:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    \op v0.4s, v0.4s, v1.4s
    str q0, [x0], #16
    subs x3, x3, #4
    b.ne 1b
    ret
.endm
.p2align 4
.globl SYM(pqf_ops_add)
SYM(pqf_ops_add):
    binary add
.p2align 4
.globl SYM(pqf_ops_sub)
SYM(pqf_ops_sub):
    binary sub
.p2align 4
.globl SYM(pqf_ops_shiftl)
SYM(pqf_ops_shiftl):
Lshift:
    ldr q0, [x0]
    shl v0.4s, v0.4s, #13
    str q0, [x0], #16
    subs x1, x1, #4
    b.ne Lshift
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
