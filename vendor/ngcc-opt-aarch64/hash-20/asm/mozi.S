/* Generated fixed-layout NEON core; no SVE or streaming mode. */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text
.p2align 4
.globl FN(pqf_mozi)
FN(pqf_mozi):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q8, [x0, #128]
    ldr q9, [x0, #144]
    ldr q10, [x0, #160]
    ldr q11, [x0, #176]
    ldr q12, [x0, #192]
    ldr q13, [x0, #208]
    ldr q14, [x0, #224]
    ldr q15, [x0, #240]
    mov x5, x2
    cbz w1, .Lmozi_done
    mov w2, #0
.Lmozi_cycle:
    and v24.16b, v12.16b, v8.16b
    eor v24.16b, v24.16b, v4.16b
    orr v25.16b, v8.16b, v4.16b
    eor v25.16b, v25.16b, v0.16b
    and v26.16b, v24.16b, v0.16b
    eor v26.16b, v26.16b, v12.16b
    and v27.16b, v25.16b, v12.16b
    eor v27.16b, v27.16b, v8.16b
    mov v0.16b, v26.16b
    mov v4.16b, v25.16b
    mov v8.16b, v27.16b
    mov v12.16b, v24.16b
    and v24.16b, v13.16b, v9.16b
    eor v24.16b, v24.16b, v5.16b
    orr v25.16b, v9.16b, v5.16b
    eor v25.16b, v25.16b, v1.16b
    and v26.16b, v24.16b, v1.16b
    eor v26.16b, v26.16b, v13.16b
    and v27.16b, v25.16b, v13.16b
    eor v27.16b, v27.16b, v9.16b
    mov v1.16b, v26.16b
    mov v5.16b, v25.16b
    mov v9.16b, v27.16b
    mov v13.16b, v24.16b
    and v24.16b, v14.16b, v10.16b
    eor v24.16b, v24.16b, v6.16b
    orr v25.16b, v10.16b, v6.16b
    eor v25.16b, v25.16b, v2.16b
    and v26.16b, v24.16b, v2.16b
    eor v26.16b, v26.16b, v14.16b
    and v27.16b, v25.16b, v14.16b
    eor v27.16b, v27.16b, v10.16b
    mov v2.16b, v26.16b
    mov v6.16b, v25.16b
    mov v10.16b, v27.16b
    mov v14.16b, v24.16b
    and v24.16b, v15.16b, v11.16b
    eor v24.16b, v24.16b, v7.16b
    orr v25.16b, v11.16b, v7.16b
    eor v25.16b, v25.16b, v3.16b
    and v26.16b, v24.16b, v3.16b
    eor v26.16b, v26.16b, v15.16b
    and v27.16b, v25.16b, v15.16b
    eor v27.16b, v27.16b, v11.16b
    mov v3.16b, v26.16b
    mov v7.16b, v25.16b
    mov v11.16b, v27.16b
    mov v15.16b, v24.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    mov v24.16b, v13.16b
    mov v13.16b, v9.16b
    mov v9.16b, v5.16b
    mov v5.16b, v1.16b
    mov v1.16b, v24.16b
    eor v5.16b, v5.16b, v1.16b
    mov v24.16b, v15.16b
    mov v15.16b, v11.16b
    mov v11.16b, v7.16b
    mov v7.16b, v3.16b
    mov v3.16b, v24.16b
    eor v7.16b, v7.16b, v3.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    ext v25.16b, v1.16b, v1.16b, #8
    ushr v24.2d, v1.2d, #14
    shl v25.2d, v25.2d, #50
    orr v1.16b, v24.16b, v25.16b
    ext v25.16b, v5.16b, v5.16b, #8
    ushr v24.2d, v5.2d, #14
    shl v25.2d, v25.2d, #50
    orr v5.16b, v24.16b, v25.16b
    ext v25.16b, v9.16b, v9.16b, #8
    ushr v24.2d, v9.2d, #14
    shl v25.2d, v25.2d, #50
    orr v9.16b, v24.16b, v25.16b
    ext v25.16b, v13.16b, v13.16b, #8
    ushr v24.2d, v13.2d, #14
    shl v25.2d, v25.2d, #50
    orr v13.16b, v24.16b, v25.16b
    ext v25.16b, v2.16b, v2.16b, #8
    ushr v24.2d, v2.2d, #20
    shl v25.2d, v25.2d, #44
    orr v2.16b, v24.16b, v25.16b
    ext v25.16b, v6.16b, v6.16b, #8
    ushr v24.2d, v6.2d, #20
    shl v25.2d, v25.2d, #44
    orr v6.16b, v24.16b, v25.16b
    ext v25.16b, v10.16b, v10.16b, #8
    ushr v24.2d, v10.2d, #20
    shl v25.2d, v25.2d, #44
    orr v10.16b, v24.16b, v25.16b
    ext v25.16b, v14.16b, v14.16b, #8
    ushr v24.2d, v14.2d, #20
    shl v25.2d, v25.2d, #44
    orr v14.16b, v24.16b, v25.16b
    ext v25.16b, v3.16b, v3.16b, #8
    ushr v24.2d, v3.2d, #22
    shl v25.2d, v25.2d, #42
    orr v3.16b, v24.16b, v25.16b
    ext v25.16b, v7.16b, v7.16b, #8
    ushr v24.2d, v7.2d, #22
    shl v25.2d, v25.2d, #42
    orr v7.16b, v24.16b, v25.16b
    ext v25.16b, v11.16b, v11.16b, #8
    ushr v24.2d, v11.2d, #22
    shl v25.2d, v25.2d, #42
    orr v11.16b, v24.16b, v25.16b
    ext v25.16b, v15.16b, v15.16b, #8
    ushr v24.2d, v15.2d, #22
    shl v25.2d, v25.2d, #42
    orr v15.16b, v24.16b, v25.16b
    ldr x3, [x5, x2, lsl #3]
    fmov d24, x3
    eor v15.16b, v15.16b, v24.16b
    add w2, w2, #1
    cmp w2, w1
    b.ge .Lmozi_done
    and v24.16b, v12.16b, v8.16b
    eor v24.16b, v24.16b, v4.16b
    orr v25.16b, v8.16b, v4.16b
    eor v25.16b, v25.16b, v0.16b
    and v26.16b, v24.16b, v0.16b
    eor v26.16b, v26.16b, v12.16b
    and v27.16b, v25.16b, v12.16b
    eor v27.16b, v27.16b, v8.16b
    mov v0.16b, v26.16b
    mov v4.16b, v25.16b
    mov v8.16b, v27.16b
    mov v12.16b, v24.16b
    and v24.16b, v13.16b, v9.16b
    eor v24.16b, v24.16b, v5.16b
    orr v25.16b, v9.16b, v5.16b
    eor v25.16b, v25.16b, v1.16b
    and v26.16b, v24.16b, v1.16b
    eor v26.16b, v26.16b, v13.16b
    and v27.16b, v25.16b, v13.16b
    eor v27.16b, v27.16b, v9.16b
    mov v1.16b, v26.16b
    mov v5.16b, v25.16b
    mov v9.16b, v27.16b
    mov v13.16b, v24.16b
    and v24.16b, v14.16b, v10.16b
    eor v24.16b, v24.16b, v6.16b
    orr v25.16b, v10.16b, v6.16b
    eor v25.16b, v25.16b, v2.16b
    and v26.16b, v24.16b, v2.16b
    eor v26.16b, v26.16b, v14.16b
    and v27.16b, v25.16b, v14.16b
    eor v27.16b, v27.16b, v10.16b
    mov v2.16b, v26.16b
    mov v6.16b, v25.16b
    mov v10.16b, v27.16b
    mov v14.16b, v24.16b
    and v24.16b, v15.16b, v11.16b
    eor v24.16b, v24.16b, v7.16b
    orr v25.16b, v11.16b, v7.16b
    eor v25.16b, v25.16b, v3.16b
    and v26.16b, v24.16b, v3.16b
    eor v26.16b, v26.16b, v15.16b
    and v27.16b, v25.16b, v15.16b
    eor v27.16b, v27.16b, v11.16b
    mov v3.16b, v26.16b
    mov v7.16b, v25.16b
    mov v11.16b, v27.16b
    mov v15.16b, v24.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    mov v24.16b, v13.16b
    mov v13.16b, v9.16b
    mov v9.16b, v5.16b
    mov v5.16b, v1.16b
    mov v1.16b, v24.16b
    eor v5.16b, v5.16b, v1.16b
    mov v24.16b, v15.16b
    mov v15.16b, v11.16b
    mov v11.16b, v7.16b
    mov v7.16b, v3.16b
    mov v3.16b, v24.16b
    eor v7.16b, v7.16b, v3.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    ext v25.16b, v1.16b, v1.16b, #8
    ushr v24.2d, v1.2d, #13
    shl v25.2d, v25.2d, #51
    orr v1.16b, v24.16b, v25.16b
    ext v25.16b, v5.16b, v5.16b, #8
    ushr v24.2d, v5.2d, #13
    shl v25.2d, v25.2d, #51
    orr v5.16b, v24.16b, v25.16b
    ext v25.16b, v9.16b, v9.16b, #8
    ushr v24.2d, v9.2d, #13
    shl v25.2d, v25.2d, #51
    orr v9.16b, v24.16b, v25.16b
    ext v25.16b, v13.16b, v13.16b, #8
    ushr v24.2d, v13.2d, #13
    shl v25.2d, v25.2d, #51
    orr v13.16b, v24.16b, v25.16b
    ext v2.16b, v2.16b, v2.16b, #8
    ext v25.16b, v2.16b, v2.16b, #8
    ushr v24.2d, v2.2d, #4
    shl v25.2d, v25.2d, #60
    orr v2.16b, v24.16b, v25.16b
    ext v6.16b, v6.16b, v6.16b, #8
    ext v25.16b, v6.16b, v6.16b, #8
    ushr v24.2d, v6.2d, #4
    shl v25.2d, v25.2d, #60
    orr v6.16b, v24.16b, v25.16b
    ext v10.16b, v10.16b, v10.16b, #8
    ext v25.16b, v10.16b, v10.16b, #8
    ushr v24.2d, v10.2d, #4
    shl v25.2d, v25.2d, #60
    orr v10.16b, v24.16b, v25.16b
    ext v14.16b, v14.16b, v14.16b, #8
    ext v25.16b, v14.16b, v14.16b, #8
    ushr v24.2d, v14.2d, #4
    shl v25.2d, v25.2d, #60
    orr v14.16b, v24.16b, v25.16b
    ext v3.16b, v3.16b, v3.16b, #8
    ext v25.16b, v3.16b, v3.16b, #8
    ushr v24.2d, v3.2d, #27
    shl v25.2d, v25.2d, #37
    orr v3.16b, v24.16b, v25.16b
    ext v7.16b, v7.16b, v7.16b, #8
    ext v25.16b, v7.16b, v7.16b, #8
    ushr v24.2d, v7.2d, #27
    shl v25.2d, v25.2d, #37
    orr v7.16b, v24.16b, v25.16b
    ext v11.16b, v11.16b, v11.16b, #8
    ext v25.16b, v11.16b, v11.16b, #8
    ushr v24.2d, v11.2d, #27
    shl v25.2d, v25.2d, #37
    orr v11.16b, v24.16b, v25.16b
    ext v15.16b, v15.16b, v15.16b, #8
    ext v25.16b, v15.16b, v15.16b, #8
    ushr v24.2d, v15.2d, #27
    shl v25.2d, v25.2d, #37
    orr v15.16b, v24.16b, v25.16b
    ldr x3, [x5, x2, lsl #3]
    fmov d24, x3
    eor v15.16b, v15.16b, v24.16b
    add w2, w2, #1
    cmp w2, w1
    b.ge .Lmozi_done
    and v24.16b, v12.16b, v8.16b
    eor v24.16b, v24.16b, v4.16b
    orr v25.16b, v8.16b, v4.16b
    eor v25.16b, v25.16b, v0.16b
    and v26.16b, v24.16b, v0.16b
    eor v26.16b, v26.16b, v12.16b
    and v27.16b, v25.16b, v12.16b
    eor v27.16b, v27.16b, v8.16b
    mov v0.16b, v26.16b
    mov v4.16b, v25.16b
    mov v8.16b, v27.16b
    mov v12.16b, v24.16b
    and v24.16b, v13.16b, v9.16b
    eor v24.16b, v24.16b, v5.16b
    orr v25.16b, v9.16b, v5.16b
    eor v25.16b, v25.16b, v1.16b
    and v26.16b, v24.16b, v1.16b
    eor v26.16b, v26.16b, v13.16b
    and v27.16b, v25.16b, v13.16b
    eor v27.16b, v27.16b, v9.16b
    mov v1.16b, v26.16b
    mov v5.16b, v25.16b
    mov v9.16b, v27.16b
    mov v13.16b, v24.16b
    and v24.16b, v14.16b, v10.16b
    eor v24.16b, v24.16b, v6.16b
    orr v25.16b, v10.16b, v6.16b
    eor v25.16b, v25.16b, v2.16b
    and v26.16b, v24.16b, v2.16b
    eor v26.16b, v26.16b, v14.16b
    and v27.16b, v25.16b, v14.16b
    eor v27.16b, v27.16b, v10.16b
    mov v2.16b, v26.16b
    mov v6.16b, v25.16b
    mov v10.16b, v27.16b
    mov v14.16b, v24.16b
    and v24.16b, v15.16b, v11.16b
    eor v24.16b, v24.16b, v7.16b
    orr v25.16b, v11.16b, v7.16b
    eor v25.16b, v25.16b, v3.16b
    and v26.16b, v24.16b, v3.16b
    eor v26.16b, v26.16b, v15.16b
    and v27.16b, v25.16b, v15.16b
    eor v27.16b, v27.16b, v11.16b
    mov v3.16b, v26.16b
    mov v7.16b, v25.16b
    mov v11.16b, v27.16b
    mov v15.16b, v24.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    mov v24.16b, v13.16b
    mov v13.16b, v9.16b
    mov v9.16b, v5.16b
    mov v5.16b, v1.16b
    mov v1.16b, v24.16b
    eor v5.16b, v5.16b, v1.16b
    mov v24.16b, v15.16b
    mov v15.16b, v11.16b
    mov v11.16b, v7.16b
    mov v7.16b, v3.16b
    mov v3.16b, v24.16b
    eor v7.16b, v7.16b, v3.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    ext v25.16b, v1.16b, v1.16b, #8
    ushr v24.2d, v1.2d, #27
    shl v25.2d, v25.2d, #37
    orr v1.16b, v24.16b, v25.16b
    ext v25.16b, v5.16b, v5.16b, #8
    ushr v24.2d, v5.2d, #27
    shl v25.2d, v25.2d, #37
    orr v5.16b, v24.16b, v25.16b
    ext v25.16b, v9.16b, v9.16b, #8
    ushr v24.2d, v9.2d, #27
    shl v25.2d, v25.2d, #37
    orr v9.16b, v24.16b, v25.16b
    ext v25.16b, v13.16b, v13.16b, #8
    ushr v24.2d, v13.2d, #27
    shl v25.2d, v25.2d, #37
    orr v13.16b, v24.16b, v25.16b
    ext v25.16b, v2.16b, v2.16b, #8
    ushr v24.2d, v2.2d, #42
    shl v25.2d, v25.2d, #22
    orr v2.16b, v24.16b, v25.16b
    ext v25.16b, v6.16b, v6.16b, #8
    ushr v24.2d, v6.2d, #42
    shl v25.2d, v25.2d, #22
    orr v6.16b, v24.16b, v25.16b
    ext v25.16b, v10.16b, v10.16b, #8
    ushr v24.2d, v10.2d, #42
    shl v25.2d, v25.2d, #22
    orr v10.16b, v24.16b, v25.16b
    ext v25.16b, v14.16b, v14.16b, #8
    ushr v24.2d, v14.2d, #42
    shl v25.2d, v25.2d, #22
    orr v14.16b, v24.16b, v25.16b
    ext v3.16b, v3.16b, v3.16b, #8
    ext v25.16b, v3.16b, v3.16b, #8
    ushr v24.2d, v3.2d, #42
    shl v25.2d, v25.2d, #22
    orr v3.16b, v24.16b, v25.16b
    ext v7.16b, v7.16b, v7.16b, #8
    ext v25.16b, v7.16b, v7.16b, #8
    ushr v24.2d, v7.2d, #42
    shl v25.2d, v25.2d, #22
    orr v7.16b, v24.16b, v25.16b
    ext v11.16b, v11.16b, v11.16b, #8
    ext v25.16b, v11.16b, v11.16b, #8
    ushr v24.2d, v11.2d, #42
    shl v25.2d, v25.2d, #22
    orr v11.16b, v24.16b, v25.16b
    ext v15.16b, v15.16b, v15.16b, #8
    ext v25.16b, v15.16b, v15.16b, #8
    ushr v24.2d, v15.2d, #42
    shl v25.2d, v25.2d, #22
    orr v15.16b, v24.16b, v25.16b
    ldr x3, [x5, x2, lsl #3]
    fmov d24, x3
    eor v15.16b, v15.16b, v24.16b
    add w2, w2, #1
    cmp w2, w1
    b.ge .Lmozi_done
    and v24.16b, v12.16b, v8.16b
    eor v24.16b, v24.16b, v4.16b
    orr v25.16b, v8.16b, v4.16b
    eor v25.16b, v25.16b, v0.16b
    and v26.16b, v24.16b, v0.16b
    eor v26.16b, v26.16b, v12.16b
    and v27.16b, v25.16b, v12.16b
    eor v27.16b, v27.16b, v8.16b
    mov v0.16b, v26.16b
    mov v4.16b, v25.16b
    mov v8.16b, v27.16b
    mov v12.16b, v24.16b
    and v24.16b, v13.16b, v9.16b
    eor v24.16b, v24.16b, v5.16b
    orr v25.16b, v9.16b, v5.16b
    eor v25.16b, v25.16b, v1.16b
    and v26.16b, v24.16b, v1.16b
    eor v26.16b, v26.16b, v13.16b
    and v27.16b, v25.16b, v13.16b
    eor v27.16b, v27.16b, v9.16b
    mov v1.16b, v26.16b
    mov v5.16b, v25.16b
    mov v9.16b, v27.16b
    mov v13.16b, v24.16b
    and v24.16b, v14.16b, v10.16b
    eor v24.16b, v24.16b, v6.16b
    orr v25.16b, v10.16b, v6.16b
    eor v25.16b, v25.16b, v2.16b
    and v26.16b, v24.16b, v2.16b
    eor v26.16b, v26.16b, v14.16b
    and v27.16b, v25.16b, v14.16b
    eor v27.16b, v27.16b, v10.16b
    mov v2.16b, v26.16b
    mov v6.16b, v25.16b
    mov v10.16b, v27.16b
    mov v14.16b, v24.16b
    and v24.16b, v15.16b, v11.16b
    eor v24.16b, v24.16b, v7.16b
    orr v25.16b, v11.16b, v7.16b
    eor v25.16b, v25.16b, v3.16b
    and v26.16b, v24.16b, v3.16b
    eor v26.16b, v26.16b, v15.16b
    and v27.16b, v25.16b, v15.16b
    eor v27.16b, v27.16b, v11.16b
    mov v3.16b, v26.16b
    mov v7.16b, v25.16b
    mov v11.16b, v27.16b
    mov v15.16b, v24.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    mov v24.16b, v13.16b
    mov v13.16b, v9.16b
    mov v9.16b, v5.16b
    mov v5.16b, v1.16b
    mov v1.16b, v24.16b
    eor v5.16b, v5.16b, v1.16b
    mov v24.16b, v15.16b
    mov v15.16b, v11.16b
    mov v11.16b, v7.16b
    mov v7.16b, v3.16b
    mov v3.16b, v24.16b
    eor v7.16b, v7.16b, v3.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v12.16b
    mov v12.16b, v8.16b
    mov v8.16b, v4.16b
    mov v4.16b, v0.16b
    mov v0.16b, v24.16b
    eor v4.16b, v4.16b, v0.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    mov v24.16b, v14.16b
    mov v14.16b, v10.16b
    mov v10.16b, v6.16b
    mov v6.16b, v2.16b
    mov v2.16b, v24.16b
    eor v6.16b, v6.16b, v2.16b
    eor v2.16b, v2.16b, v3.16b
    eor v6.16b, v6.16b, v7.16b
    eor v10.16b, v10.16b, v11.16b
    eor v14.16b, v14.16b, v15.16b
    eor v0.16b, v0.16b, v1.16b
    eor v4.16b, v4.16b, v5.16b
    eor v8.16b, v8.16b, v9.16b
    eor v12.16b, v12.16b, v13.16b
    eor v1.16b, v1.16b, v2.16b
    eor v5.16b, v5.16b, v6.16b
    eor v9.16b, v9.16b, v10.16b
    eor v13.16b, v13.16b, v14.16b
    eor v3.16b, v3.16b, v0.16b
    eor v7.16b, v7.16b, v4.16b
    eor v11.16b, v11.16b, v8.16b
    eor v15.16b, v15.16b, v12.16b
    ext v25.16b, v1.16b, v1.16b, #8
    ushr v24.2d, v1.2d, #32
    shl v25.2d, v25.2d, #32
    orr v1.16b, v24.16b, v25.16b
    ext v25.16b, v5.16b, v5.16b, #8
    ushr v24.2d, v5.2d, #32
    shl v25.2d, v25.2d, #32
    orr v5.16b, v24.16b, v25.16b
    ext v25.16b, v9.16b, v9.16b, #8
    ushr v24.2d, v9.2d, #32
    shl v25.2d, v25.2d, #32
    orr v9.16b, v24.16b, v25.16b
    ext v25.16b, v13.16b, v13.16b, #8
    ushr v24.2d, v13.2d, #32
    shl v25.2d, v25.2d, #32
    orr v13.16b, v24.16b, v25.16b
    ext v25.16b, v2.16b, v2.16b, #8
    ushr v24.2d, v2.2d, #48
    shl v25.2d, v25.2d, #16
    orr v2.16b, v24.16b, v25.16b
    ext v25.16b, v6.16b, v6.16b, #8
    ushr v24.2d, v6.2d, #48
    shl v25.2d, v25.2d, #16
    orr v6.16b, v24.16b, v25.16b
    ext v25.16b, v10.16b, v10.16b, #8
    ushr v24.2d, v10.2d, #48
    shl v25.2d, v25.2d, #16
    orr v10.16b, v24.16b, v25.16b
    ext v25.16b, v14.16b, v14.16b, #8
    ushr v24.2d, v14.2d, #48
    shl v25.2d, v25.2d, #16
    orr v14.16b, v24.16b, v25.16b
    ext v3.16b, v3.16b, v3.16b, #8
    ext v25.16b, v3.16b, v3.16b, #8
    ushr v24.2d, v3.2d, #16
    shl v25.2d, v25.2d, #48
    orr v3.16b, v24.16b, v25.16b
    ext v7.16b, v7.16b, v7.16b, #8
    ext v25.16b, v7.16b, v7.16b, #8
    ushr v24.2d, v7.2d, #16
    shl v25.2d, v25.2d, #48
    orr v7.16b, v24.16b, v25.16b
    ext v11.16b, v11.16b, v11.16b, #8
    ext v25.16b, v11.16b, v11.16b, #8
    ushr v24.2d, v11.2d, #16
    shl v25.2d, v25.2d, #48
    orr v11.16b, v24.16b, v25.16b
    ext v15.16b, v15.16b, v15.16b, #8
    ext v25.16b, v15.16b, v15.16b, #8
    ushr v24.2d, v15.2d, #16
    shl v25.2d, v25.2d, #48
    orr v15.16b, v24.16b, v25.16b
    ldr x3, [x5, x2, lsl #3]
    fmov d24, x3
    eor v15.16b, v15.16b, v24.16b
    add w2, w2, #1
    cmp w2, w1
    b.ge .Lmozi_done
    b .Lmozi_cycle
.Lmozi_done:
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    str q8, [x0, #128]
    str q9, [x0, #144]
    str q10, [x0, #160]
    str q11, [x0, #176]
    str q12, [x0, #192]
    str q13, [x0, #208]
    str q14, [x0, #224]
    str q15, [x0, #240]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
