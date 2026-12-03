/* Generated fixed-layout NEON core; no SVE or streaming mode. */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text
.p2align 4
.globl FN(pqf_mofang_dm)
FN(pqf_mofang_dm):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    sub sp, sp, #160
    mov x6, x2
    ldr d0, [x0, #0]
    ldr d1, [x0, #8]
    ldr d2, [x0, #16]
    ldr d3, [x0, #24]
    ldr d4, [x0, #32]
    ldr d5, [x0, #40]
    ldr d6, [x0, #48]
    ldr d7, [x0, #56]
    ldr d8, [x0, #64]
    ldr d9, [x1, #0]
    ldr d18, [x1, #72]
    ldr d10, [x1, #8]
    ldr d19, [x1, #80]
    ldr d11, [x1, #16]
    ldr d20, [x1, #88]
    ldr d12, [x1, #24]
    ldr d21, [x1, #96]
    ldr d13, [x1, #32]
    ldr d22, [x1, #104]
    ldr d14, [x1, #40]
    ldr d23, [x1, #112]
    ldr d15, [x1, #48]
    ldr d24, [x1, #120]
    ldr d16, [x1, #56]
    ldr d25, [x1, #128]
    ldr d17, [x1, #64]
    ldr d26, [x1, #136]
    eor v0.16b, v0.16b, v9.16b
    eor v0.16b, v0.16b, v18.16b
    eor v1.16b, v1.16b, v10.16b
    eor v1.16b, v1.16b, v19.16b
    eor v2.16b, v2.16b, v11.16b
    eor v2.16b, v2.16b, v20.16b
    eor v3.16b, v3.16b, v12.16b
    eor v3.16b, v3.16b, v21.16b
    eor v4.16b, v4.16b, v13.16b
    eor v4.16b, v4.16b, v22.16b
    eor v5.16b, v5.16b, v14.16b
    eor v5.16b, v5.16b, v23.16b
    eor v6.16b, v6.16b, v15.16b
    eor v6.16b, v6.16b, v24.16b
    eor v7.16b, v7.16b, v16.16b
    eor v7.16b, v7.16b, v25.16b
    eor v8.16b, v8.16b, v17.16b
    eor v8.16b, v8.16b, v26.16b
    mov w7, #0
.Lmf0_round:
    and v28.16b, v10.16b, v11.16b
    eor v9.16b, v9.16b, v28.16b
    and v28.16b, v9.16b, v11.16b
    eor v10.16b, v10.16b, v28.16b
    orr v28.16b, v9.16b, v10.16b
    eor v11.16b, v11.16b, v28.16b
    str q9, [sp, #0]
    str q13, [sp, #16]
    str q17, [sp, #32]
    str q11, [sp, #48]
    str q12, [sp, #64]
    str q16, [sp, #80]
    str q10, [sp, #96]
    str q14, [sp, #112]
    str q15, [sp, #128]
    ldr q9, [sp, #0]
    ushr v31.2d, v9.2d, #63
    sli v31.2d, v9.2d, #1
    mov v9.16b, v31.16b
    ldr q10, [sp, #16]
    ushr v31.2d, v10.2d, #59
    sli v31.2d, v10.2d, #5
    mov v10.16b, v31.16b
    ldr q11, [sp, #32]
    ushr v31.2d, v11.2d, #53
    sli v31.2d, v11.2d, #11
    mov v11.16b, v31.16b
    ldr q12, [sp, #48]
    ushr v31.2d, v12.2d, #47
    sli v31.2d, v12.2d, #17
    mov v12.16b, v31.16b
    ldr q13, [sp, #64]
    ldr q14, [sp, #80]
    ushr v31.2d, v14.2d, #33
    sli v31.2d, v14.2d, #31
    mov v14.16b, v31.16b
    ldr q15, [sp, #96]
    ushr v31.2d, v15.2d, #23
    sli v31.2d, v15.2d, #41
    mov v15.16b, v31.16b
    ldr q16, [sp, #112]
    ushr v31.2d, v16.2d, #17
    sli v31.2d, v16.2d, #47
    mov v16.16b, v31.16b
    ldr q17, [sp, #128]
    ushr v31.2d, v17.2d, #5
    sli v31.2d, v17.2d, #59
    mov v17.16b, v31.16b
    and v28.16b, v19.16b, v20.16b
    eor v18.16b, v18.16b, v28.16b
    and v28.16b, v18.16b, v20.16b
    eor v19.16b, v19.16b, v28.16b
    orr v28.16b, v18.16b, v19.16b
    eor v20.16b, v20.16b, v28.16b
    str q18, [sp, #0]
    str q24, [sp, #16]
    str q21, [sp, #32]
    str q22, [sp, #48]
    str q19, [sp, #64]
    str q25, [sp, #80]
    str q26, [sp, #96]
    str q23, [sp, #112]
    str q20, [sp, #128]
    ldr q18, [sp, #0]
    ushr v31.2d, v18.2d, #61
    sli v31.2d, v18.2d, #3
    mov v18.16b, v31.16b
    ldr q19, [sp, #16]
    ushr v31.2d, v19.2d, #57
    sli v31.2d, v19.2d, #7
    mov v19.16b, v31.16b
    ldr q20, [sp, #32]
    ushr v31.2d, v20.2d, #45
    sli v31.2d, v20.2d, #19
    mov v20.16b, v31.16b
    ldr q21, [sp, #48]
    ushr v31.2d, v21.2d, #21
    sli v31.2d, v21.2d, #43
    mov v21.16b, v31.16b
    ldr q22, [sp, #64]
    ushr v31.2d, v22.2d, #11
    sli v31.2d, v22.2d, #53
    mov v22.16b, v31.16b
    ldr q23, [sp, #80]
    ushr v31.2d, v23.2d, #3
    sli v31.2d, v23.2d, #61
    mov v23.16b, v31.16b
    ldr q24, [sp, #96]
    ldr q25, [sp, #112]
    ushr v31.2d, v25.2d, #35
    sli v31.2d, v25.2d, #29
    mov v25.16b, v31.16b
    ldr q26, [sp, #128]
    ushr v31.2d, v26.2d, #27
    sli v31.2d, v26.2d, #37
    mov v26.16b, v31.16b
    ldr x8, [x6, x7, lsl #3]
    fmov d28, x8
    eor v18.16b, v18.16b, v28.16b
    and v28.16b, v1.16b, v2.16b
    eor v0.16b, v0.16b, v28.16b
    and v28.16b, v0.16b, v2.16b
    eor v1.16b, v1.16b, v28.16b
    orr v28.16b, v0.16b, v1.16b
    eor v2.16b, v2.16b, v28.16b
    and v28.16b, v4.16b, v5.16b
    eor v3.16b, v3.16b, v28.16b
    and v28.16b, v3.16b, v5.16b
    eor v4.16b, v4.16b, v28.16b
    orr v28.16b, v3.16b, v4.16b
    eor v5.16b, v5.16b, v28.16b
    and v28.16b, v7.16b, v8.16b
    eor v6.16b, v6.16b, v28.16b
    and v28.16b, v6.16b, v8.16b
    eor v7.16b, v7.16b, v28.16b
    orr v28.16b, v6.16b, v7.16b
    eor v8.16b, v8.16b, v28.16b
    eor v28.16b, v0.16b, v3.16b
    eor v28.16b, v28.16b, v6.16b
    eor v29.16b, v1.16b, v4.16b
    eor v29.16b, v29.16b, v7.16b
    eor v30.16b, v2.16b, v5.16b
    eor v30.16b, v30.16b, v8.16b
    eor v28.16b, v28.16b, v30.16b
    eor v0.16b, v0.16b, v30.16b
    eor v1.16b, v1.16b, v28.16b
    eor v2.16b, v2.16b, v29.16b
    eor v3.16b, v3.16b, v30.16b
    eor v4.16b, v4.16b, v28.16b
    eor v5.16b, v5.16b, v29.16b
    eor v6.16b, v6.16b, v30.16b
    eor v7.16b, v7.16b, v28.16b
    eor v8.16b, v8.16b, v29.16b
    tbnz w7, #0, .Lmf0_odd
    ushr v31.2d, v1.2d, #61
    sli v31.2d, v1.2d, #3
    mov v1.16b, v31.16b
    ushr v31.2d, v2.2d, #58
    sli v31.2d, v2.2d, #6
    mov v2.16b, v31.16b
    ushr v31.2d, v3.2d, #55
    sli v31.2d, v3.2d, #9
    mov v3.16b, v31.16b
    ushr v31.2d, v4.2d, #52
    sli v31.2d, v4.2d, #12
    mov v4.16b, v31.16b
    ushr v31.2d, v5.2d, #49
    sli v31.2d, v5.2d, #15
    mov v5.16b, v31.16b
    ushr v31.2d, v6.2d, #46
    sli v31.2d, v6.2d, #18
    mov v6.16b, v31.16b
    ushr v31.2d, v7.2d, #43
    sli v31.2d, v7.2d, #21
    mov v7.16b, v31.16b
    ushr v31.2d, v8.2d, #40
    sli v31.2d, v8.2d, #24
    mov v8.16b, v31.16b
    b .Lmf0_key
.Lmf0_odd:
    ushr v31.2d, v1.2d, #40
    sli v31.2d, v1.2d, #24
    mov v1.16b, v31.16b
    ushr v31.2d, v2.2d, #16
    sli v31.2d, v2.2d, #48
    mov v2.16b, v31.16b
    ushr v31.2d, v3.2d, #56
    sli v31.2d, v3.2d, #8
    mov v3.16b, v31.16b
    ushr v31.2d, v4.2d, #32
    sli v31.2d, v4.2d, #32
    mov v4.16b, v31.16b
    ushr v31.2d, v5.2d, #8
    sli v31.2d, v5.2d, #56
    mov v5.16b, v31.16b
    ushr v31.2d, v6.2d, #48
    sli v31.2d, v6.2d, #16
    mov v6.16b, v31.16b
    ushr v31.2d, v7.2d, #24
    sli v31.2d, v7.2d, #40
    mov v7.16b, v31.16b
    ushr v31.2d, v8.2d, #57
    sli v31.2d, v8.2d, #7
    mov v8.16b, v31.16b
.Lmf0_key:
    eor v0.16b, v0.16b, v9.16b
    eor v0.16b, v0.16b, v18.16b
    eor v1.16b, v1.16b, v10.16b
    eor v1.16b, v1.16b, v19.16b
    eor v2.16b, v2.16b, v11.16b
    eor v2.16b, v2.16b, v20.16b
    eor v3.16b, v3.16b, v12.16b
    eor v3.16b, v3.16b, v21.16b
    eor v4.16b, v4.16b, v13.16b
    eor v4.16b, v4.16b, v22.16b
    eor v5.16b, v5.16b, v14.16b
    eor v5.16b, v5.16b, v23.16b
    eor v6.16b, v6.16b, v15.16b
    eor v6.16b, v6.16b, v24.16b
    eor v7.16b, v7.16b, v16.16b
    eor v7.16b, v7.16b, v25.16b
    eor v8.16b, v8.16b, v17.16b
    eor v8.16b, v8.16b, v26.16b
    add w7, w7, #1
    cmp w7, #16
    b.lt .Lmf0_round
    ldr d28, [x0, #0]
    eor v0.16b, v0.16b, v28.16b
    ldr d28, [x0, #8]
    eor v1.16b, v1.16b, v28.16b
    ldr d28, [x0, #16]
    eor v2.16b, v2.16b, v28.16b
    ldr d28, [x0, #24]
    eor v3.16b, v3.16b, v28.16b
    ldr d28, [x0, #32]
    eor v4.16b, v4.16b, v28.16b
    ldr d28, [x0, #40]
    eor v5.16b, v5.16b, v28.16b
    ldr d28, [x0, #48]
    eor v6.16b, v6.16b, v28.16b
    ldr d28, [x0, #56]
    eor v7.16b, v7.16b, v28.16b
    ldr d28, [x0, #64]
    eor v8.16b, v8.16b, v28.16b
    str d0, [x0, #0]
    str d1, [x0, #8]
    str d2, [x0, #16]
    str d3, [x0, #24]
    str d4, [x0, #32]
    str d5, [x0, #40]
    str d6, [x0, #48]
    str d7, [x0, #56]
    str d8, [x0, #64]
    add sp, sp, #160
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.globl FN(pqf_mofang_dbl)
FN(pqf_mofang_dbl):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    sub sp, sp, #448
    mov x6, x5
    ldr d0, [x0, #0]
    dup v0.2d, v0.d[0]
    ldr d1, [x0, #8]
    dup v1.2d, v1.d[0]
    ldr d2, [x0, #16]
    dup v2.2d, v2.d[0]
    ldr d3, [x0, #24]
    dup v3.2d, v3.d[0]
    ldr d4, [x0, #32]
    dup v4.2d, v4.d[0]
    ldr d5, [x0, #40]
    dup v5.2d, v5.d[0]
    ldr d6, [x0, #48]
    dup v6.2d, v6.d[0]
    ldr d7, [x0, #56]
    dup v7.2d, v7.d[0]
    ldr d8, [x0, #64]
    dup v8.2d, v8.d[0]
    mov x7, #1
    fmov d28, xzr
    ins v28.d[1], x7
    eor v8.16b, v8.16b, v28.16b
    ldr d28, [x1, #0]
    dup v9.2d, v28.d[0]
    ldr d28, [x2, #0]
    dup v18.2d, v28.d[0]
    ldr d28, [x2, #72]
    dup v28.2d, v28.d[0]
    str q28, [sp, #0]
    ldr d28, [x1, #8]
    dup v10.2d, v28.d[0]
    ldr d28, [x2, #8]
    dup v19.2d, v28.d[0]
    ldr d28, [x2, #80]
    dup v28.2d, v28.d[0]
    str q28, [sp, #16]
    ldr d28, [x1, #16]
    dup v11.2d, v28.d[0]
    ldr d28, [x2, #16]
    dup v20.2d, v28.d[0]
    ldr d28, [x2, #88]
    dup v28.2d, v28.d[0]
    str q28, [sp, #32]
    ldr d28, [x1, #24]
    dup v12.2d, v28.d[0]
    ldr d28, [x2, #24]
    dup v21.2d, v28.d[0]
    ldr d28, [x2, #96]
    dup v28.2d, v28.d[0]
    str q28, [sp, #48]
    ldr d28, [x1, #32]
    dup v13.2d, v28.d[0]
    ldr d28, [x2, #32]
    dup v22.2d, v28.d[0]
    ldr d28, [x2, #104]
    dup v28.2d, v28.d[0]
    str q28, [sp, #64]
    ldr d28, [x1, #40]
    dup v14.2d, v28.d[0]
    ldr d28, [x2, #40]
    dup v23.2d, v28.d[0]
    ldr d28, [x2, #112]
    dup v28.2d, v28.d[0]
    str q28, [sp, #80]
    ldr d28, [x1, #48]
    dup v15.2d, v28.d[0]
    ldr d28, [x2, #48]
    dup v24.2d, v28.d[0]
    ldr d28, [x2, #120]
    dup v28.2d, v28.d[0]
    str q28, [sp, #96]
    ldr d28, [x1, #56]
    dup v16.2d, v28.d[0]
    ldr d28, [x2, #56]
    dup v25.2d, v28.d[0]
    ldr d28, [x2, #128]
    dup v28.2d, v28.d[0]
    str q28, [sp, #112]
    ldr d28, [x1, #64]
    dup v17.2d, v28.d[0]
    ldr d28, [x2, #64]
    dup v26.2d, v28.d[0]
    ldr d28, [x2, #136]
    dup v28.2d, v28.d[0]
    str q28, [sp, #128]
    ldr q28, [sp, #0]
    str q28, [sp, #160]
    ldr q28, [sp, #16]
    str q28, [sp, #176]
    ldr q28, [sp, #32]
    str q28, [sp, #192]
    ldr q28, [sp, #48]
    str q28, [sp, #208]
    ldr q28, [sp, #64]
    str q28, [sp, #224]
    ldr q28, [sp, #80]
    str q28, [sp, #240]
    ldr q28, [sp, #96]
    str q28, [sp, #256]
    ldr q28, [sp, #112]
    str q28, [sp, #272]
    ldr q28, [sp, #128]
    str q28, [sp, #288]
    eor v0.16b, v0.16b, v9.16b
    eor v0.16b, v0.16b, v18.16b
    ldr q28, [sp, #160]
    eor v0.16b, v0.16b, v28.16b
    eor v1.16b, v1.16b, v10.16b
    eor v1.16b, v1.16b, v19.16b
    ldr q28, [sp, #176]
    eor v1.16b, v1.16b, v28.16b
    eor v2.16b, v2.16b, v11.16b
    eor v2.16b, v2.16b, v20.16b
    ldr q28, [sp, #192]
    eor v2.16b, v2.16b, v28.16b
    eor v3.16b, v3.16b, v12.16b
    eor v3.16b, v3.16b, v21.16b
    ldr q28, [sp, #208]
    eor v3.16b, v3.16b, v28.16b
    eor v4.16b, v4.16b, v13.16b
    eor v4.16b, v4.16b, v22.16b
    ldr q28, [sp, #224]
    eor v4.16b, v4.16b, v28.16b
    eor v5.16b, v5.16b, v14.16b
    eor v5.16b, v5.16b, v23.16b
    ldr q28, [sp, #240]
    eor v5.16b, v5.16b, v28.16b
    eor v6.16b, v6.16b, v15.16b
    eor v6.16b, v6.16b, v24.16b
    ldr q28, [sp, #256]
    eor v6.16b, v6.16b, v28.16b
    eor v7.16b, v7.16b, v16.16b
    eor v7.16b, v7.16b, v25.16b
    ldr q28, [sp, #272]
    eor v7.16b, v7.16b, v28.16b
    eor v8.16b, v8.16b, v17.16b
    eor v8.16b, v8.16b, v26.16b
    ldr q28, [sp, #288]
    eor v8.16b, v8.16b, v28.16b
    mov w7, #0
.Lmf1_round:
    str q9, [sp, #0]
    str q13, [sp, #16]
    str q17, [sp, #32]
    str q11, [sp, #48]
    str q12, [sp, #64]
    str q16, [sp, #80]
    str q10, [sp, #96]
    str q14, [sp, #112]
    str q15, [sp, #128]
    ldr q9, [sp, #0]
    ldr q10, [sp, #16]
    ldr q11, [sp, #32]
    ldr q12, [sp, #48]
    ldr q13, [sp, #64]
    ldr q14, [sp, #80]
    ldr q15, [sp, #96]
    ldr q16, [sp, #112]
    ldr q17, [sp, #128]
    and v28.16b, v19.16b, v20.16b
    eor v18.16b, v18.16b, v28.16b
    and v28.16b, v18.16b, v20.16b
    eor v19.16b, v19.16b, v28.16b
    orr v28.16b, v18.16b, v19.16b
    eor v20.16b, v20.16b, v28.16b
    str q18, [sp, #0]
    str q24, [sp, #16]
    str q21, [sp, #32]
    str q22, [sp, #48]
    str q19, [sp, #64]
    str q25, [sp, #80]
    str q26, [sp, #96]
    str q23, [sp, #112]
    str q20, [sp, #128]
    ldr q18, [sp, #0]
    ushr v31.2d, v18.2d, #63
    sli v31.2d, v18.2d, #1
    mov v18.16b, v31.16b
    ldr q19, [sp, #16]
    ushr v31.2d, v19.2d, #59
    sli v31.2d, v19.2d, #5
    mov v19.16b, v31.16b
    ldr q20, [sp, #32]
    ushr v31.2d, v20.2d, #53
    sli v31.2d, v20.2d, #11
    mov v20.16b, v31.16b
    ldr q21, [sp, #48]
    ushr v31.2d, v21.2d, #47
    sli v31.2d, v21.2d, #17
    mov v21.16b, v31.16b
    ldr q22, [sp, #64]
    ldr q23, [sp, #80]
    ushr v31.2d, v23.2d, #33
    sli v31.2d, v23.2d, #31
    mov v23.16b, v31.16b
    ldr q24, [sp, #96]
    ushr v31.2d, v24.2d, #23
    sli v31.2d, v24.2d, #41
    mov v24.16b, v31.16b
    ldr q25, [sp, #112]
    ushr v31.2d, v25.2d, #17
    sli v31.2d, v25.2d, #47
    mov v25.16b, v31.16b
    ldr q26, [sp, #128]
    ushr v31.2d, v26.2d, #5
    sli v31.2d, v26.2d, #59
    mov v26.16b, v31.16b
    str q0, [sp, #304]
    ldr q0, [sp, #160]
    str q1, [sp, #320]
    ldr q1, [sp, #176]
    str q2, [sp, #336]
    ldr q2, [sp, #192]
    str q3, [sp, #352]
    ldr q3, [sp, #208]
    str q4, [sp, #368]
    ldr q4, [sp, #224]
    str q5, [sp, #384]
    ldr q5, [sp, #240]
    str q6, [sp, #400]
    ldr q6, [sp, #256]
    str q7, [sp, #416]
    ldr q7, [sp, #272]
    str q8, [sp, #432]
    ldr q8, [sp, #288]
    and v28.16b, v1.16b, v2.16b
    eor v0.16b, v0.16b, v28.16b
    and v28.16b, v0.16b, v2.16b
    eor v1.16b, v1.16b, v28.16b
    orr v28.16b, v0.16b, v1.16b
    eor v2.16b, v2.16b, v28.16b
    str q0, [sp, #0]
    str q4, [sp, #16]
    str q8, [sp, #32]
    str q2, [sp, #48]
    str q3, [sp, #64]
    str q7, [sp, #80]
    str q1, [sp, #96]
    str q5, [sp, #112]
    str q6, [sp, #128]
    ldr q0, [sp, #0]
    ushr v31.2d, v0.2d, #61
    sli v31.2d, v0.2d, #3
    mov v0.16b, v31.16b
    ldr q1, [sp, #16]
    ushr v31.2d, v1.2d, #57
    sli v31.2d, v1.2d, #7
    mov v1.16b, v31.16b
    ldr q2, [sp, #32]
    ushr v31.2d, v2.2d, #45
    sli v31.2d, v2.2d, #19
    mov v2.16b, v31.16b
    ldr q3, [sp, #48]
    ushr v31.2d, v3.2d, #21
    sli v31.2d, v3.2d, #43
    mov v3.16b, v31.16b
    ldr q4, [sp, #64]
    ushr v31.2d, v4.2d, #11
    sli v31.2d, v4.2d, #53
    mov v4.16b, v31.16b
    ldr q5, [sp, #80]
    ushr v31.2d, v5.2d, #3
    sli v31.2d, v5.2d, #61
    mov v5.16b, v31.16b
    ldr q6, [sp, #96]
    ldr q7, [sp, #112]
    ushr v31.2d, v7.2d, #35
    sli v31.2d, v7.2d, #29
    mov v7.16b, v31.16b
    ldr q8, [sp, #128]
    ushr v31.2d, v8.2d, #27
    sli v31.2d, v8.2d, #37
    mov v8.16b, v31.16b
    ldr x8, [x6, x7, lsl #3]
    dup v28.2d, x8
    eor v0.16b, v0.16b, v28.16b
    str q0, [sp, #160]
    ldr q0, [sp, #304]
    str q1, [sp, #176]
    ldr q1, [sp, #320]
    str q2, [sp, #192]
    ldr q2, [sp, #336]
    str q3, [sp, #208]
    ldr q3, [sp, #352]
    str q4, [sp, #224]
    ldr q4, [sp, #368]
    str q5, [sp, #240]
    ldr q5, [sp, #384]
    str q6, [sp, #256]
    ldr q6, [sp, #400]
    str q7, [sp, #272]
    ldr q7, [sp, #416]
    str q8, [sp, #288]
    ldr q8, [sp, #432]
    and v28.16b, v1.16b, v2.16b
    eor v0.16b, v0.16b, v28.16b
    and v28.16b, v0.16b, v2.16b
    eor v1.16b, v1.16b, v28.16b
    orr v28.16b, v0.16b, v1.16b
    eor v2.16b, v2.16b, v28.16b
    and v28.16b, v4.16b, v5.16b
    eor v3.16b, v3.16b, v28.16b
    and v28.16b, v3.16b, v5.16b
    eor v4.16b, v4.16b, v28.16b
    orr v28.16b, v3.16b, v4.16b
    eor v5.16b, v5.16b, v28.16b
    and v28.16b, v7.16b, v8.16b
    eor v6.16b, v6.16b, v28.16b
    and v28.16b, v6.16b, v8.16b
    eor v7.16b, v7.16b, v28.16b
    orr v28.16b, v6.16b, v7.16b
    eor v8.16b, v8.16b, v28.16b
    eor v28.16b, v0.16b, v3.16b
    eor v28.16b, v28.16b, v6.16b
    eor v29.16b, v1.16b, v4.16b
    eor v29.16b, v29.16b, v7.16b
    eor v30.16b, v2.16b, v5.16b
    eor v30.16b, v30.16b, v8.16b
    eor v28.16b, v28.16b, v30.16b
    eor v0.16b, v0.16b, v30.16b
    eor v1.16b, v1.16b, v28.16b
    eor v2.16b, v2.16b, v29.16b
    eor v3.16b, v3.16b, v30.16b
    eor v4.16b, v4.16b, v28.16b
    eor v5.16b, v5.16b, v29.16b
    eor v6.16b, v6.16b, v30.16b
    eor v7.16b, v7.16b, v28.16b
    eor v8.16b, v8.16b, v29.16b
    tbnz w7, #0, .Lmf1_odd
    ushr v31.2d, v1.2d, #61
    sli v31.2d, v1.2d, #3
    mov v1.16b, v31.16b
    ushr v31.2d, v2.2d, #58
    sli v31.2d, v2.2d, #6
    mov v2.16b, v31.16b
    ushr v31.2d, v3.2d, #55
    sli v31.2d, v3.2d, #9
    mov v3.16b, v31.16b
    ushr v31.2d, v4.2d, #52
    sli v31.2d, v4.2d, #12
    mov v4.16b, v31.16b
    ushr v31.2d, v5.2d, #49
    sli v31.2d, v5.2d, #15
    mov v5.16b, v31.16b
    ushr v31.2d, v6.2d, #46
    sli v31.2d, v6.2d, #18
    mov v6.16b, v31.16b
    ushr v31.2d, v7.2d, #43
    sli v31.2d, v7.2d, #21
    mov v7.16b, v31.16b
    ushr v31.2d, v8.2d, #40
    sli v31.2d, v8.2d, #24
    mov v8.16b, v31.16b
    b .Lmf1_key
.Lmf1_odd:
    ushr v31.2d, v1.2d, #40
    sli v31.2d, v1.2d, #24
    mov v1.16b, v31.16b
    ushr v31.2d, v2.2d, #16
    sli v31.2d, v2.2d, #48
    mov v2.16b, v31.16b
    ushr v31.2d, v3.2d, #56
    sli v31.2d, v3.2d, #8
    mov v3.16b, v31.16b
    ushr v31.2d, v4.2d, #32
    sli v31.2d, v4.2d, #32
    mov v4.16b, v31.16b
    ushr v31.2d, v5.2d, #8
    sli v31.2d, v5.2d, #56
    mov v5.16b, v31.16b
    ushr v31.2d, v6.2d, #48
    sli v31.2d, v6.2d, #16
    mov v6.16b, v31.16b
    ushr v31.2d, v7.2d, #24
    sli v31.2d, v7.2d, #40
    mov v7.16b, v31.16b
    ushr v31.2d, v8.2d, #57
    sli v31.2d, v8.2d, #7
    mov v8.16b, v31.16b
.Lmf1_key:
    eor v0.16b, v0.16b, v9.16b
    eor v0.16b, v0.16b, v18.16b
    ldr q28, [sp, #160]
    eor v0.16b, v0.16b, v28.16b
    eor v1.16b, v1.16b, v10.16b
    eor v1.16b, v1.16b, v19.16b
    ldr q28, [sp, #176]
    eor v1.16b, v1.16b, v28.16b
    eor v2.16b, v2.16b, v11.16b
    eor v2.16b, v2.16b, v20.16b
    ldr q28, [sp, #192]
    eor v2.16b, v2.16b, v28.16b
    eor v3.16b, v3.16b, v12.16b
    eor v3.16b, v3.16b, v21.16b
    ldr q28, [sp, #208]
    eor v3.16b, v3.16b, v28.16b
    eor v4.16b, v4.16b, v13.16b
    eor v4.16b, v4.16b, v22.16b
    ldr q28, [sp, #224]
    eor v4.16b, v4.16b, v28.16b
    eor v5.16b, v5.16b, v14.16b
    eor v5.16b, v5.16b, v23.16b
    ldr q28, [sp, #240]
    eor v5.16b, v5.16b, v28.16b
    eor v6.16b, v6.16b, v15.16b
    eor v6.16b, v6.16b, v24.16b
    ldr q28, [sp, #256]
    eor v6.16b, v6.16b, v28.16b
    eor v7.16b, v7.16b, v16.16b
    eor v7.16b, v7.16b, v25.16b
    ldr q28, [sp, #272]
    eor v7.16b, v7.16b, v28.16b
    eor v8.16b, v8.16b, v17.16b
    eor v8.16b, v8.16b, v26.16b
    ldr q28, [sp, #288]
    eor v8.16b, v8.16b, v28.16b
    add w7, w7, #1
    cmp w7, #16
    b.lt .Lmf1_round
    ldr d28, [x0, #0]
    dup v28.2d, v28.d[0]
    eor v0.16b, v0.16b, v28.16b
    ldr d28, [x0, #8]
    dup v28.2d, v28.d[0]
    eor v1.16b, v1.16b, v28.16b
    ldr d28, [x0, #16]
    dup v28.2d, v28.d[0]
    eor v2.16b, v2.16b, v28.16b
    ldr d28, [x0, #24]
    dup v28.2d, v28.d[0]
    eor v3.16b, v3.16b, v28.16b
    ldr d28, [x0, #32]
    dup v28.2d, v28.d[0]
    eor v4.16b, v4.16b, v28.16b
    ldr d28, [x0, #40]
    dup v28.2d, v28.d[0]
    eor v5.16b, v5.16b, v28.16b
    ldr d28, [x0, #48]
    dup v28.2d, v28.d[0]
    eor v6.16b, v6.16b, v28.16b
    ldr d28, [x0, #56]
    dup v28.2d, v28.d[0]
    eor v7.16b, v7.16b, v28.16b
    ldr d28, [x0, #64]
    dup v28.2d, v28.d[0]
    eor v8.16b, v8.16b, v28.16b
    mov x8, #1
    fmov d28, xzr
    ins v28.d[1], x8
    eor v8.16b, v8.16b, v28.16b
    str d0, [x3, #0]
    umov x8, v0.d[1]
    str x8, [x4, #0]
    str d1, [x3, #8]
    umov x8, v1.d[1]
    str x8, [x4, #8]
    str d2, [x3, #16]
    umov x8, v2.d[1]
    str x8, [x4, #16]
    str d3, [x3, #24]
    umov x8, v3.d[1]
    str x8, [x4, #24]
    str d4, [x3, #32]
    umov x8, v4.d[1]
    str x8, [x4, #32]
    str d5, [x3, #40]
    umov x8, v5.d[1]
    str x8, [x4, #40]
    str d6, [x3, #48]
    umov x8, v6.d[1]
    str x8, [x4, #48]
    str d7, [x3, #56]
    umov x8, v7.d[1]
    str x8, [x4, #56]
    str d8, [x3, #64]
    umov x8, v8.d[1]
    str x8, [x4, #64]
    add sp, sp, #448
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
