/* Native AES round: AESE with zero, AESMC, then post-round XOR. */
#ifdef __APPLE__
#define FN _garnet_aes_lanes
#else
#define FN garnet_aes_lanes
#endif
.text
.p2align 4
.globl FN
FN:
    ldr q6, [x1]
    movi v7.16b, #0
    mov w2, #4
1:
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    aese v0.16b, v7.16b
    aese v1.16b, v7.16b
    aese v2.16b, v7.16b
    aese v3.16b, v7.16b
    aesmc v0.16b, v0.16b
    aesmc v1.16b, v1.16b
    aesmc v2.16b, v2.16b
    aesmc v3.16b, v3.16b
    eor v0.16b, v0.16b, v6.16b
    eor v1.16b, v1.16b, v6.16b
    eor v2.16b, v2.16b, v6.16b
    eor v3.16b, v3.16b, v6.16b
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    add x0, x0, #64
    subs w2, w2, #1
    b.ne 1b
    ret
/* Native AES round: AESE with zero, AESMC, then post-round XOR. */
#ifdef __APPLE__
#undef FN
#define FN _garnet_round
#else
#undef FN
#define FN garnet_round
#endif
.text
.p2align 4
.globl FN
FN:
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q16, [x0, #128]
    ldr q17, [x0, #144]
    ldr q18, [x0, #160]
    ldr q19, [x0, #176]
    ldr q20, [x0, #192]
    ldr q21, [x0, #208]
    ldr q22, [x0, #224]
    ldr q23, [x0, #240]
    ldr q24, [x1]
    movi v25.16b, #0
    aese v0.16b, v25.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v24.16b
    aese v1.16b, v25.16b
    aesmc v1.16b, v1.16b
    eor v1.16b, v1.16b, v24.16b
    aese v2.16b, v25.16b
    aesmc v2.16b, v2.16b
    eor v2.16b, v2.16b, v24.16b
    aese v3.16b, v25.16b
    aesmc v3.16b, v3.16b
    eor v3.16b, v3.16b, v24.16b
    aese v4.16b, v25.16b
    aesmc v4.16b, v4.16b
    eor v4.16b, v4.16b, v24.16b
    aese v5.16b, v25.16b
    aesmc v5.16b, v5.16b
    eor v5.16b, v5.16b, v24.16b
    aese v6.16b, v25.16b
    aesmc v6.16b, v6.16b
    eor v6.16b, v6.16b, v24.16b
    aese v7.16b, v25.16b
    aesmc v7.16b, v7.16b
    eor v7.16b, v7.16b, v24.16b
    aese v16.16b, v25.16b
    aesmc v16.16b, v16.16b
    eor v16.16b, v16.16b, v24.16b
    aese v17.16b, v25.16b
    aesmc v17.16b, v17.16b
    eor v17.16b, v17.16b, v24.16b
    aese v18.16b, v25.16b
    aesmc v18.16b, v18.16b
    eor v18.16b, v18.16b, v24.16b
    aese v19.16b, v25.16b
    aesmc v19.16b, v19.16b
    eor v19.16b, v19.16b, v24.16b
    aese v20.16b, v25.16b
    aesmc v20.16b, v20.16b
    eor v20.16b, v20.16b, v24.16b
    aese v21.16b, v25.16b
    aesmc v21.16b, v21.16b
    eor v21.16b, v21.16b, v24.16b
    aese v22.16b, v25.16b
    aesmc v22.16b, v22.16b
    eor v22.16b, v22.16b, v24.16b
    aese v23.16b, v25.16b
    aesmc v23.16b, v23.16b
    eor v23.16b, v23.16b, v24.16b
    mov x3, #0x87
    fmov d30, x3
    mov x3, #1
    ins v30.d[1], x3
    eor3 v24.16b, v0.16b, v4.16b, v16.16b
    eor v24.16b, v24.16b, v20.16b
    eor v25.16b, v0.16b, v4.16b
    eor v26.16b, v4.16b, v16.16b
    eor v27.16b, v16.16b, v20.16b
    eor v28.16b, v20.16b, v0.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v0.16b, v25.16b, v0.16b, v24.16b
    eor3 v4.16b, v26.16b, v4.16b, v24.16b
    eor3 v16.16b, v27.16b, v16.16b, v24.16b
    eor3 v20.16b, v28.16b, v20.16b, v24.16b
    eor3 v24.16b, v1.16b, v5.16b, v17.16b
    eor v24.16b, v24.16b, v21.16b
    eor v25.16b, v1.16b, v5.16b
    eor v26.16b, v5.16b, v17.16b
    eor v27.16b, v17.16b, v21.16b
    eor v28.16b, v21.16b, v1.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v1.16b, v25.16b, v1.16b, v24.16b
    eor3 v5.16b, v26.16b, v5.16b, v24.16b
    eor3 v17.16b, v27.16b, v17.16b, v24.16b
    eor3 v21.16b, v28.16b, v21.16b, v24.16b
    eor3 v24.16b, v2.16b, v6.16b, v18.16b
    eor v24.16b, v24.16b, v22.16b
    eor v25.16b, v2.16b, v6.16b
    eor v26.16b, v6.16b, v18.16b
    eor v27.16b, v18.16b, v22.16b
    eor v28.16b, v22.16b, v2.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v2.16b, v25.16b, v2.16b, v24.16b
    eor3 v6.16b, v26.16b, v6.16b, v24.16b
    eor3 v18.16b, v27.16b, v18.16b, v24.16b
    eor3 v22.16b, v28.16b, v22.16b, v24.16b
    eor3 v24.16b, v3.16b, v7.16b, v19.16b
    eor v24.16b, v24.16b, v23.16b
    eor v25.16b, v3.16b, v7.16b
    eor v26.16b, v7.16b, v19.16b
    eor v27.16b, v19.16b, v23.16b
    eor v28.16b, v23.16b, v3.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v3.16b, v25.16b, v3.16b, v24.16b
    eor3 v7.16b, v26.16b, v7.16b, v24.16b
    eor3 v19.16b, v27.16b, v19.16b, v24.16b
    eor3 v23.16b, v28.16b, v23.16b, v24.16b
    ldr d24, [x2]
    ldr d25, [x2, #8]
    ldr d26, [x2, #16]
    eor v7.16b, v7.16b, v24.16b
    eor v19.16b, v19.16b, v25.16b
    eor v23.16b, v23.16b, v26.16b
    mov x3, #0x8005
    movk x3, #0x2000, lsl #16
    fmov d30, x3
    mov x3, #1
    ins v30.d[1], x3
    eor3 v24.16b, v0.16b, v5.16b, v18.16b
    eor v24.16b, v24.16b, v23.16b
    eor v25.16b, v0.16b, v5.16b
    eor v26.16b, v5.16b, v18.16b
    eor v27.16b, v18.16b, v23.16b
    eor v28.16b, v23.16b, v0.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v0.16b, v25.16b, v0.16b, v24.16b
    eor3 v5.16b, v26.16b, v5.16b, v24.16b
    eor3 v18.16b, v27.16b, v18.16b, v24.16b
    eor3 v23.16b, v28.16b, v23.16b, v24.16b
    eor3 v24.16b, v1.16b, v6.16b, v19.16b
    eor v24.16b, v24.16b, v20.16b
    eor v25.16b, v1.16b, v6.16b
    eor v26.16b, v6.16b, v19.16b
    eor v27.16b, v19.16b, v20.16b
    eor v28.16b, v20.16b, v1.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v1.16b, v25.16b, v1.16b, v24.16b
    eor3 v6.16b, v26.16b, v6.16b, v24.16b
    eor3 v19.16b, v27.16b, v19.16b, v24.16b
    eor3 v20.16b, v28.16b, v20.16b, v24.16b
    eor3 v24.16b, v2.16b, v7.16b, v16.16b
    eor v24.16b, v24.16b, v21.16b
    eor v25.16b, v2.16b, v7.16b
    eor v26.16b, v7.16b, v16.16b
    eor v27.16b, v16.16b, v21.16b
    eor v28.16b, v21.16b, v2.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v2.16b, v25.16b, v2.16b, v24.16b
    eor3 v7.16b, v26.16b, v7.16b, v24.16b
    eor3 v16.16b, v27.16b, v16.16b, v24.16b
    eor3 v21.16b, v28.16b, v21.16b, v24.16b
    eor3 v24.16b, v3.16b, v4.16b, v17.16b
    eor v24.16b, v24.16b, v22.16b
    eor v25.16b, v3.16b, v4.16b
    eor v26.16b, v4.16b, v17.16b
    eor v27.16b, v17.16b, v22.16b
    eor v28.16b, v22.16b, v3.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v3.16b, v25.16b, v3.16b, v24.16b
    eor3 v4.16b, v26.16b, v4.16b, v24.16b
    eor3 v17.16b, v27.16b, v17.16b, v24.16b
    eor3 v22.16b, v28.16b, v22.16b, v24.16b
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    str q16, [x0, #128]
    str q17, [x0, #144]
    str q18, [x0, #160]
    str q19, [x0, #176]
    str q20, [x0, #192]
    str q21, [x0, #208]
    str q22, [x0, #224]
    str q23, [x0, #240]
    ret
/* Native AES round: AESE with zero, AESMC, then post-round XOR. */
#ifdef __APPLE__
#undef FN
#define FN _garnet_many
#else
#undef FN
#define FN garnet_many
#endif
.text
.p2align 4
.globl FN
FN:
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q16, [x0, #128]
    ldr q17, [x0, #144]
    ldr q18, [x0, #160]
    ldr q19, [x0, #176]
    ldr q20, [x0, #192]
    ldr q21, [x0, #208]
    ldr q22, [x0, #224]
    ldr q23, [x0, #240]
    cmp w4, #48
    cset x6, eq
    lsl x6, x6, #3
    add x6, x6, #8
    lsl x7, x6, #1
1:
    ldr q24, [x1]
    movi v25.16b, #0
    aese v0.16b, v25.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v24.16b
    aese v1.16b, v25.16b
    aesmc v1.16b, v1.16b
    eor v1.16b, v1.16b, v24.16b
    aese v2.16b, v25.16b
    aesmc v2.16b, v2.16b
    eor v2.16b, v2.16b, v24.16b
    aese v3.16b, v25.16b
    aesmc v3.16b, v3.16b
    eor v3.16b, v3.16b, v24.16b
    aese v4.16b, v25.16b
    aesmc v4.16b, v4.16b
    eor v4.16b, v4.16b, v24.16b
    aese v5.16b, v25.16b
    aesmc v5.16b, v5.16b
    eor v5.16b, v5.16b, v24.16b
    aese v6.16b, v25.16b
    aesmc v6.16b, v6.16b
    eor v6.16b, v6.16b, v24.16b
    aese v7.16b, v25.16b
    aesmc v7.16b, v7.16b
    eor v7.16b, v7.16b, v24.16b
    aese v16.16b, v25.16b
    aesmc v16.16b, v16.16b
    eor v16.16b, v16.16b, v24.16b
    aese v17.16b, v25.16b
    aesmc v17.16b, v17.16b
    eor v17.16b, v17.16b, v24.16b
    aese v18.16b, v25.16b
    aesmc v18.16b, v18.16b
    eor v18.16b, v18.16b, v24.16b
    aese v19.16b, v25.16b
    aesmc v19.16b, v19.16b
    eor v19.16b, v19.16b, v24.16b
    aese v20.16b, v25.16b
    aesmc v20.16b, v20.16b
    eor v20.16b, v20.16b, v24.16b
    aese v21.16b, v25.16b
    aesmc v21.16b, v21.16b
    eor v21.16b, v21.16b, v24.16b
    aese v22.16b, v25.16b
    aesmc v22.16b, v22.16b
    eor v22.16b, v22.16b, v24.16b
    aese v23.16b, v25.16b
    aesmc v23.16b, v23.16b
    eor v23.16b, v23.16b, v24.16b
    mov x5, #0x87
    fmov d30, x5
    mov x5, #1
    ins v30.d[1], x5
    eor3 v24.16b, v0.16b, v4.16b, v16.16b
    eor v24.16b, v24.16b, v20.16b
    eor v25.16b, v0.16b, v4.16b
    eor v26.16b, v4.16b, v16.16b
    eor v27.16b, v16.16b, v20.16b
    eor v28.16b, v20.16b, v0.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v0.16b, v25.16b, v0.16b, v24.16b
    eor3 v4.16b, v26.16b, v4.16b, v24.16b
    eor3 v16.16b, v27.16b, v16.16b, v24.16b
    eor3 v20.16b, v28.16b, v20.16b, v24.16b
    eor3 v24.16b, v1.16b, v5.16b, v17.16b
    eor v24.16b, v24.16b, v21.16b
    eor v25.16b, v1.16b, v5.16b
    eor v26.16b, v5.16b, v17.16b
    eor v27.16b, v17.16b, v21.16b
    eor v28.16b, v21.16b, v1.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v1.16b, v25.16b, v1.16b, v24.16b
    eor3 v5.16b, v26.16b, v5.16b, v24.16b
    eor3 v17.16b, v27.16b, v17.16b, v24.16b
    eor3 v21.16b, v28.16b, v21.16b, v24.16b
    eor3 v24.16b, v2.16b, v6.16b, v18.16b
    eor v24.16b, v24.16b, v22.16b
    eor v25.16b, v2.16b, v6.16b
    eor v26.16b, v6.16b, v18.16b
    eor v27.16b, v18.16b, v22.16b
    eor v28.16b, v22.16b, v2.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v2.16b, v25.16b, v2.16b, v24.16b
    eor3 v6.16b, v26.16b, v6.16b, v24.16b
    eor3 v18.16b, v27.16b, v18.16b, v24.16b
    eor3 v22.16b, v28.16b, v22.16b, v24.16b
    eor3 v24.16b, v3.16b, v7.16b, v19.16b
    eor v24.16b, v24.16b, v23.16b
    eor v25.16b, v3.16b, v7.16b
    eor v26.16b, v7.16b, v19.16b
    eor v27.16b, v19.16b, v23.16b
    eor v28.16b, v23.16b, v3.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v3.16b, v25.16b, v3.16b, v24.16b
    eor3 v7.16b, v26.16b, v7.16b, v24.16b
    eor3 v19.16b, v27.16b, v19.16b, v24.16b
    eor3 v23.16b, v28.16b, v23.16b, v24.16b
    ldr d24, [x2]
    ldr d25, [x2, x6]
    ldr d26, [x2, x7]
    eor v7.16b, v7.16b, v24.16b
    eor v19.16b, v19.16b, v25.16b
    eor v23.16b, v23.16b, v26.16b
    mov x5, #0x8005
    movk x5, #0x2000, lsl #16
    fmov d30, x5
    mov x5, #1
    ins v30.d[1], x5
    eor3 v24.16b, v0.16b, v5.16b, v18.16b
    eor v24.16b, v24.16b, v23.16b
    eor v25.16b, v0.16b, v5.16b
    eor v26.16b, v5.16b, v18.16b
    eor v27.16b, v18.16b, v23.16b
    eor v28.16b, v23.16b, v0.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v0.16b, v25.16b, v0.16b, v24.16b
    eor3 v5.16b, v26.16b, v5.16b, v24.16b
    eor3 v18.16b, v27.16b, v18.16b, v24.16b
    eor3 v23.16b, v28.16b, v23.16b, v24.16b
    eor3 v24.16b, v1.16b, v6.16b, v19.16b
    eor v24.16b, v24.16b, v20.16b
    eor v25.16b, v1.16b, v6.16b
    eor v26.16b, v6.16b, v19.16b
    eor v27.16b, v19.16b, v20.16b
    eor v28.16b, v20.16b, v1.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v1.16b, v25.16b, v1.16b, v24.16b
    eor3 v6.16b, v26.16b, v6.16b, v24.16b
    eor3 v19.16b, v27.16b, v19.16b, v24.16b
    eor3 v20.16b, v28.16b, v20.16b, v24.16b
    eor3 v24.16b, v2.16b, v7.16b, v16.16b
    eor v24.16b, v24.16b, v21.16b
    eor v25.16b, v2.16b, v7.16b
    eor v26.16b, v7.16b, v16.16b
    eor v27.16b, v16.16b, v21.16b
    eor v28.16b, v21.16b, v2.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v2.16b, v25.16b, v2.16b, v24.16b
    eor3 v7.16b, v26.16b, v7.16b, v24.16b
    eor3 v16.16b, v27.16b, v16.16b, v24.16b
    eor3 v21.16b, v28.16b, v21.16b, v24.16b
    eor3 v24.16b, v3.16b, v4.16b, v17.16b
    eor v24.16b, v24.16b, v22.16b
    eor v25.16b, v3.16b, v4.16b
    eor v26.16b, v4.16b, v17.16b
    eor v27.16b, v17.16b, v22.16b
    eor v28.16b, v22.16b, v3.16b
    sshr v31.2d, v25.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v25.2d, v25.2d, #1
    eor v25.16b, v25.16b, v31.16b
    sshr v31.2d, v26.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v26.2d, v26.2d, #1
    eor v26.16b, v26.16b, v31.16b
    sshr v31.2d, v27.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v27.2d, v27.2d, #1
    eor v27.16b, v27.16b, v31.16b
    sshr v31.2d, v28.2d, #63
    ext v31.16b, v31.16b, v31.16b, #8
    and v31.16b, v31.16b, v30.16b
    shl v28.2d, v28.2d, #1
    eor v28.16b, v28.16b, v31.16b
    eor3 v3.16b, v25.16b, v3.16b, v24.16b
    eor3 v4.16b, v26.16b, v4.16b, v24.16b
    eor3 v17.16b, v27.16b, v17.16b, v24.16b
    eor3 v22.16b, v28.16b, v22.16b, v24.16b
    add x2, x2, x4
    subs w3, w3, #1
    b.ne 1b
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    str q16, [x0, #128]
    str q17, [x0, #144]
    str q18, [x0, #160]
    str q19, [x0, #176]
    str q20, [x0, #192]
    str q21, [x0, #208]
    str q22, [x0, #224]
    str q23, [x0, #240]
    ret
