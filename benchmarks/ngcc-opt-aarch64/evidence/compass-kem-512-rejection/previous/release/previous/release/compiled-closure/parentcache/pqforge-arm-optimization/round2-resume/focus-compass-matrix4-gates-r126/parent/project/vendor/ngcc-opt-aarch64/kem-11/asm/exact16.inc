/* Included by arithmetic.S. Only caller-saved vectors are used.
 * For bounded b: SQDMULH(a,b)-SQDMULH(s16(a*b*qinv),q) is even.
 * SHSUB gives the exact signed Montgomery quotient, not a rounded residue.
 * b must not be -32768; all submission twiddles/scales satisfy this.
 */
.macro mont16 dst, a, b, bqi
    mul v30.8h, \a\().8h, \bqi\().8h
    sqdmulh \dst\().8h, \a\().8h, \b\().8h
    sqdmulh v30.8h, v30.8h, v24.8h
    shsub \dst\().8h, \dst\().8h, v30.8h
.endm

/* Full-domain product: no saturating multiply, including INT16_MIN squared. */
.macro mont16_full dst, a, b
    mul v30.8h, \a\().8h, \b\().8h
    mul v30.8h, v30.8h, v25.8h
    smull v16.4s, \a\().4h, \b\().4h
    smull2 v17.4s, \a\().8h, \b\().8h
    smlsl v16.4s, v30.4h, v24.4h
    smlsl2 v17.4s, v30.8h, v24.8h
    shrn \dst\().4h, v16.4s, #16
    shrn2 \dst\().8h, v17.4s, #16
.endm

/* v26 contains the int16 reciprocal, v27 the int32 rounding constant.
 * Input/output .8h arithmetic deliberately reproduces every int16 narrowing.
 */
.macro barrett16 dst
    smull v16.4s, \dst\().4h, v26.4h
    smull2 v17.4s, \dst\().8h, v26.8h
    add v16.4s, v16.4s, v27.4s
    add v17.4s, v17.4s, v27.4s
    sshr v16.4s, v16.4s, #26
    sshr v17.4s, v17.4s, #26
    xtn v16.4h, v16.4s
    xtn2 v16.8h, v17.4s
    mls \dst\().8h, v16.8h, v24.8h
.endm

.macro butterfly16 lo, hi, tmp, largeq, inverse
    .if \inverse
        sub \tmp\().8h, \hi\().8h, \lo\().8h
        add \lo\().8h, \lo\().8h, \hi\().8h
        barrett16 \lo
        .if \largeq
            barrett16 \tmp
        .endif
        mont16 \hi, \tmp, v28, v29
    .else
        mont16 \tmp, \hi, v28, v29
        sub \hi\().8h, \lo\().8h, \tmp\().8h
        add \lo\().8h, \lo\().8h, \tmp\().8h
        .if \largeq
            barrett16 \lo
            barrett16 \hi
        .endif
    .endif
.endm

/* Four branch-free kernels, instantiated for public q/direction at entry.
 * Same seven/eight stages and same untouched table traversal as reference.
 */
.macro ntt16_kernel tag, largeq, inverse
.L\tag:
    dup v24.8h, w3
    dup v25.8h, w4
    dup v26.8h, w5
    mov w8, #0x2000000
    dup v27.4s, w8
    .if \inverse
        sub w13, w2, #2
        add x1, x1, x13
        mov w9, #2
        dup v22.8h, w7
        mul v23.8h, v22.8h, v25.8h
    .else
        add x1, x1, #2
        lsr w9, w2, #1
    .endif
.L\tag\()_stage:
    cmp w9, #2
    b.eq .L\tag\()_two
    mov w10, #0
.L\tag\()_group:
    ldrsh w13, [x1]
    .if \inverse
        sub x1, x1, #2
    .else
        add x1, x1, #2
    .endif
    dup v28.8h, w13
    mul v29.8h, v28.8h, v25.8h
    add x11, x0, x10, lsl #1
    add x12, x11, x9, lsl #1
    mov w14, w9
    cmp w9, #4
    b.eq .L\tag\()_four
    .if \inverse
        lsr w15, w2, #1
        cmp w9, w15
        b.eq .L\tag\()_last
    .endif
.L\tag\()_wide:
    ldr q0, [x11]
    ldr q1, [x12]
    butterfly16 v0, v1, v2, \largeq, \inverse
    str q0, [x11], #16
    str q1, [x12], #16
    subs w14, w14, #8
    b.ne .L\tag\()_wide
    b .L\tag\()_nextgroup
.L\tag\()_four:
    ldr d0, [x11]
    ldr d1, [x12]
    butterfly16 v0, v1, v2, \largeq, \inverse
    str d0, [x11]
    str d1, [x12]
.L\tag\()_nextgroup:
    add w10, w10, w9, lsl #1
    cmp w10, w2
    b.lo .L\tag\()_group
    b .L\tag\()_nextstage

/* Eight len=2 groups. LD4 grouping is inherited from the old four-group
 * experiment; the eight lanes and exact high-half reducer are this candidate.
 */
.L\tag\()_two:
    mov x11, x0
    mov w14, w2
.L\tag\()_twoloop:
    ld4 {v0.8h, v1.8h, v2.8h, v3.8h}, [x11]
    .if \inverse
        sub x15, x1, #14
        ldr q28, [x15]
        rev64 v28.8h, v28.8h
        ext v28.16b, v28.16b, v28.16b, #8
        sub x1, x1, #16
    .else
        ldr q28, [x1], #16
    .endif
    mul v29.8h, v28.8h, v25.8h
    butterfly16 v0, v2, v4, \largeq, \inverse
    butterfly16 v1, v3, v5, \largeq, \inverse
    st4 {v0.8h, v1.8h, v2.8h, v3.8h}, [x11], #64
    subs w14, w14, #32
    b.ne .L\tag\()_twoloop
.L\tag\()_nextstage:
    .if \inverse
        lsl w9, w9, #1
        b .L\tag\()_stage
    .else
        lsr w9, w9, #1
        cmp w9, #2
        b.hs .L\tag\()_stage
        ret
    .endif
    .if \inverse
/* Last stage plus f scaling, with the original int16 boundary in between.
 * Eliminates a whole N-element load/store pass, without moving a reduction.
 */
.L\tag\()_last:
        ldr q0, [x11]
        ldr q1, [x12]
        butterfly16 v0, v1, v2, \largeq, 1
        mont16 v0, v0, v22, v23
        mont16 v1, v1, v22, v23
        str q0, [x11], #16
        str q1, [x12], #16
        subs w14, w14, #8
        b.ne .L\tag\()_last
        ret
    .endif
.endm

.p2align 4
.globl SYM(pqf_compass_ntt16)
SYM(pqf_compass_ntt16):
    cmp w3, #3329
    b.ne .Lntt16_q7681
    cmp w2, #256
    b.ne SYM(pqf_compass_ntt)
    mov w8, #3327
    cmn w4, w8
    b.ne SYM(pqf_compass_ntt)
    mov w8, #20159
    cmp w5, w8
    b.ne SYM(pqf_compass_ntt)
    cbz w6, .Lntt16_3329_f
    cmp w7, #1441
    b.ne SYM(pqf_compass_ntt)
    b .Lntt16_3329_i
.Lntt16_q7681:
    mov w8, #7681
    cmp w3, w8
    b.ne SYM(pqf_compass_ntt)
    cmp w2, #512
    b.ne SYM(pqf_compass_ntt)
    mov w8, #7679
    cmn w4, w8
    b.ne SYM(pqf_compass_ntt)
    mov w8, #8737
    cmp w5, w8
    b.ne SYM(pqf_compass_ntt)
    cbz w6, .Lntt16_7681_f
    cmp w7, #1912
    b.ne SYM(pqf_compass_ntt)
    b .Lntt16_7681_i

ntt16_kernel ntt16_3329_f, 0, 0
ntt16_kernel ntt16_3329_i, 0, 1
ntt16_kernel ntt16_7681_f, 1, 0
ntt16_kernel ntt16_7681_i, 1, 1

.p2align 4
.globl SYM(pqf_compass_basemul16)
SYM(pqf_compass_basemul16):
    tst w4, #15
    b.ne SYM(pqf_compass_basemul)
/* Exact aliases keep the block-local load-before-store contract. Partial
 * overlaps use the predecessor, whose eight-coefficient scheduling matters.
 */
    uxtw x9, w4
    lsl x9, x9, #1
    cmp x0, x1
    b.eq .Lbase16_alias_b
    sub x8, x0, x1
    cmp x8, x9
    b.lo SYM(pqf_compass_basemul)
    sub x8, x1, x0
    cmp x8, x9
    b.lo SYM(pqf_compass_basemul)
.Lbase16_alias_b:
    cmp x0, x2
    b.eq .Lbase16_ready
    sub x8, x0, x2
    cmp x8, x9
    b.lo SYM(pqf_compass_basemul)
    sub x8, x2, x0
    cmp x8, x9
    b.lo SYM(pqf_compass_basemul)
.Lbase16_ready:
    dup v24.8h, w5
    dup v25.8h, w6
.Lbase16:
    ld2 {v0.8h, v1.8h}, [x1], #32
    ld2 {v2.8h, v3.8h}, [x2], #32
    ldr d28, [x3], #8
    neg v29.8h, v28.8h
    zip1 v28.8h, v28.8h, v29.8h
    mul v29.8h, v28.8h, v25.8h
    mont16_full v4, v1, v3
    mont16 v4, v4, v28, v29
    mont16_full v5, v0, v2
    add v4.8h, v4.8h, v5.8h
    mont16_full v5, v0, v3
    mont16_full v6, v1, v2
    add v5.8h, v5.8h, v6.8h
    st2 {v4.8h, v5.8h}, [x0], #32
    subs w4, w4, #16
    b.ne .Lbase16
    ret

.p2align 4
.globl SYM(pqf_compass_poly16)
SYM(pqf_compass_poly16):
    tst w1, #7
    b.ne SYM(pqf_compass_poly)
    cbz w6, .Lpoly16_ready
    sxth w8, w5
    cmp w8, w5
    b.ne SYM(pqf_compass_poly)
    mov w9, #0x8000
    cmn w8, w9
    b.eq SYM(pqf_compass_poly)
.Lpoly16_ready:
    dup v24.8h, w2
    dup v25.8h, w3
    cbnz w6, .Lpoly16_mont
    dup v26.8h, w4
    mov w8, #0x2000000
    dup v27.4s, w8
.Lpoly16_reduce:
    ldr q0, [x0]
    barrett16 v0
    str q0, [x0], #16
    subs w1, w1, #8
    b.ne .Lpoly16_reduce
    ret
.Lpoly16_mont:
    dup v28.8h, w5
    mul v29.8h, v28.8h, v25.8h
.Lpoly16_montloop:
    ldr q0, [x0]
    mont16 v0, v0, v28, v29
    str q0, [x0], #16
    subs w1, w1, #8
    b.ne .Lpoly16_montloop
    ret
