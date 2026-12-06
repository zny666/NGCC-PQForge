/* Generated fixed instruction schedule; materializer stays in external cache. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text

.p2align 4
.globl SYM(pqf_taichi_permute)
SYM(pqf_taichi_permute):
    sub sp, sp, #256
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    movi v30.16b, #0
#endif
    sub w1, w1, #1
    mov x2, #480
    mul x1, x1, x2
#ifdef __APPLE__
    adrp x2, L_taichi_rc@PAGE
    add x2, x2, L_taichi_rc@PAGEOFF
#else
    adrp x2, L_taichi_rc
    add x2, x2, :lo12:L_taichi_rc
#endif
    add x1, x1, x2
    mov w2, #12
    str w2, [sp, #240]
L_taichi_round:
    add x17, x0, #0
    ldr q0, [x17]
    add x17, x0, #40
    ldr q1, [x17]
    add x17, x0, #80
    ldr q2, [x17]
    add x17, x0, #120
    ldr q3, [x17]
    add x17, x0, #160
    ldr q4, [x17]
    add x17, x0, #200
    ldr q5, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #56
#else
    shl v29.2d, v1.2d, #8
    sri v29.2d, v1.2d, #56
#endif
    eor v6.16b, v0.16b, v29.16b
    eor v7.16b, v1.16b, v2.16b
    eor v16.16b, v2.16b, v4.16b
    eor v17.16b, v4.16b, v3.16b
    eor v18.16b, v3.16b, v5.16b
    eor v19.16b, v5.16b, v6.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v0.2d, v30.2d, #41
#else
    shl v29.2d, v0.2d, #23
    sri v29.2d, v0.2d, #41
#endif
    eor v20.16b, v6.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v19.2d, v30.2d, #2
#else
    shl v29.2d, v19.2d, #62
    sri v29.2d, v19.2d, #2
#endif
    eor v21.16b, v7.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v16.2d, v30.2d, #29
#else
    shl v29.2d, v16.2d, #35
    sri v29.2d, v16.2d, #29
#endif
    eor v22.16b, v21.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v17.2d, v30.2d, #50
#else
    shl v29.2d, v17.2d, #14
    sri v29.2d, v17.2d, #50
#endif
    eor v23.16b, v22.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v18.2d, v30.2d, #16
#else
    shl v29.2d, v18.2d, #48
    sri v29.2d, v18.2d, #16
#endif
    eor v24.16b, v23.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v20.2d, v30.2d, #63
#else
    shl v29.2d, v20.2d, #1
    sri v29.2d, v20.2d, #63
#endif
    eor v25.16b, v24.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #7
#else
    shl v29.2d, v25.2d, #57
    sri v29.2d, v25.2d, #7
#endif
    eor v26.16b, v23.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v22.2d, v30.2d, #1
#else
    shl v29.2d, v22.2d, #63
    sri v29.2d, v22.2d, #1
#endif
    eor v27.16b, v26.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #6
#else
    shl v29.2d, v27.2d, #58
    sri v29.2d, v27.2d, #6
#endif
    eor v28.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v21.2d, v30.2d, #42
#else
    shl v29.2d, v21.2d, #22
    sri v29.2d, v21.2d, #42
#endif
    eor v1.16b, v28.16b, v29.16b
    mov v29.16b, v24.16b
    add x17, sp, #0
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #49
#else
    shl v29.2d, v25.2d, #15
    sri v29.2d, v25.2d, #49
#endif
    add x17, sp, #40
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v26.2d, v30.2d, #16
#else
    shl v29.2d, v26.2d, #48
    sri v29.2d, v26.2d, #16
#endif
    add x17, sp, #80
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #1
#else
    shl v29.2d, v27.2d, #63
    sri v29.2d, v27.2d, #1
#endif
    add x17, sp, #120
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #58
#else
    shl v29.2d, v28.2d, #6
    sri v29.2d, v28.2d, #58
#endif
    add x17, sp, #160
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #31
#else
    shl v29.2d, v1.2d, #33
    sri v29.2d, v1.2d, #31
#endif
    add x17, sp, #200
    str q29, [x17]
    add x17, x0, #16
    ldr q0, [x17]
    add x17, x0, #56
    ldr q1, [x17]
    add x17, x0, #96
    ldr q2, [x17]
    add x17, x0, #136
    ldr q3, [x17]
    add x17, x0, #176
    ldr q4, [x17]
    add x17, x0, #216
    ldr q5, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #56
#else
    shl v29.2d, v1.2d, #8
    sri v29.2d, v1.2d, #56
#endif
    eor v6.16b, v0.16b, v29.16b
    eor v7.16b, v1.16b, v2.16b
    eor v16.16b, v2.16b, v4.16b
    eor v17.16b, v4.16b, v3.16b
    eor v18.16b, v3.16b, v5.16b
    eor v19.16b, v5.16b, v6.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v0.2d, v30.2d, #41
#else
    shl v29.2d, v0.2d, #23
    sri v29.2d, v0.2d, #41
#endif
    eor v20.16b, v6.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v19.2d, v30.2d, #2
#else
    shl v29.2d, v19.2d, #62
    sri v29.2d, v19.2d, #2
#endif
    eor v21.16b, v7.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v16.2d, v30.2d, #29
#else
    shl v29.2d, v16.2d, #35
    sri v29.2d, v16.2d, #29
#endif
    eor v22.16b, v21.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v17.2d, v30.2d, #50
#else
    shl v29.2d, v17.2d, #14
    sri v29.2d, v17.2d, #50
#endif
    eor v23.16b, v22.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v18.2d, v30.2d, #16
#else
    shl v29.2d, v18.2d, #48
    sri v29.2d, v18.2d, #16
#endif
    eor v24.16b, v23.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v20.2d, v30.2d, #63
#else
    shl v29.2d, v20.2d, #1
    sri v29.2d, v20.2d, #63
#endif
    eor v25.16b, v24.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #7
#else
    shl v29.2d, v25.2d, #57
    sri v29.2d, v25.2d, #7
#endif
    eor v26.16b, v23.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v22.2d, v30.2d, #1
#else
    shl v29.2d, v22.2d, #63
    sri v29.2d, v22.2d, #1
#endif
    eor v27.16b, v26.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #6
#else
    shl v29.2d, v27.2d, #58
    sri v29.2d, v27.2d, #6
#endif
    eor v28.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v21.2d, v30.2d, #42
#else
    shl v29.2d, v21.2d, #22
    sri v29.2d, v21.2d, #42
#endif
    eor v1.16b, v28.16b, v29.16b
    mov v29.16b, v24.16b
    add x17, sp, #16
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #49
#else
    shl v29.2d, v25.2d, #15
    sri v29.2d, v25.2d, #49
#endif
    add x17, sp, #56
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v26.2d, v30.2d, #16
#else
    shl v29.2d, v26.2d, #48
    sri v29.2d, v26.2d, #16
#endif
    add x17, sp, #96
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #1
#else
    shl v29.2d, v27.2d, #63
    sri v29.2d, v27.2d, #1
#endif
    add x17, sp, #136
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #58
#else
    shl v29.2d, v28.2d, #6
    sri v29.2d, v28.2d, #58
#endif
    add x17, sp, #176
    str q29, [x17]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #31
#else
    shl v29.2d, v1.2d, #33
    sri v29.2d, v1.2d, #31
#endif
    add x17, sp, #216
    str q29, [x17]
    ldr d0, [x0, #32]
    ldr d1, [x0, #72]
    ldr d2, [x0, #112]
    ldr d3, [x0, #152]
    ldr d4, [x0, #192]
    ldr d5, [x0, #232]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #56
#else
    shl v29.2d, v1.2d, #8
    sri v29.2d, v1.2d, #56
#endif
    eor v6.16b, v0.16b, v29.16b
    eor v7.16b, v1.16b, v2.16b
    eor v16.16b, v2.16b, v4.16b
    eor v17.16b, v4.16b, v3.16b
    eor v18.16b, v3.16b, v5.16b
    eor v19.16b, v5.16b, v6.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v0.2d, v30.2d, #41
#else
    shl v29.2d, v0.2d, #23
    sri v29.2d, v0.2d, #41
#endif
    eor v20.16b, v6.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v19.2d, v30.2d, #2
#else
    shl v29.2d, v19.2d, #62
    sri v29.2d, v19.2d, #2
#endif
    eor v21.16b, v7.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v16.2d, v30.2d, #29
#else
    shl v29.2d, v16.2d, #35
    sri v29.2d, v16.2d, #29
#endif
    eor v22.16b, v21.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v17.2d, v30.2d, #50
#else
    shl v29.2d, v17.2d, #14
    sri v29.2d, v17.2d, #50
#endif
    eor v23.16b, v22.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v18.2d, v30.2d, #16
#else
    shl v29.2d, v18.2d, #48
    sri v29.2d, v18.2d, #16
#endif
    eor v24.16b, v23.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v20.2d, v30.2d, #63
#else
    shl v29.2d, v20.2d, #1
    sri v29.2d, v20.2d, #63
#endif
    eor v25.16b, v24.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #7
#else
    shl v29.2d, v25.2d, #57
    sri v29.2d, v25.2d, #7
#endif
    eor v26.16b, v23.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v22.2d, v30.2d, #1
#else
    shl v29.2d, v22.2d, #63
    sri v29.2d, v22.2d, #1
#endif
    eor v27.16b, v26.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #6
#else
    shl v29.2d, v27.2d, #58
    sri v29.2d, v27.2d, #6
#endif
    eor v28.16b, v19.16b, v29.16b
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v21.2d, v30.2d, #42
#else
    shl v29.2d, v21.2d, #22
    sri v29.2d, v21.2d, #42
#endif
    eor v1.16b, v28.16b, v29.16b
    mov v29.16b, v24.16b
    str d29, [sp, #32]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v25.2d, v30.2d, #49
#else
    shl v29.2d, v25.2d, #15
    sri v29.2d, v25.2d, #49
#endif
    str d29, [sp, #72]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v26.2d, v30.2d, #16
#else
    shl v29.2d, v26.2d, #48
    sri v29.2d, v26.2d, #16
#endif
    str d29, [sp, #112]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v27.2d, v30.2d, #1
#else
    shl v29.2d, v27.2d, #63
    sri v29.2d, v27.2d, #1
#endif
    str d29, [sp, #152]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v28.2d, v30.2d, #58
#else
    shl v29.2d, v28.2d, #6
    sri v29.2d, v28.2d, #58
#endif
    str d29, [sp, #192]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    xar v29.2d, v1.2d, v30.2d, #31
#else
    shl v29.2d, v1.2d, #33
    sri v29.2d, v1.2d, #31
#endif
    str d29, [sp, #232]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)
    ldr d0, [sp, #0]
    ldr d23, [sp, #40]
    ins v0.d[1], v23.d[0]
    ldr d1, [sp, #8]
    ldr d23, [sp, #48]
    ins v1.d[1], v23.d[0]
    ldr d2, [sp, #16]
    ldr d23, [sp, #56]
    ins v2.d[1], v23.d[0]
    ldr d3, [sp, #24]
    ldr d23, [sp, #64]
    ins v3.d[1], v23.d[0]
    ldr d4, [sp, #32]
    ldr d23, [sp, #72]
    ins v4.d[1], v23.d[0]
    eor3 v6.16b, v1.16b, v2.16b, v3.16b
    and v19.16b, v0.16b, v1.16b
    and v20.16b, v1.16b, v2.16b
    and v21.16b, v3.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v6.16b, v6.16b, v22.16b
    eor v7.16b, v1.16b, v4.16b
    and v19.16b, v0.16b, v3.16b
    and v20.16b, v1.16b, v3.16b
    and v21.16b, v2.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v7.16b, v7.16b, v22.16b
    mvn v7.16b, v7.16b
    eor v16.16b, v3.16b, v4.16b
    and v19.16b, v1.16b, v2.16b
    and v20.16b, v2.16b, v3.16b
    and v21.16b, v0.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v16.16b, v16.16b, v22.16b
    and v19.16b, v0.16b, v2.16b
    and v20.16b, v1.16b, v3.16b
    and v21.16b, v2.16b, v3.16b
    eor3 v17.16b, v19.16b, v20.16b, v21.16b
    eor v17.16b, v17.16b, v4.16b
    and v19.16b, v2.16b, v3.16b
    and v20.16b, v1.16b, v4.16b
    eor3 v18.16b, v0.16b, v19.16b, v20.16b
    str d6, [x0, #72]
    umov x2, v6.d[1]
    str x2, [x0, #224]
    str d7, [x0, #152]
    umov x2, v7.d[1]
    str x2, [x0, #56]
    str d16, [x0, #232]
    umov x2, v16.d[1]
    str x2, [x0, #136]
    str d17, [x0, #64]
    umov x2, v17.d[1]
    str x2, [x0, #216]
    str d18, [x0, #144]
    umov x2, v18.d[1]
    str x2, [x0, #48]
    ldr d0, [sp, #80]
    ldr d23, [sp, #120]
    ins v0.d[1], v23.d[0]
    ldr d1, [sp, #88]
    ldr d23, [sp, #128]
    ins v1.d[1], v23.d[0]
    ldr d2, [sp, #96]
    ldr d23, [sp, #136]
    ins v2.d[1], v23.d[0]
    ldr d3, [sp, #104]
    ldr d23, [sp, #144]
    ins v3.d[1], v23.d[0]
    ldr d4, [sp, #112]
    ldr d23, [sp, #152]
    ins v4.d[1], v23.d[0]
    eor3 v6.16b, v1.16b, v2.16b, v3.16b
    and v19.16b, v0.16b, v1.16b
    and v20.16b, v1.16b, v2.16b
    and v21.16b, v3.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v6.16b, v6.16b, v22.16b
    eor v7.16b, v1.16b, v4.16b
    and v19.16b, v0.16b, v3.16b
    and v20.16b, v1.16b, v3.16b
    and v21.16b, v2.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v7.16b, v7.16b, v22.16b
    mvn v7.16b, v7.16b
    eor v16.16b, v3.16b, v4.16b
    and v19.16b, v1.16b, v2.16b
    and v20.16b, v2.16b, v3.16b
    and v21.16b, v0.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v16.16b, v16.16b, v22.16b
    and v19.16b, v0.16b, v2.16b
    and v20.16b, v1.16b, v3.16b
    and v21.16b, v2.16b, v3.16b
    eor3 v17.16b, v19.16b, v20.16b, v21.16b
    eor v17.16b, v17.16b, v4.16b
    and v19.16b, v2.16b, v3.16b
    and v20.16b, v1.16b, v4.16b
    eor3 v18.16b, v0.16b, v19.16b, v20.16b
    str d6, [x0, #128]
    umov x2, v6.d[1]
    str x2, [x0, #32]
    str d7, [x0, #208]
    umov x2, v7.d[1]
    str x2, [x0, #112]
    str d16, [x0, #40]
    umov x2, v16.d[1]
    str x2, [x0, #192]
    str d17, [x0, #120]
    umov x2, v17.d[1]
    str x2, [x0, #24]
    str d18, [x0, #200]
    umov x2, v18.d[1]
    str x2, [x0, #104]
    ldr d0, [sp, #160]
    ldr d23, [sp, #200]
    ins v0.d[1], v23.d[0]
    ldr d1, [sp, #168]
    ldr d23, [sp, #208]
    ins v1.d[1], v23.d[0]
    ldr d2, [sp, #176]
    ldr d23, [sp, #216]
    ins v2.d[1], v23.d[0]
    ldr d3, [sp, #184]
    ldr d23, [sp, #224]
    ins v3.d[1], v23.d[0]
    ldr d4, [sp, #192]
    ldr d23, [sp, #232]
    ins v4.d[1], v23.d[0]
    eor3 v6.16b, v1.16b, v2.16b, v3.16b
    and v19.16b, v0.16b, v1.16b
    and v20.16b, v1.16b, v2.16b
    and v21.16b, v3.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v6.16b, v6.16b, v22.16b
    eor v7.16b, v1.16b, v4.16b
    and v19.16b, v0.16b, v3.16b
    and v20.16b, v1.16b, v3.16b
    and v21.16b, v2.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v7.16b, v7.16b, v22.16b
    mvn v7.16b, v7.16b
    eor v16.16b, v3.16b, v4.16b
    and v19.16b, v1.16b, v2.16b
    and v20.16b, v2.16b, v3.16b
    and v21.16b, v0.16b, v4.16b
    eor3 v22.16b, v19.16b, v20.16b, v21.16b
    eor v16.16b, v16.16b, v22.16b
    and v19.16b, v0.16b, v2.16b
    and v20.16b, v1.16b, v3.16b
    and v21.16b, v2.16b, v3.16b
    eor3 v17.16b, v19.16b, v20.16b, v21.16b
    eor v17.16b, v17.16b, v4.16b
    and v19.16b, v2.16b, v3.16b
    and v20.16b, v1.16b, v4.16b
    eor3 v18.16b, v0.16b, v19.16b, v20.16b
    str d6, [x0, #184]
    umov x2, v6.d[1]
    str x2, [x0, #88]
    str d7, [x0, #16]
    umov x2, v7.d[1]
    str x2, [x0, #168]
    str d16, [x0, #96]
    umov x2, v16.d[1]
    str x2, [x0, #0]
    str d17, [x0, #176]
    umov x2, v17.d[1]
    str x2, [x0, #80]
    str d18, [x0, #8]
    umov x2, v18.d[1]
    str x2, [x0, #160]
#else
    ldr x2, [sp, #0]
    ldr x3, [sp, #8]
    ldr x4, [sp, #16]
    ldr x5, [sp, #24]
    ldr x6, [sp, #32]
    mov x7, x3
    eor x7, x7, x4
    eor x7, x7, x5
    and x8, x2, x3
    eor x7, x7, x8
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x5, x6
    eor x7, x7, x8
    str x7, [x0, #72]
    mov x7, x3
    eor x7, x7, x6
    and x8, x2, x5
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x6
    eor x7, x7, x8
    mvn x7, x7
    str x7, [x0, #152]
    mov x7, x5
    eor x7, x7, x6
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x2, x6
    eor x7, x7, x8
    str x7, [x0, #232]
    mov x7, x6
    and x8, x2, x4
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    str x7, [x0, #64]
    mov x7, x2
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x3, x6
    eor x7, x7, x8
    str x7, [x0, #144]
    ldr x2, [sp, #40]
    ldr x3, [sp, #48]
    ldr x4, [sp, #56]
    ldr x5, [sp, #64]
    ldr x6, [sp, #72]
    mov x7, x3
    eor x7, x7, x4
    eor x7, x7, x5
    and x8, x2, x3
    eor x7, x7, x8
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x5, x6
    eor x7, x7, x8
    str x7, [x0, #224]
    mov x7, x3
    eor x7, x7, x6
    and x8, x2, x5
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x6
    eor x7, x7, x8
    mvn x7, x7
    str x7, [x0, #56]
    mov x7, x5
    eor x7, x7, x6
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x2, x6
    eor x7, x7, x8
    str x7, [x0, #136]
    mov x7, x6
    and x8, x2, x4
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    str x7, [x0, #216]
    mov x7, x2
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x3, x6
    eor x7, x7, x8
    str x7, [x0, #48]
    ldr x2, [sp, #80]
    ldr x3, [sp, #88]
    ldr x4, [sp, #96]
    ldr x5, [sp, #104]
    ldr x6, [sp, #112]
    mov x7, x3
    eor x7, x7, x4
    eor x7, x7, x5
    and x8, x2, x3
    eor x7, x7, x8
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x5, x6
    eor x7, x7, x8
    str x7, [x0, #128]
    mov x7, x3
    eor x7, x7, x6
    and x8, x2, x5
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x6
    eor x7, x7, x8
    mvn x7, x7
    str x7, [x0, #208]
    mov x7, x5
    eor x7, x7, x6
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x2, x6
    eor x7, x7, x8
    str x7, [x0, #40]
    mov x7, x6
    and x8, x2, x4
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    str x7, [x0, #120]
    mov x7, x2
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x3, x6
    eor x7, x7, x8
    str x7, [x0, #200]
    ldr x2, [sp, #120]
    ldr x3, [sp, #128]
    ldr x4, [sp, #136]
    ldr x5, [sp, #144]
    ldr x6, [sp, #152]
    mov x7, x3
    eor x7, x7, x4
    eor x7, x7, x5
    and x8, x2, x3
    eor x7, x7, x8
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x5, x6
    eor x7, x7, x8
    str x7, [x0, #32]
    mov x7, x3
    eor x7, x7, x6
    and x8, x2, x5
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x6
    eor x7, x7, x8
    mvn x7, x7
    str x7, [x0, #112]
    mov x7, x5
    eor x7, x7, x6
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x2, x6
    eor x7, x7, x8
    str x7, [x0, #192]
    mov x7, x6
    and x8, x2, x4
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    str x7, [x0, #24]
    mov x7, x2
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x3, x6
    eor x7, x7, x8
    str x7, [x0, #104]
    ldr x2, [sp, #160]
    ldr x3, [sp, #168]
    ldr x4, [sp, #176]
    ldr x5, [sp, #184]
    ldr x6, [sp, #192]
    mov x7, x3
    eor x7, x7, x4
    eor x7, x7, x5
    and x8, x2, x3
    eor x7, x7, x8
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x5, x6
    eor x7, x7, x8
    str x7, [x0, #184]
    mov x7, x3
    eor x7, x7, x6
    and x8, x2, x5
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x6
    eor x7, x7, x8
    mvn x7, x7
    str x7, [x0, #16]
    mov x7, x5
    eor x7, x7, x6
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x2, x6
    eor x7, x7, x8
    str x7, [x0, #96]
    mov x7, x6
    and x8, x2, x4
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    str x7, [x0, #176]
    mov x7, x2
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x3, x6
    eor x7, x7, x8
    str x7, [x0, #8]
    ldr x2, [sp, #200]
    ldr x3, [sp, #208]
    ldr x4, [sp, #216]
    ldr x5, [sp, #224]
    ldr x6, [sp, #232]
    mov x7, x3
    eor x7, x7, x4
    eor x7, x7, x5
    and x8, x2, x3
    eor x7, x7, x8
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x5, x6
    eor x7, x7, x8
    str x7, [x0, #88]
    mov x7, x3
    eor x7, x7, x6
    and x8, x2, x5
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x6
    eor x7, x7, x8
    mvn x7, x7
    str x7, [x0, #168]
    mov x7, x5
    eor x7, x7, x6
    and x8, x3, x4
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x2, x6
    eor x7, x7, x8
    str x7, [x0, #0]
    mov x7, x6
    and x8, x2, x4
    eor x7, x7, x8
    and x8, x3, x5
    eor x7, x7, x8
    and x8, x4, x5
    eor x7, x7, x8
    str x7, [x0, #80]
    mov x7, x2
    and x8, x4, x5
    eor x7, x7, x8
    and x8, x3, x6
    eor x7, x7, x8
    str x7, [x0, #160]
#endif
    ldr x2, [x1], #8
    ldr x3, [x0, #0]
    eor x3, x3, x2
    str x3, [x0, #0]
    ldr x2, [x1], #8
    ldr x3, [x0, #8]
    eor x3, x3, x2
    str x3, [x0, #8]
    ldr x2, [x1], #8
    ldr x3, [x0, #16]
    eor x3, x3, x2
    str x3, [x0, #16]
    ldr x2, [x1], #8
    ldr x3, [x0, #24]
    eor x3, x3, x2
    str x3, [x0, #24]
    ldr x2, [x1], #8
    ldr x3, [x0, #32]
    eor x3, x3, x2
    str x3, [x0, #32]
    ldr w2, [sp, #240]
    subs w2, w2, #1
    str w2, [sp, #240]
    b.ne L_taichi_round
    add sp, sp, #256
    ret
.p2align 3
L_taichi_rc:
    .quad 0x1
    .quad 0x4
    .quad 0x8
    .quad 0x40
    .quad 0x2000
    .quad 0x10000000
    .quad 0x800000000000000
    .quad 0x5
    .quad 0xc
    .quad 0x48
    .quad 0x2040
    .quad 0x10002000
    .quad 0x800000010000000
    .quad 0x800000000000005
    .quad 0x9
    .quad 0x44
    .quad 0x2008
    .quad 0x10000040
    .quad 0x800000000002000
    .quad 0x10000005
    .quad 0x80000000000000c
    .quad 0x4d
    .quad 0x204c
    .quad 0x10002048
    .quad 0x800000010002040
    .quad 0x800000010002005
    .quad 0x800000010000009
    .quad 0x800000000000041
    .quad 0x2001
    .quad 0x10000004
    .quad 0x800000000000008
    .quad 0x45
    .quad 0x200c
    .quad 0x10000048
    .quad 0x800000000002040
    .quad 0x10002005
    .quad 0x80000001000000c
    .quad 0x80000000000004d
    .quad 0x2049
    .quad 0x10002044
    .quad 0x800000010002008
    .quad 0x800000010000045
    .quad 0x800000000002009
    .quad 0x10000041
    .quad 0x800000000002004
    .quad 0x1000000d
    .quad 0x80000000000004c
    .quad 0x204d
    .quad 0x1000204c
    .quad 0x800000010002048
    .quad 0x800000010002045
    .quad 0x800000010002009
    .quad 0x800000010000041
    .quad 0x800000000002001
    .quad 0x10000001
    .quad 0x800000000000004
    .quad 0xd
    .quad 0x4c
    .quad 0x2048
    .quad 0x10002040
    .quad 0x800000010002000
    .quad 0x800000010000005
    .quad 0x800000000000009
    .quad 0x41
    .quad 0x2004
    .quad 0x10000008
    .quad 0x800000000000040
    .quad 0x2005
    .quad 0x1000000c
    .quad 0x800000000000048
    .quad 0x2045
    .quad 0x1000200c
    .quad 0x800000010000048
    .quad 0x800000000002045
    .quad 0x10002009
    .quad 0x800000010000044
    .quad 0x80000000000200d
    .quad 0x10000049
    .quad 0x800000000002044
    .quad 0x1000200d
    .quad 0x80000001000004c
    .quad 0x80000000000204d
    .quad 0x10002049
    .quad 0x800000010002044
    .quad 0x80000001000200d
    .quad 0x800000010000049
    .quad 0x800000000002041
    .quad 0x10002001
    .quad 0x800000010000004
    .quad 0x80000000000000d
    .quad 0x49
    .quad 0x2044
    .quad 0x10002008
    .quad 0x800000010000040
    .quad 0x800000000002005
    .quad 0x10000009
    .quad 0x800000000000044
    .quad 0x200d
    .quad 0x1000004c
    .quad 0x800000000002048
    .quad 0x10002045
    .quad 0x80000001000200c
    .quad 0x80000001000004d
    .quad 0x800000000002049
    .quad 0x10002041
    .quad 0x800000010002004
    .quad 0x80000001000000d
    .quad 0x800000000000049
    .quad 0x2041
    .quad 0x10002004
    .quad 0x800000010000008
    .quad 0x800000000000045
    .quad 0x2009
    .quad 0x10000044
    .quad 0x800000000002008
    .quad 0x10000045
    .quad 0x80000000000200c
    .quad 0x1000004d
    .quad 0x80000000000204c
    .quad 0x1000204d
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
