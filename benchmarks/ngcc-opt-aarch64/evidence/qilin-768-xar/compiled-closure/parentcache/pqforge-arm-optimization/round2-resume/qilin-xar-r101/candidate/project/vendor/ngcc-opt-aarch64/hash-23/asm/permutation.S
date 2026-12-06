/* Generated fixed instruction schedule; materializer stays in external cache. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text

.p2align 4
.globl SYM(pqf_qilin_permute)
SYM(pqf_qilin_permute):
    cmp w1, #0
    b.le L_qilin_ret
    sub sp, sp, #416
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    movi v30.16b, #0
#endif
#ifdef __APPLE__
    adrp x2, L_qilin_rc@PAGE
    add x2, x2, L_qilin_rc@PAGEOFF
#else
    adrp x2, L_qilin_rc
    add x2, x2, :lo12:L_qilin_rc
#endif
    str x2, [sp, #400]
    add x1, x2, w1, uxtw #3
L_qilin_round:
    add x17, x0, #0
    ldr q0, [x17]
    add x17, x0, #56
    ldr q1, [x17]
    add x17, x0, #112
    ldr q2, [x17]
    add x17, x0, #168
    ldr q3, [x17]
    add x17, x0, #224
    ldr q4, [x17]
    add x17, x0, #280
    ldr q5, [x17]
    add x17, x0, #336
    ldr q6, [x17]
    eor v7.16b, v5.16b, v2.16b
    eor v16.16b, v2.16b, v4.16b
    eor v17.16b, v4.16b, v1.16b
    eor v18.16b, v1.16b, v6.16b
    eor v19.16b, v6.16b, v3.16b
    eor v20.16b, v3.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v7.2d, v30.2d, #63
#else
    shl v29.2d, v7.2d, #1
    sri v29.2d, v7.2d, #63
#endif
    eor v21.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #25
#else
    shl v29.2d, v5.2d, #39
    sri v29.2d, v5.2d, #25
#endif
    eor v22.16b, v7.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v20.2d, v30.2d, #41
#else
    shl v29.2d, v20.2d, #23
    sri v29.2d, v20.2d, #41
#endif
    eor v23.16b, v18.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v17.2d, v30.2d, #46
#else
    shl v29.2d, v17.2d, #18
    sri v29.2d, v17.2d, #46
#endif
    eor v24.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v21.2d, v30.2d, #18
#else
    shl v29.2d, v21.2d, #46
    sri v29.2d, v21.2d, #18
#endif
    eor v25.16b, v22.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v23.2d, v30.2d, #10
#else
    shl v29.2d, v23.2d, #54
    sri v29.2d, v23.2d, #10
#endif
    eor v26.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #59
#else
    shl v29.2d, v25.2d, #5
    sri v29.2d, v25.2d, #59
#endif
    eor v27.16b, v24.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v26.2d, v30.2d, #49
#else
    shl v29.2d, v26.2d, #15
    sri v29.2d, v26.2d, #49
#endif
    eor v28.16b, v20.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #38
#else
    shl v29.2d, v27.2d, #26
    sri v29.2d, v27.2d, #38
#endif
    eor v2.16b, v17.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #31
#else
    shl v29.2d, v28.2d, #33
    sri v29.2d, v28.2d, #31
#endif
    eor v4.16b, v21.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v2.2d, v30.2d, #18
#else
    shl v29.2d, v2.2d, #46
    sri v29.2d, v2.2d, #18
#endif
    eor v1.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v4.2d, v30.2d, #20
#else
    shl v29.2d, v4.2d, #44
    sri v29.2d, v4.2d, #20
#endif
    eor v6.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #55
#else
    shl v29.2d, v1.2d, #9
    sri v29.2d, v1.2d, #55
#endif
    eor v3.16b, v26.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v6.2d, v30.2d, #34
#else
    shl v29.2d, v6.2d, #30
    sri v29.2d, v6.2d, #34
#endif
    eor v0.16b, v27.16b, v29.16b
    eor v5.16b, v28.16b, v6.16b
    eor v7.16b, v6.16b, v4.16b
    eor v18.16b, v4.16b, v3.16b
    eor v22.16b, v3.16b, v1.16b
    eor v23.16b, v1.16b, v2.16b
    eor v24.16b, v2.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #63
#else
    shl v29.2d, v5.2d, #1
    sri v29.2d, v5.2d, #63
#endif
    eor v25.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #25
#else
    shl v29.2d, v28.2d, #39
    sri v29.2d, v28.2d, #25
#endif
    eor v20.16b, v5.16b, v29.16b
    mov v29.16b, v7.16b
    add x17, sp, #0
    str q29, [x17]
    mov v29.16b, v18.16b
    add x17, sp, #56
    str q29, [x17]
    mov v29.16b, v22.16b
    add x17, sp, #112
    str q29, [x17]
    mov v29.16b, v23.16b
    add x17, sp, #168
    str q29, [x17]
    mov v29.16b, v24.16b
    add x17, sp, #224
    str q29, [x17]
    mov v29.16b, v25.16b
    add x17, sp, #280
    str q29, [x17]
    mov v29.16b, v20.16b
    add x17, sp, #336
    str q29, [x17]
    add x17, x0, #16
    ldr q0, [x17]
    add x17, x0, #72
    ldr q1, [x17]
    add x17, x0, #128
    ldr q2, [x17]
    add x17, x0, #184
    ldr q3, [x17]
    add x17, x0, #240
    ldr q4, [x17]
    add x17, x0, #296
    ldr q5, [x17]
    add x17, x0, #352
    ldr q6, [x17]
    eor v7.16b, v5.16b, v2.16b
    eor v16.16b, v2.16b, v4.16b
    eor v17.16b, v4.16b, v1.16b
    eor v18.16b, v1.16b, v6.16b
    eor v19.16b, v6.16b, v3.16b
    eor v20.16b, v3.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v7.2d, v30.2d, #63
#else
    shl v29.2d, v7.2d, #1
    sri v29.2d, v7.2d, #63
#endif
    eor v21.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #25
#else
    shl v29.2d, v5.2d, #39
    sri v29.2d, v5.2d, #25
#endif
    eor v22.16b, v7.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v20.2d, v30.2d, #41
#else
    shl v29.2d, v20.2d, #23
    sri v29.2d, v20.2d, #41
#endif
    eor v23.16b, v18.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v17.2d, v30.2d, #46
#else
    shl v29.2d, v17.2d, #18
    sri v29.2d, v17.2d, #46
#endif
    eor v24.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v21.2d, v30.2d, #18
#else
    shl v29.2d, v21.2d, #46
    sri v29.2d, v21.2d, #18
#endif
    eor v25.16b, v22.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v23.2d, v30.2d, #10
#else
    shl v29.2d, v23.2d, #54
    sri v29.2d, v23.2d, #10
#endif
    eor v26.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #59
#else
    shl v29.2d, v25.2d, #5
    sri v29.2d, v25.2d, #59
#endif
    eor v27.16b, v24.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v26.2d, v30.2d, #49
#else
    shl v29.2d, v26.2d, #15
    sri v29.2d, v26.2d, #49
#endif
    eor v28.16b, v20.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #38
#else
    shl v29.2d, v27.2d, #26
    sri v29.2d, v27.2d, #38
#endif
    eor v2.16b, v17.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #31
#else
    shl v29.2d, v28.2d, #33
    sri v29.2d, v28.2d, #31
#endif
    eor v4.16b, v21.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v2.2d, v30.2d, #18
#else
    shl v29.2d, v2.2d, #46
    sri v29.2d, v2.2d, #18
#endif
    eor v1.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v4.2d, v30.2d, #20
#else
    shl v29.2d, v4.2d, #44
    sri v29.2d, v4.2d, #20
#endif
    eor v6.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #55
#else
    shl v29.2d, v1.2d, #9
    sri v29.2d, v1.2d, #55
#endif
    eor v3.16b, v26.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v6.2d, v30.2d, #34
#else
    shl v29.2d, v6.2d, #30
    sri v29.2d, v6.2d, #34
#endif
    eor v0.16b, v27.16b, v29.16b
    eor v5.16b, v28.16b, v6.16b
    eor v7.16b, v6.16b, v4.16b
    eor v18.16b, v4.16b, v3.16b
    eor v22.16b, v3.16b, v1.16b
    eor v23.16b, v1.16b, v2.16b
    eor v24.16b, v2.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #63
#else
    shl v29.2d, v5.2d, #1
    sri v29.2d, v5.2d, #63
#endif
    eor v25.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #25
#else
    shl v29.2d, v28.2d, #39
    sri v29.2d, v28.2d, #25
#endif
    eor v20.16b, v5.16b, v29.16b
    mov v29.16b, v7.16b
    add x17, sp, #16
    str q29, [x17]
    mov v29.16b, v18.16b
    add x17, sp, #72
    str q29, [x17]
    mov v29.16b, v22.16b
    add x17, sp, #128
    str q29, [x17]
    mov v29.16b, v23.16b
    add x17, sp, #184
    str q29, [x17]
    mov v29.16b, v24.16b
    add x17, sp, #240
    str q29, [x17]
    mov v29.16b, v25.16b
    add x17, sp, #296
    str q29, [x17]
    mov v29.16b, v20.16b
    add x17, sp, #352
    str q29, [x17]
    add x17, x0, #32
    ldr q0, [x17]
    add x17, x0, #88
    ldr q1, [x17]
    add x17, x0, #144
    ldr q2, [x17]
    add x17, x0, #200
    ldr q3, [x17]
    add x17, x0, #256
    ldr q4, [x17]
    add x17, x0, #312
    ldr q5, [x17]
    add x17, x0, #368
    ldr q6, [x17]
    eor v7.16b, v5.16b, v2.16b
    eor v16.16b, v2.16b, v4.16b
    eor v17.16b, v4.16b, v1.16b
    eor v18.16b, v1.16b, v6.16b
    eor v19.16b, v6.16b, v3.16b
    eor v20.16b, v3.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v7.2d, v30.2d, #63
#else
    shl v29.2d, v7.2d, #1
    sri v29.2d, v7.2d, #63
#endif
    eor v21.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #25
#else
    shl v29.2d, v5.2d, #39
    sri v29.2d, v5.2d, #25
#endif
    eor v22.16b, v7.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v20.2d, v30.2d, #41
#else
    shl v29.2d, v20.2d, #23
    sri v29.2d, v20.2d, #41
#endif
    eor v23.16b, v18.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v17.2d, v30.2d, #46
#else
    shl v29.2d, v17.2d, #18
    sri v29.2d, v17.2d, #46
#endif
    eor v24.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v21.2d, v30.2d, #18
#else
    shl v29.2d, v21.2d, #46
    sri v29.2d, v21.2d, #18
#endif
    eor v25.16b, v22.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v23.2d, v30.2d, #10
#else
    shl v29.2d, v23.2d, #54
    sri v29.2d, v23.2d, #10
#endif
    eor v26.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #59
#else
    shl v29.2d, v25.2d, #5
    sri v29.2d, v25.2d, #59
#endif
    eor v27.16b, v24.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v26.2d, v30.2d, #49
#else
    shl v29.2d, v26.2d, #15
    sri v29.2d, v26.2d, #49
#endif
    eor v28.16b, v20.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #38
#else
    shl v29.2d, v27.2d, #26
    sri v29.2d, v27.2d, #38
#endif
    eor v2.16b, v17.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #31
#else
    shl v29.2d, v28.2d, #33
    sri v29.2d, v28.2d, #31
#endif
    eor v4.16b, v21.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v2.2d, v30.2d, #18
#else
    shl v29.2d, v2.2d, #46
    sri v29.2d, v2.2d, #18
#endif
    eor v1.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v4.2d, v30.2d, #20
#else
    shl v29.2d, v4.2d, #44
    sri v29.2d, v4.2d, #20
#endif
    eor v6.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #55
#else
    shl v29.2d, v1.2d, #9
    sri v29.2d, v1.2d, #55
#endif
    eor v3.16b, v26.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v6.2d, v30.2d, #34
#else
    shl v29.2d, v6.2d, #30
    sri v29.2d, v6.2d, #34
#endif
    eor v0.16b, v27.16b, v29.16b
    eor v5.16b, v28.16b, v6.16b
    eor v7.16b, v6.16b, v4.16b
    eor v18.16b, v4.16b, v3.16b
    eor v22.16b, v3.16b, v1.16b
    eor v23.16b, v1.16b, v2.16b
    eor v24.16b, v2.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #63
#else
    shl v29.2d, v5.2d, #1
    sri v29.2d, v5.2d, #63
#endif
    eor v25.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #25
#else
    shl v29.2d, v28.2d, #39
    sri v29.2d, v28.2d, #25
#endif
    eor v20.16b, v5.16b, v29.16b
    mov v29.16b, v7.16b
    add x17, sp, #32
    str q29, [x17]
    mov v29.16b, v18.16b
    add x17, sp, #88
    str q29, [x17]
    mov v29.16b, v22.16b
    add x17, sp, #144
    str q29, [x17]
    mov v29.16b, v23.16b
    add x17, sp, #200
    str q29, [x17]
    mov v29.16b, v24.16b
    add x17, sp, #256
    str q29, [x17]
    mov v29.16b, v25.16b
    add x17, sp, #312
    str q29, [x17]
    mov v29.16b, v20.16b
    add x17, sp, #368
    str q29, [x17]
    ldr d0, [x0, #48]
    ldr d1, [x0, #104]
    ldr d2, [x0, #160]
    ldr d3, [x0, #216]
    ldr d4, [x0, #272]
    ldr d5, [x0, #328]
    ldr d6, [x0, #384]
    eor v7.16b, v5.16b, v2.16b
    eor v16.16b, v2.16b, v4.16b
    eor v17.16b, v4.16b, v1.16b
    eor v18.16b, v1.16b, v6.16b
    eor v19.16b, v6.16b, v3.16b
    eor v20.16b, v3.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v7.2d, v30.2d, #63
#else
    shl v29.2d, v7.2d, #1
    sri v29.2d, v7.2d, #63
#endif
    eor v21.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #25
#else
    shl v29.2d, v5.2d, #39
    sri v29.2d, v5.2d, #25
#endif
    eor v22.16b, v7.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v20.2d, v30.2d, #41
#else
    shl v29.2d, v20.2d, #23
    sri v29.2d, v20.2d, #41
#endif
    eor v23.16b, v18.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v17.2d, v30.2d, #46
#else
    shl v29.2d, v17.2d, #18
    sri v29.2d, v17.2d, #46
#endif
    eor v24.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v21.2d, v30.2d, #18
#else
    shl v29.2d, v21.2d, #46
    sri v29.2d, v21.2d, #18
#endif
    eor v25.16b, v22.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v23.2d, v30.2d, #10
#else
    shl v29.2d, v23.2d, #54
    sri v29.2d, v23.2d, #10
#endif
    eor v26.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #59
#else
    shl v29.2d, v25.2d, #5
    sri v29.2d, v25.2d, #59
#endif
    eor v27.16b, v24.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v26.2d, v30.2d, #49
#else
    shl v29.2d, v26.2d, #15
    sri v29.2d, v26.2d, #49
#endif
    eor v28.16b, v20.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #38
#else
    shl v29.2d, v27.2d, #26
    sri v29.2d, v27.2d, #38
#endif
    eor v2.16b, v17.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #31
#else
    shl v29.2d, v28.2d, #33
    sri v29.2d, v28.2d, #31
#endif
    eor v4.16b, v21.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v2.2d, v30.2d, #18
#else
    shl v29.2d, v2.2d, #46
    sri v29.2d, v2.2d, #18
#endif
    eor v1.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v4.2d, v30.2d, #20
#else
    shl v29.2d, v4.2d, #44
    sri v29.2d, v4.2d, #20
#endif
    eor v6.16b, v16.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #55
#else
    shl v29.2d, v1.2d, #9
    sri v29.2d, v1.2d, #55
#endif
    eor v3.16b, v26.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v6.2d, v30.2d, #34
#else
    shl v29.2d, v6.2d, #30
    sri v29.2d, v6.2d, #34
#endif
    eor v0.16b, v27.16b, v29.16b
    eor v5.16b, v28.16b, v6.16b
    eor v7.16b, v6.16b, v4.16b
    eor v18.16b, v4.16b, v3.16b
    eor v22.16b, v3.16b, v1.16b
    eor v23.16b, v1.16b, v2.16b
    eor v24.16b, v2.16b, v0.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v5.2d, v30.2d, #63
#else
    shl v29.2d, v5.2d, #1
    sri v29.2d, v5.2d, #63
#endif
    eor v25.16b, v0.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QILIN_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #25
#else
    shl v29.2d, v28.2d, #39
    sri v29.2d, v28.2d, #25
#endif
    eor v20.16b, v5.16b, v29.16b
    mov v29.16b, v7.16b
    str d29, [sp, #48]
    mov v29.16b, v18.16b
    str d29, [sp, #104]
    mov v29.16b, v22.16b
    str d29, [sp, #160]
    mov v29.16b, v23.16b
    str d29, [sp, #216]
    mov v29.16b, v24.16b
    str d29, [sp, #272]
    mov v29.16b, v25.16b
    str d29, [sp, #328]
    mov v29.16b, v20.16b
    str d29, [sp, #384]
    ldr x2, [sp, #0]
    ldr x3, [sp, #8]
    ldr x4, [sp, #16]
    ldr x5, [sp, #24]
    ldr x6, [sp, #32]
    ldr x7, [sp, #40]
    ldr x8, [sp, #48]
    and x9, x3, x4
    eor x9, x9, x2
    orr x10, x4, x5
    eor x10, x10, x3
    and x11, x5, x6
    eor x11, x11, x4
    orr x12, x6, x7
    eor x12, x12, x5
    and x13, x7, x8
    eor x13, x13, x6
    bic x14, x2, x8
    eor x14, x14, x7
    orr x15, x2, x3
    eor x15, x15, x8
    and x16, x9, x14
    eor x16, x16, x11
    str x16, [x0, #0]
    orr x16, x14, x12
    eor x16, x16, x9
    str x16, [x0, #64]
    and x16, x12, x10
    eor x16, x16, x14
    str x16, [x0, #128]
    orr x16, x10, x15
    eor x16, x16, x12
    str x16, [x0, #192]
    and x16, x15, x13
    eor x16, x16, x10
    str x16, [x0, #256]
    bic x16, x11, x13
    eor x16, x16, x15
    str x16, [x0, #320]
    orr x16, x11, x9
    eor x16, x16, x13
    str x16, [x0, #384]
    ldr x2, [sp, #104]
    ldr x3, [sp, #56]
    ldr x4, [sp, #64]
    ldr x5, [sp, #72]
    ldr x6, [sp, #80]
    ldr x7, [sp, #88]
    ldr x8, [sp, #96]
    and x9, x3, x4
    eor x9, x9, x2
    orr x10, x4, x5
    eor x10, x10, x3
    and x11, x5, x6
    eor x11, x11, x4
    orr x12, x6, x7
    eor x12, x12, x5
    and x13, x7, x8
    eor x13, x13, x6
    bic x14, x2, x8
    eor x14, x14, x7
    orr x15, x2, x3
    eor x15, x15, x8
    and x16, x9, x14
    eor x16, x16, x11
    str x16, [x0, #56]
    orr x16, x14, x12
    eor x16, x16, x9
    str x16, [x0, #120]
    and x16, x12, x10
    eor x16, x16, x14
    str x16, [x0, #184]
    orr x16, x10, x15
    eor x16, x16, x12
    str x16, [x0, #248]
    and x16, x15, x13
    eor x16, x16, x10
    str x16, [x0, #312]
    bic x16, x11, x13
    eor x16, x16, x15
    str x16, [x0, #376]
    orr x16, x11, x9
    eor x16, x16, x13
    str x16, [x0, #48]
    ldr x2, [sp, #152]
    ldr x3, [sp, #160]
    ldr x4, [sp, #112]
    ldr x5, [sp, #120]
    ldr x6, [sp, #128]
    ldr x7, [sp, #136]
    ldr x8, [sp, #144]
    and x9, x3, x4
    eor x9, x9, x2
    orr x10, x4, x5
    eor x10, x10, x3
    and x11, x5, x6
    eor x11, x11, x4
    orr x12, x6, x7
    eor x12, x12, x5
    and x13, x7, x8
    eor x13, x13, x6
    bic x14, x2, x8
    eor x14, x14, x7
    orr x15, x2, x3
    eor x15, x15, x8
    and x16, x9, x14
    eor x16, x16, x11
    str x16, [x0, #112]
    orr x16, x14, x12
    eor x16, x16, x9
    str x16, [x0, #176]
    and x16, x12, x10
    eor x16, x16, x14
    str x16, [x0, #240]
    orr x16, x10, x15
    eor x16, x16, x12
    str x16, [x0, #304]
    and x16, x15, x13
    eor x16, x16, x10
    str x16, [x0, #368]
    bic x16, x11, x13
    eor x16, x16, x15
    str x16, [x0, #40]
    orr x16, x11, x9
    eor x16, x16, x13
    str x16, [x0, #104]
    ldr x2, [sp, #200]
    ldr x3, [sp, #208]
    ldr x4, [sp, #216]
    ldr x5, [sp, #168]
    ldr x6, [sp, #176]
    ldr x7, [sp, #184]
    ldr x8, [sp, #192]
    and x9, x3, x4
    eor x9, x9, x2
    orr x10, x4, x5
    eor x10, x10, x3
    and x11, x5, x6
    eor x11, x11, x4
    orr x12, x6, x7
    eor x12, x12, x5
    and x13, x7, x8
    eor x13, x13, x6
    bic x14, x2, x8
    eor x14, x14, x7
    orr x15, x2, x3
    eor x15, x15, x8
    and x16, x9, x14
    eor x16, x16, x11
    str x16, [x0, #168]
    orr x16, x14, x12
    eor x16, x16, x9
    str x16, [x0, #232]
    and x16, x12, x10
    eor x16, x16, x14
    str x16, [x0, #296]
    orr x16, x10, x15
    eor x16, x16, x12
    str x16, [x0, #360]
    and x16, x15, x13
    eor x16, x16, x10
    str x16, [x0, #32]
    bic x16, x11, x13
    eor x16, x16, x15
    str x16, [x0, #96]
    orr x16, x11, x9
    eor x16, x16, x13
    str x16, [x0, #160]
    ldr x2, [sp, #248]
    ldr x3, [sp, #256]
    ldr x4, [sp, #264]
    ldr x5, [sp, #272]
    ldr x6, [sp, #224]
    ldr x7, [sp, #232]
    ldr x8, [sp, #240]
    and x9, x3, x4
    eor x9, x9, x2
    orr x10, x4, x5
    eor x10, x10, x3
    and x11, x5, x6
    eor x11, x11, x4
    orr x12, x6, x7
    eor x12, x12, x5
    and x13, x7, x8
    eor x13, x13, x6
    bic x14, x2, x8
    eor x14, x14, x7
    orr x15, x2, x3
    eor x15, x15, x8
    and x16, x9, x14
    eor x16, x16, x11
    str x16, [x0, #224]
    orr x16, x14, x12
    eor x16, x16, x9
    str x16, [x0, #288]
    and x16, x12, x10
    eor x16, x16, x14
    str x16, [x0, #352]
    orr x16, x10, x15
    eor x16, x16, x12
    str x16, [x0, #24]
    and x16, x15, x13
    eor x16, x16, x10
    str x16, [x0, #88]
    bic x16, x11, x13
    eor x16, x16, x15
    str x16, [x0, #152]
    orr x16, x11, x9
    eor x16, x16, x13
    str x16, [x0, #216]
    ldr x2, [sp, #296]
    ldr x3, [sp, #304]
    ldr x4, [sp, #312]
    ldr x5, [sp, #320]
    ldr x6, [sp, #328]
    ldr x7, [sp, #280]
    ldr x8, [sp, #288]
    and x9, x3, x4
    eor x9, x9, x2
    orr x10, x4, x5
    eor x10, x10, x3
    and x11, x5, x6
    eor x11, x11, x4
    orr x12, x6, x7
    eor x12, x12, x5
    and x13, x7, x8
    eor x13, x13, x6
    bic x14, x2, x8
    eor x14, x14, x7
    orr x15, x2, x3
    eor x15, x15, x8
    and x16, x9, x14
    eor x16, x16, x11
    str x16, [x0, #280]
    orr x16, x14, x12
    eor x16, x16, x9
    str x16, [x0, #344]
    and x16, x12, x10
    eor x16, x16, x14
    str x16, [x0, #16]
    orr x16, x10, x15
    eor x16, x16, x12
    str x16, [x0, #80]
    and x16, x15, x13
    eor x16, x16, x10
    str x16, [x0, #144]
    bic x16, x11, x13
    eor x16, x16, x15
    str x16, [x0, #208]
    orr x16, x11, x9
    eor x16, x16, x13
    str x16, [x0, #272]
    ldr x2, [sp, #344]
    ldr x3, [sp, #352]
    ldr x4, [sp, #360]
    ldr x5, [sp, #368]
    ldr x6, [sp, #376]
    ldr x7, [sp, #384]
    ldr x8, [sp, #336]
    and x9, x3, x4
    eor x9, x9, x2
    orr x10, x4, x5
    eor x10, x10, x3
    and x11, x5, x6
    eor x11, x11, x4
    orr x12, x6, x7
    eor x12, x12, x5
    and x13, x7, x8
    eor x13, x13, x6
    bic x14, x2, x8
    eor x14, x14, x7
    orr x15, x2, x3
    eor x15, x15, x8
    and x16, x9, x14
    eor x16, x16, x11
    str x16, [x0, #336]
    orr x16, x14, x12
    eor x16, x16, x9
    str x16, [x0, #8]
    and x16, x12, x10
    eor x16, x16, x14
    str x16, [x0, #72]
    orr x16, x10, x15
    eor x16, x16, x12
    str x16, [x0, #136]
    and x16, x15, x13
    eor x16, x16, x10
    str x16, [x0, #200]
    bic x16, x11, x13
    eor x16, x16, x15
    str x16, [x0, #264]
    orr x16, x11, x9
    eor x16, x16, x13
    str x16, [x0, #328]
    ldr x2, [sp, #400]
    ldr x3, [x2], #8
    ldr x4, [x0]
    eor x4, x4, x3
    str x4, [x0]
    str x2, [sp, #400]
    cmp x2, x1
    b.lo L_qilin_round
    add sp, sp, #416
L_qilin_ret:
    ret
.p2align 3
L_qilin_rc:
    .quad 0x1027fd7
    .quad 0x1027fd6
    .quad 0x1027fd5
    .quad 0x1027fd3
    .quad 0x1027fc6
    .quad 0x1027f95
    .quad 0x1027f53
    .quad 0x1027ec6
    .quad 0x1027d95
    .quad 0x1027b53
    .quad 0x10276c6
    .quad 0x1026d95
    .quad 0x1025b53
    .quad 0x10236c6
    .quad 0x1006d95
    .quad 0x25b52
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
