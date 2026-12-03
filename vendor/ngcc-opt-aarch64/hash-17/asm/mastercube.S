/* Generated fixed-layout NEON core; no SVE or streaming mode. */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text
.p2align 4
.globl FN(pqf_mcube_forward)
FN(pqf_mcube_forward):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    movz x3, #0x7344
    movk x3, #0x0370, lsl #16
    movk x3, #0x8a2e, lsl #32
    movk x3, #0x1319, lsl #48
    movz x4, #0x08d3
    movk x4, #0x85a3, lsl #16
    movk x4, #0x6a88, lsl #32
    movk x4, #0x243f, lsl #48
    fmov d30, x3
    ins v30.d[1], x4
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
    cbz w1, .Lmc_done_0
    mov w2, #0
.Lmc_round_0:
    eor v12.16b, v0.16b, v2.16b
    eor v12.16b, v12.16b, v8.16b
    eor v13.16b, v1.16b, v3.16b
    eor v13.16b, v13.16b, v9.16b
    eor v14.16b, v2.16b, v4.16b
    eor v14.16b, v14.16b, v10.16b
    eor v15.16b, v3.16b, v5.16b
    eor v15.16b, v15.16b, v11.16b
    eor v16.16b, v4.16b, v6.16b
    eor v16.16b, v16.16b, v0.16b
    eor v17.16b, v5.16b, v7.16b
    eor v17.16b, v17.16b, v1.16b
    eor v18.16b, v6.16b, v8.16b
    eor v18.16b, v18.16b, v2.16b
    eor v19.16b, v7.16b, v9.16b
    eor v19.16b, v19.16b, v3.16b
    eor v20.16b, v8.16b, v10.16b
    eor v20.16b, v20.16b, v4.16b
    eor v21.16b, v9.16b, v11.16b
    eor v21.16b, v21.16b, v5.16b
    eor v22.16b, v10.16b, v0.16b
    eor v22.16b, v22.16b, v6.16b
    eor v23.16b, v11.16b, v1.16b
    eor v23.16b, v23.16b, v7.16b
    mov v0.16b, v12.16b
    mov v1.16b, v13.16b
    mov v2.16b, v14.16b
    mov v3.16b, v15.16b
    mov v4.16b, v16.16b
    mov v5.16b, v17.16b
    mov v6.16b, v18.16b
    mov v7.16b, v19.16b
    mov v8.16b, v20.16b
    mov v9.16b, v21.16b
    mov v10.16b, v22.16b
    mov v11.16b, v23.16b
    mov v24.16b, v6.16b
    mov v6.16b, v7.16b
    mov v7.16b, v24.16b
    mov v24.16b, v8.16b
    mov v8.16b, v9.16b
    mov v9.16b, v24.16b
    mov v24.16b, v10.16b
    mov v10.16b, v11.16b
    mov v11.16b, v24.16b
    mov v24.16b, v0.16b
    ushr v25.8h, v0.8h, #1
    sli v25.8h, v0.8h, #15
    ushr v26.8h, v0.8h, #8
    sli v26.8h, v0.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    mov v24.16b, v1.16b
    ushr v25.8h, v1.8h, #1
    sli v25.8h, v1.8h, #15
    ushr v26.8h, v1.8h, #8
    sli v26.8h, v1.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v7.16b, v7.16b, v24.16b
    mov v24.16b, v2.16b
    ushr v25.8h, v2.8h, #1
    sli v25.8h, v2.8h, #15
    ushr v26.8h, v2.8h, #8
    sli v26.8h, v2.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v8.16b, v8.16b, v24.16b
    mov v24.16b, v3.16b
    ushr v25.8h, v3.8h, #1
    sli v25.8h, v3.8h, #15
    ushr v26.8h, v3.8h, #8
    sli v26.8h, v3.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v9.16b, v9.16b, v24.16b
    mov v24.16b, v4.16b
    ushr v25.8h, v4.8h, #1
    sli v25.8h, v4.8h, #15
    ushr v26.8h, v4.8h, #8
    sli v26.8h, v4.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v10.16b, v10.16b, v24.16b
    mov v24.16b, v5.16b
    ushr v25.8h, v5.8h, #1
    sli v25.8h, v5.8h, #15
    ushr v26.8h, v5.8h, #8
    sli v26.8h, v5.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v11.16b, v11.16b, v24.16b
    ushr v24.8h, v6.8h, #14
    sli v24.8h, v6.8h, #2
    ushr v25.8h, v6.8h, #5
    sli v25.8h, v6.8h, #11
    mov v26.16b, v6.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v0.16b, v0.16b, v24.16b
    ushr v24.8h, v7.8h, #14
    sli v24.8h, v7.8h, #2
    ushr v25.8h, v7.8h, #5
    sli v25.8h, v7.8h, #11
    mov v26.16b, v7.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v1.16b, v1.16b, v24.16b
    ushr v24.8h, v8.8h, #14
    sli v24.8h, v8.8h, #2
    ushr v25.8h, v8.8h, #5
    sli v25.8h, v8.8h, #11
    mov v26.16b, v8.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v2.16b, v2.16b, v24.16b
    ushr v24.8h, v9.8h, #14
    sli v24.8h, v9.8h, #2
    ushr v25.8h, v9.8h, #5
    sli v25.8h, v9.8h, #11
    mov v26.16b, v9.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v3.16b, v3.16b, v24.16b
    ushr v24.8h, v10.8h, #14
    sli v24.8h, v10.8h, #2
    ushr v25.8h, v10.8h, #5
    sli v25.8h, v10.8h, #11
    mov v26.16b, v10.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v4.16b, v4.16b, v24.16b
    ushr v24.8h, v11.8h, #14
    sli v24.8h, v11.8h, #2
    ushr v25.8h, v11.8h, #5
    sli v25.8h, v11.8h, #11
    mov v26.16b, v11.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v5.16b, v5.16b, v24.16b
    ushr v24.8h, v0.8h, #9
    sli v24.8h, v0.8h, #7
    ushr v25.8h, v0.8h, #12
    sli v25.8h, v0.8h, #4
    ushr v26.8h, v0.8h, #8
    sli v26.8h, v0.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    ushr v24.8h, v1.8h, #9
    sli v24.8h, v1.8h, #7
    ushr v25.8h, v1.8h, #12
    sli v25.8h, v1.8h, #4
    ushr v26.8h, v1.8h, #8
    sli v26.8h, v1.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v7.16b, v7.16b, v24.16b
    ushr v24.8h, v2.8h, #9
    sli v24.8h, v2.8h, #7
    ushr v25.8h, v2.8h, #12
    sli v25.8h, v2.8h, #4
    ushr v26.8h, v2.8h, #8
    sli v26.8h, v2.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v8.16b, v8.16b, v24.16b
    ushr v24.8h, v3.8h, #9
    sli v24.8h, v3.8h, #7
    ushr v25.8h, v3.8h, #12
    sli v25.8h, v3.8h, #4
    ushr v26.8h, v3.8h, #8
    sli v26.8h, v3.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v9.16b, v9.16b, v24.16b
    ushr v24.8h, v4.8h, #9
    sli v24.8h, v4.8h, #7
    ushr v25.8h, v4.8h, #12
    sli v25.8h, v4.8h, #4
    ushr v26.8h, v4.8h, #8
    sli v26.8h, v4.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v10.16b, v10.16b, v24.16b
    ushr v24.8h, v5.8h, #9
    sli v24.8h, v5.8h, #7
    ushr v25.8h, v5.8h, #12
    sli v25.8h, v5.8h, #4
    ushr v26.8h, v5.8h, #8
    sli v26.8h, v5.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v11.16b, v11.16b, v24.16b
    ushr v24.8h, v6.8h, #14
    sli v24.8h, v6.8h, #2
    ushr v25.8h, v6.8h, #5
    sli v25.8h, v6.8h, #11
    mov v26.16b, v6.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v0.16b, v0.16b, v24.16b
    ushr v24.8h, v7.8h, #14
    sli v24.8h, v7.8h, #2
    ushr v25.8h, v7.8h, #5
    sli v25.8h, v7.8h, #11
    mov v26.16b, v7.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v1.16b, v1.16b, v24.16b
    ushr v24.8h, v8.8h, #14
    sli v24.8h, v8.8h, #2
    ushr v25.8h, v8.8h, #5
    sli v25.8h, v8.8h, #11
    mov v26.16b, v8.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v2.16b, v2.16b, v24.16b
    ushr v24.8h, v9.8h, #14
    sli v24.8h, v9.8h, #2
    ushr v25.8h, v9.8h, #5
    sli v25.8h, v9.8h, #11
    mov v26.16b, v9.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v3.16b, v3.16b, v24.16b
    ushr v24.8h, v10.8h, #14
    sli v24.8h, v10.8h, #2
    ushr v25.8h, v10.8h, #5
    sli v25.8h, v10.8h, #11
    mov v26.16b, v10.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v4.16b, v4.16b, v24.16b
    ushr v24.8h, v11.8h, #14
    sli v24.8h, v11.8h, #2
    ushr v25.8h, v11.8h, #5
    sli v25.8h, v11.8h, #11
    mov v26.16b, v11.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v5.16b, v5.16b, v24.16b
    mov v24.16b, v0.16b
    ushr v25.8h, v0.8h, #1
    sli v25.8h, v0.8h, #15
    ushr v26.8h, v0.8h, #8
    sli v26.8h, v0.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    mov v24.16b, v1.16b
    ushr v25.8h, v1.8h, #1
    sli v25.8h, v1.8h, #15
    ushr v26.8h, v1.8h, #8
    sli v26.8h, v1.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v7.16b, v7.16b, v24.16b
    mov v24.16b, v2.16b
    ushr v25.8h, v2.8h, #1
    sli v25.8h, v2.8h, #15
    ushr v26.8h, v2.8h, #8
    sli v26.8h, v2.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v8.16b, v8.16b, v24.16b
    mov v24.16b, v3.16b
    ushr v25.8h, v3.8h, #1
    sli v25.8h, v3.8h, #15
    ushr v26.8h, v3.8h, #8
    sli v26.8h, v3.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v9.16b, v9.16b, v24.16b
    mov v24.16b, v4.16b
    ushr v25.8h, v4.8h, #1
    sli v25.8h, v4.8h, #15
    ushr v26.8h, v4.8h, #8
    sli v26.8h, v4.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v10.16b, v10.16b, v24.16b
    mov v24.16b, v5.16b
    ushr v25.8h, v5.8h, #1
    sli v25.8h, v5.8h, #15
    ushr v26.8h, v5.8h, #8
    sli v26.8h, v5.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v11.16b, v11.16b, v24.16b
    ushr v24.8h, v6.8h, #8
    sli v24.8h, v6.8h, #8
    ushr v25.8h, v6.8h, #9
    sli v25.8h, v6.8h, #7
    mov v26.16b, v6.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v0.16b, v0.16b, v24.16b
    ushr v24.8h, v7.8h, #8
    sli v24.8h, v7.8h, #8
    ushr v25.8h, v7.8h, #9
    sli v25.8h, v7.8h, #7
    mov v26.16b, v7.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v1.16b, v1.16b, v24.16b
    ushr v24.8h, v8.8h, #8
    sli v24.8h, v8.8h, #8
    ushr v25.8h, v8.8h, #9
    sli v25.8h, v8.8h, #7
    mov v26.16b, v8.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v2.16b, v2.16b, v24.16b
    ushr v24.8h, v9.8h, #8
    sli v24.8h, v9.8h, #8
    ushr v25.8h, v9.8h, #9
    sli v25.8h, v9.8h, #7
    mov v26.16b, v9.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v3.16b, v3.16b, v24.16b
    ushr v24.8h, v10.8h, #8
    sli v24.8h, v10.8h, #8
    ushr v25.8h, v10.8h, #9
    sli v25.8h, v10.8h, #7
    mov v26.16b, v10.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v4.16b, v4.16b, v24.16b
    ushr v24.8h, v11.8h, #8
    sli v24.8h, v11.8h, #8
    ushr v25.8h, v11.8h, #9
    sli v25.8h, v11.8h, #7
    mov v26.16b, v11.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v5.16b, v5.16b, v24.16b
    eor v12.16b, v0.16b, v2.16b
    eor v12.16b, v12.16b, v8.16b
    eor v13.16b, v1.16b, v3.16b
    eor v13.16b, v13.16b, v9.16b
    eor v14.16b, v2.16b, v4.16b
    eor v14.16b, v14.16b, v10.16b
    eor v15.16b, v3.16b, v5.16b
    eor v15.16b, v15.16b, v11.16b
    eor v16.16b, v4.16b, v6.16b
    eor v16.16b, v16.16b, v0.16b
    eor v17.16b, v5.16b, v7.16b
    eor v17.16b, v17.16b, v1.16b
    eor v18.16b, v6.16b, v8.16b
    eor v18.16b, v18.16b, v2.16b
    eor v19.16b, v7.16b, v9.16b
    eor v19.16b, v19.16b, v3.16b
    eor v20.16b, v8.16b, v10.16b
    eor v20.16b, v20.16b, v4.16b
    eor v21.16b, v9.16b, v11.16b
    eor v21.16b, v21.16b, v5.16b
    eor v22.16b, v10.16b, v0.16b
    eor v22.16b, v22.16b, v6.16b
    eor v23.16b, v11.16b, v1.16b
    eor v23.16b, v23.16b, v7.16b
    mov v0.16b, v12.16b
    mov v1.16b, v13.16b
    mov v2.16b, v14.16b
    mov v3.16b, v15.16b
    mov v4.16b, v16.16b
    mov v5.16b, v17.16b
    mov v6.16b, v18.16b
    mov v7.16b, v19.16b
    mov v8.16b, v20.16b
    mov v9.16b, v21.16b
    mov v10.16b, v22.16b
    mov v11.16b, v23.16b
    mov v24.16b, v6.16b
    mov v6.16b, v7.16b
    mov v7.16b, v24.16b
    mov v24.16b, v8.16b
    mov v8.16b, v9.16b
    mov v9.16b, v24.16b
    mov v24.16b, v10.16b
    mov v10.16b, v11.16b
    mov v11.16b, v24.16b
    eor v24.16b, v2.16b, v4.16b
    eor v25.16b, v0.16b, v4.16b
    eor v26.16b, v0.16b, v24.16b
    mov v0.16b, v24.16b
    mov v2.16b, v25.16b
    mov v4.16b, v26.16b
    eor v24.16b, v6.16b, v10.16b
    eor v25.16b, v8.16b, v10.16b
    eor v26.16b, v8.16b, v24.16b
    mov v6.16b, v24.16b
    mov v8.16b, v25.16b
    mov v10.16b, v26.16b
    eor v24.16b, v3.16b, v5.16b
    eor v25.16b, v1.16b, v5.16b
    eor v26.16b, v1.16b, v24.16b
    mov v1.16b, v24.16b
    mov v3.16b, v25.16b
    mov v5.16b, v26.16b
    eor v24.16b, v7.16b, v11.16b
    eor v25.16b, v9.16b, v11.16b
    eor v26.16b, v9.16b, v24.16b
    mov v7.16b, v24.16b
    mov v9.16b, v25.16b
    mov v11.16b, v26.16b
    ext v1.16b, v1.16b, v1.16b, #2
    ext v7.16b, v7.16b, v7.16b, #14
    ext v2.16b, v2.16b, v2.16b, #4
    ext v8.16b, v8.16b, v8.16b, #12
    ext v3.16b, v3.16b, v3.16b, #6
    ext v9.16b, v9.16b, v9.16b, #10
    ext v4.16b, v4.16b, v4.16b, #8
    ext v10.16b, v10.16b, v10.16b, #8
    ext v5.16b, v5.16b, v5.16b, #10
    ext v11.16b, v11.16b, v11.16b, #6
    ext v24.16b, v0.16b, v0.16b, #12
    ext v25.16b, v0.16b, v0.16b, #4
    eor v0.16b, v0.16b, v24.16b
    eor v0.16b, v0.16b, v25.16b
    ext v24.16b, v1.16b, v1.16b, #12
    ext v25.16b, v1.16b, v1.16b, #4
    eor v1.16b, v1.16b, v24.16b
    eor v1.16b, v1.16b, v25.16b
    ext v24.16b, v2.16b, v2.16b, #12
    ext v25.16b, v2.16b, v2.16b, #4
    eor v2.16b, v2.16b, v24.16b
    eor v2.16b, v2.16b, v25.16b
    ext v24.16b, v3.16b, v3.16b, #12
    ext v25.16b, v3.16b, v3.16b, #4
    eor v3.16b, v3.16b, v24.16b
    eor v3.16b, v3.16b, v25.16b
    ext v24.16b, v4.16b, v4.16b, #12
    ext v25.16b, v4.16b, v4.16b, #4
    eor v4.16b, v4.16b, v24.16b
    eor v4.16b, v4.16b, v25.16b
    ext v24.16b, v5.16b, v5.16b, #12
    ext v25.16b, v5.16b, v5.16b, #4
    eor v5.16b, v5.16b, v24.16b
    eor v5.16b, v5.16b, v25.16b
    ext v24.16b, v6.16b, v6.16b, #12
    ext v25.16b, v6.16b, v6.16b, #4
    eor v6.16b, v6.16b, v24.16b
    eor v6.16b, v6.16b, v25.16b
    ext v24.16b, v7.16b, v7.16b, #12
    ext v25.16b, v7.16b, v7.16b, #4
    eor v7.16b, v7.16b, v24.16b
    eor v7.16b, v7.16b, v25.16b
    ext v24.16b, v8.16b, v8.16b, #12
    ext v25.16b, v8.16b, v8.16b, #4
    eor v8.16b, v8.16b, v24.16b
    eor v8.16b, v8.16b, v25.16b
    ext v24.16b, v9.16b, v9.16b, #12
    ext v25.16b, v9.16b, v9.16b, #4
    eor v9.16b, v9.16b, v24.16b
    eor v9.16b, v9.16b, v25.16b
    ext v24.16b, v10.16b, v10.16b, #12
    ext v25.16b, v10.16b, v10.16b, #4
    eor v10.16b, v10.16b, v24.16b
    eor v10.16b, v10.16b, v25.16b
    ext v24.16b, v11.16b, v11.16b, #12
    ext v25.16b, v11.16b, v11.16b, #4
    eor v11.16b, v11.16b, v24.16b
    eor v11.16b, v11.16b, v25.16b
    dup v24.8h, w2
    eor v24.16b, v24.16b, v30.16b
    eor v0.16b, v0.16b, v24.16b
    add w2, w2, #1
    cmp w2, w1
    b.lt .Lmc_round_0
.Lmc_done_0:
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
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.globl FN(pqf_mcube_inverse)
FN(pqf_mcube_inverse):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    movz x3, #0x7344
    movk x3, #0x0370, lsl #16
    movk x3, #0x8a2e, lsl #32
    movk x3, #0x1319, lsl #48
    movz x4, #0x08d3
    movk x4, #0x85a3, lsl #16
    movk x4, #0x6a88, lsl #32
    movk x4, #0x243f, lsl #48
    fmov d30, x3
    ins v30.d[1], x4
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
    cbz w1, .Lmc_done_1
    sub w2, w1, #1
.Lmc_round_1:
    add w3, w2, #9
    dup v24.8h, w3
    eor v24.16b, v24.16b, v30.16b
    eor v0.16b, v0.16b, v24.16b
    ext v24.16b, v0.16b, v0.16b, #12
    ext v25.16b, v0.16b, v0.16b, #4
    eor v0.16b, v0.16b, v24.16b
    eor v0.16b, v0.16b, v25.16b
    ext v24.16b, v1.16b, v1.16b, #12
    ext v25.16b, v1.16b, v1.16b, #4
    eor v1.16b, v1.16b, v24.16b
    eor v1.16b, v1.16b, v25.16b
    ext v24.16b, v2.16b, v2.16b, #12
    ext v25.16b, v2.16b, v2.16b, #4
    eor v2.16b, v2.16b, v24.16b
    eor v2.16b, v2.16b, v25.16b
    ext v24.16b, v3.16b, v3.16b, #12
    ext v25.16b, v3.16b, v3.16b, #4
    eor v3.16b, v3.16b, v24.16b
    eor v3.16b, v3.16b, v25.16b
    ext v24.16b, v4.16b, v4.16b, #12
    ext v25.16b, v4.16b, v4.16b, #4
    eor v4.16b, v4.16b, v24.16b
    eor v4.16b, v4.16b, v25.16b
    ext v24.16b, v5.16b, v5.16b, #12
    ext v25.16b, v5.16b, v5.16b, #4
    eor v5.16b, v5.16b, v24.16b
    eor v5.16b, v5.16b, v25.16b
    ext v24.16b, v6.16b, v6.16b, #12
    ext v25.16b, v6.16b, v6.16b, #4
    eor v6.16b, v6.16b, v24.16b
    eor v6.16b, v6.16b, v25.16b
    ext v24.16b, v7.16b, v7.16b, #12
    ext v25.16b, v7.16b, v7.16b, #4
    eor v7.16b, v7.16b, v24.16b
    eor v7.16b, v7.16b, v25.16b
    ext v24.16b, v8.16b, v8.16b, #12
    ext v25.16b, v8.16b, v8.16b, #4
    eor v8.16b, v8.16b, v24.16b
    eor v8.16b, v8.16b, v25.16b
    ext v24.16b, v9.16b, v9.16b, #12
    ext v25.16b, v9.16b, v9.16b, #4
    eor v9.16b, v9.16b, v24.16b
    eor v9.16b, v9.16b, v25.16b
    ext v24.16b, v10.16b, v10.16b, #12
    ext v25.16b, v10.16b, v10.16b, #4
    eor v10.16b, v10.16b, v24.16b
    eor v10.16b, v10.16b, v25.16b
    ext v24.16b, v11.16b, v11.16b, #12
    ext v25.16b, v11.16b, v11.16b, #4
    eor v11.16b, v11.16b, v24.16b
    eor v11.16b, v11.16b, v25.16b
    mov v24.16b, v0.16b
    mov v0.16b, v6.16b
    mov v6.16b, v24.16b
    mov v24.16b, v1.16b
    mov v1.16b, v7.16b
    mov v7.16b, v24.16b
    mov v24.16b, v2.16b
    mov v2.16b, v8.16b
    mov v8.16b, v24.16b
    mov v24.16b, v3.16b
    mov v3.16b, v9.16b
    mov v9.16b, v24.16b
    mov v24.16b, v4.16b
    mov v4.16b, v10.16b
    mov v10.16b, v24.16b
    mov v24.16b, v5.16b
    mov v5.16b, v11.16b
    mov v11.16b, v24.16b
    ext v1.16b, v1.16b, v1.16b, #2
    ext v7.16b, v7.16b, v7.16b, #14
    ext v2.16b, v2.16b, v2.16b, #4
    ext v8.16b, v8.16b, v8.16b, #12
    ext v3.16b, v3.16b, v3.16b, #6
    ext v9.16b, v9.16b, v9.16b, #10
    ext v4.16b, v4.16b, v4.16b, #8
    ext v10.16b, v10.16b, v10.16b, #8
    ext v5.16b, v5.16b, v5.16b, #10
    ext v11.16b, v11.16b, v11.16b, #6
    eor v24.16b, v2.16b, v4.16b
    eor v25.16b, v0.16b, v4.16b
    eor v26.16b, v0.16b, v24.16b
    mov v0.16b, v24.16b
    mov v2.16b, v25.16b
    mov v4.16b, v26.16b
    eor v24.16b, v6.16b, v10.16b
    eor v25.16b, v8.16b, v10.16b
    eor v26.16b, v8.16b, v24.16b
    mov v6.16b, v24.16b
    mov v8.16b, v25.16b
    mov v10.16b, v26.16b
    eor v24.16b, v3.16b, v5.16b
    eor v25.16b, v1.16b, v5.16b
    eor v26.16b, v1.16b, v24.16b
    mov v1.16b, v24.16b
    mov v3.16b, v25.16b
    mov v5.16b, v26.16b
    eor v24.16b, v7.16b, v11.16b
    eor v25.16b, v9.16b, v11.16b
    eor v26.16b, v9.16b, v24.16b
    mov v7.16b, v24.16b
    mov v9.16b, v25.16b
    mov v11.16b, v26.16b
    mov v24.16b, v0.16b
    mov v0.16b, v6.16b
    mov v6.16b, v24.16b
    mov v24.16b, v1.16b
    mov v1.16b, v7.16b
    mov v7.16b, v24.16b
    mov v24.16b, v2.16b
    mov v2.16b, v8.16b
    mov v8.16b, v24.16b
    mov v24.16b, v3.16b
    mov v3.16b, v9.16b
    mov v9.16b, v24.16b
    mov v24.16b, v4.16b
    mov v4.16b, v10.16b
    mov v10.16b, v24.16b
    mov v24.16b, v5.16b
    mov v5.16b, v11.16b
    mov v11.16b, v24.16b
    mov v24.16b, v6.16b
    mov v6.16b, v7.16b
    mov v7.16b, v24.16b
    mov v24.16b, v8.16b
    mov v8.16b, v9.16b
    mov v9.16b, v24.16b
    mov v24.16b, v10.16b
    mov v10.16b, v11.16b
    mov v11.16b, v24.16b
    eor v12.16b, v0.16b, v2.16b
    eor v12.16b, v12.16b, v8.16b
    eor v13.16b, v1.16b, v3.16b
    eor v13.16b, v13.16b, v9.16b
    eor v14.16b, v2.16b, v4.16b
    eor v14.16b, v14.16b, v10.16b
    eor v15.16b, v3.16b, v5.16b
    eor v15.16b, v15.16b, v11.16b
    eor v16.16b, v4.16b, v6.16b
    eor v16.16b, v16.16b, v0.16b
    eor v17.16b, v5.16b, v7.16b
    eor v17.16b, v17.16b, v1.16b
    eor v18.16b, v6.16b, v8.16b
    eor v18.16b, v18.16b, v2.16b
    eor v19.16b, v7.16b, v9.16b
    eor v19.16b, v19.16b, v3.16b
    eor v20.16b, v8.16b, v10.16b
    eor v20.16b, v20.16b, v4.16b
    eor v21.16b, v9.16b, v11.16b
    eor v21.16b, v21.16b, v5.16b
    eor v22.16b, v10.16b, v0.16b
    eor v22.16b, v22.16b, v6.16b
    eor v23.16b, v11.16b, v1.16b
    eor v23.16b, v23.16b, v7.16b
    mov v0.16b, v12.16b
    mov v1.16b, v13.16b
    mov v2.16b, v14.16b
    mov v3.16b, v15.16b
    mov v4.16b, v16.16b
    mov v5.16b, v17.16b
    mov v6.16b, v18.16b
    mov v7.16b, v19.16b
    mov v8.16b, v20.16b
    mov v9.16b, v21.16b
    mov v10.16b, v22.16b
    mov v11.16b, v23.16b
    ushr v24.8h, v6.8h, #8
    sli v24.8h, v6.8h, #8
    ushr v25.8h, v6.8h, #9
    sli v25.8h, v6.8h, #7
    mov v26.16b, v6.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v0.16b, v0.16b, v24.16b
    ushr v24.8h, v7.8h, #8
    sli v24.8h, v7.8h, #8
    ushr v25.8h, v7.8h, #9
    sli v25.8h, v7.8h, #7
    mov v26.16b, v7.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v1.16b, v1.16b, v24.16b
    ushr v24.8h, v8.8h, #8
    sli v24.8h, v8.8h, #8
    ushr v25.8h, v8.8h, #9
    sli v25.8h, v8.8h, #7
    mov v26.16b, v8.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v2.16b, v2.16b, v24.16b
    ushr v24.8h, v9.8h, #8
    sli v24.8h, v9.8h, #8
    ushr v25.8h, v9.8h, #9
    sli v25.8h, v9.8h, #7
    mov v26.16b, v9.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v3.16b, v3.16b, v24.16b
    ushr v24.8h, v10.8h, #8
    sli v24.8h, v10.8h, #8
    ushr v25.8h, v10.8h, #9
    sli v25.8h, v10.8h, #7
    mov v26.16b, v10.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v4.16b, v4.16b, v24.16b
    ushr v24.8h, v11.8h, #8
    sli v24.8h, v11.8h, #8
    ushr v25.8h, v11.8h, #9
    sli v25.8h, v11.8h, #7
    mov v26.16b, v11.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v5.16b, v5.16b, v24.16b
    mov v24.16b, v0.16b
    ushr v25.8h, v0.8h, #1
    sli v25.8h, v0.8h, #15
    ushr v26.8h, v0.8h, #8
    sli v26.8h, v0.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    mov v24.16b, v1.16b
    ushr v25.8h, v1.8h, #1
    sli v25.8h, v1.8h, #15
    ushr v26.8h, v1.8h, #8
    sli v26.8h, v1.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v7.16b, v7.16b, v24.16b
    mov v24.16b, v2.16b
    ushr v25.8h, v2.8h, #1
    sli v25.8h, v2.8h, #15
    ushr v26.8h, v2.8h, #8
    sli v26.8h, v2.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v8.16b, v8.16b, v24.16b
    mov v24.16b, v3.16b
    ushr v25.8h, v3.8h, #1
    sli v25.8h, v3.8h, #15
    ushr v26.8h, v3.8h, #8
    sli v26.8h, v3.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v9.16b, v9.16b, v24.16b
    mov v24.16b, v4.16b
    ushr v25.8h, v4.8h, #1
    sli v25.8h, v4.8h, #15
    ushr v26.8h, v4.8h, #8
    sli v26.8h, v4.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v10.16b, v10.16b, v24.16b
    mov v24.16b, v5.16b
    ushr v25.8h, v5.8h, #1
    sli v25.8h, v5.8h, #15
    ushr v26.8h, v5.8h, #8
    sli v26.8h, v5.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v11.16b, v11.16b, v24.16b
    ushr v24.8h, v6.8h, #14
    sli v24.8h, v6.8h, #2
    ushr v25.8h, v6.8h, #5
    sli v25.8h, v6.8h, #11
    mov v26.16b, v6.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v0.16b, v0.16b, v24.16b
    ushr v24.8h, v7.8h, #14
    sli v24.8h, v7.8h, #2
    ushr v25.8h, v7.8h, #5
    sli v25.8h, v7.8h, #11
    mov v26.16b, v7.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v1.16b, v1.16b, v24.16b
    ushr v24.8h, v8.8h, #14
    sli v24.8h, v8.8h, #2
    ushr v25.8h, v8.8h, #5
    sli v25.8h, v8.8h, #11
    mov v26.16b, v8.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v2.16b, v2.16b, v24.16b
    ushr v24.8h, v9.8h, #14
    sli v24.8h, v9.8h, #2
    ushr v25.8h, v9.8h, #5
    sli v25.8h, v9.8h, #11
    mov v26.16b, v9.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v3.16b, v3.16b, v24.16b
    ushr v24.8h, v10.8h, #14
    sli v24.8h, v10.8h, #2
    ushr v25.8h, v10.8h, #5
    sli v25.8h, v10.8h, #11
    mov v26.16b, v10.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v4.16b, v4.16b, v24.16b
    ushr v24.8h, v11.8h, #14
    sli v24.8h, v11.8h, #2
    ushr v25.8h, v11.8h, #5
    sli v25.8h, v11.8h, #11
    mov v26.16b, v11.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v5.16b, v5.16b, v24.16b
    ushr v24.8h, v0.8h, #9
    sli v24.8h, v0.8h, #7
    ushr v25.8h, v0.8h, #12
    sli v25.8h, v0.8h, #4
    ushr v26.8h, v0.8h, #8
    sli v26.8h, v0.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    ushr v24.8h, v1.8h, #9
    sli v24.8h, v1.8h, #7
    ushr v25.8h, v1.8h, #12
    sli v25.8h, v1.8h, #4
    ushr v26.8h, v1.8h, #8
    sli v26.8h, v1.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v7.16b, v7.16b, v24.16b
    ushr v24.8h, v2.8h, #9
    sli v24.8h, v2.8h, #7
    ushr v25.8h, v2.8h, #12
    sli v25.8h, v2.8h, #4
    ushr v26.8h, v2.8h, #8
    sli v26.8h, v2.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v8.16b, v8.16b, v24.16b
    ushr v24.8h, v3.8h, #9
    sli v24.8h, v3.8h, #7
    ushr v25.8h, v3.8h, #12
    sli v25.8h, v3.8h, #4
    ushr v26.8h, v3.8h, #8
    sli v26.8h, v3.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v9.16b, v9.16b, v24.16b
    ushr v24.8h, v4.8h, #9
    sli v24.8h, v4.8h, #7
    ushr v25.8h, v4.8h, #12
    sli v25.8h, v4.8h, #4
    ushr v26.8h, v4.8h, #8
    sli v26.8h, v4.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v10.16b, v10.16b, v24.16b
    ushr v24.8h, v5.8h, #9
    sli v24.8h, v5.8h, #7
    ushr v25.8h, v5.8h, #12
    sli v25.8h, v5.8h, #4
    ushr v26.8h, v5.8h, #8
    sli v26.8h, v5.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v11.16b, v11.16b, v24.16b
    ushr v24.8h, v6.8h, #14
    sli v24.8h, v6.8h, #2
    ushr v25.8h, v6.8h, #5
    sli v25.8h, v6.8h, #11
    mov v26.16b, v6.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v0.16b, v0.16b, v24.16b
    ushr v24.8h, v7.8h, #14
    sli v24.8h, v7.8h, #2
    ushr v25.8h, v7.8h, #5
    sli v25.8h, v7.8h, #11
    mov v26.16b, v7.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v1.16b, v1.16b, v24.16b
    ushr v24.8h, v8.8h, #14
    sli v24.8h, v8.8h, #2
    ushr v25.8h, v8.8h, #5
    sli v25.8h, v8.8h, #11
    mov v26.16b, v8.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v2.16b, v2.16b, v24.16b
    ushr v24.8h, v9.8h, #14
    sli v24.8h, v9.8h, #2
    ushr v25.8h, v9.8h, #5
    sli v25.8h, v9.8h, #11
    mov v26.16b, v9.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v3.16b, v3.16b, v24.16b
    ushr v24.8h, v10.8h, #14
    sli v24.8h, v10.8h, #2
    ushr v25.8h, v10.8h, #5
    sli v25.8h, v10.8h, #11
    mov v26.16b, v10.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v4.16b, v4.16b, v24.16b
    ushr v24.8h, v11.8h, #14
    sli v24.8h, v11.8h, #2
    ushr v25.8h, v11.8h, #5
    sli v25.8h, v11.8h, #11
    mov v26.16b, v11.16b
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v5.16b, v5.16b, v24.16b
    mov v24.16b, v0.16b
    ushr v25.8h, v0.8h, #1
    sli v25.8h, v0.8h, #15
    ushr v26.8h, v0.8h, #8
    sli v26.8h, v0.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    mov v24.16b, v1.16b
    ushr v25.8h, v1.8h, #1
    sli v25.8h, v1.8h, #15
    ushr v26.8h, v1.8h, #8
    sli v26.8h, v1.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v7.16b, v7.16b, v24.16b
    mov v24.16b, v2.16b
    ushr v25.8h, v2.8h, #1
    sli v25.8h, v2.8h, #15
    ushr v26.8h, v2.8h, #8
    sli v26.8h, v2.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v8.16b, v8.16b, v24.16b
    mov v24.16b, v3.16b
    ushr v25.8h, v3.8h, #1
    sli v25.8h, v3.8h, #15
    ushr v26.8h, v3.8h, #8
    sli v26.8h, v3.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v9.16b, v9.16b, v24.16b
    mov v24.16b, v4.16b
    ushr v25.8h, v4.8h, #1
    sli v25.8h, v4.8h, #15
    ushr v26.8h, v4.8h, #8
    sli v26.8h, v4.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v10.16b, v10.16b, v24.16b
    mov v24.16b, v5.16b
    ushr v25.8h, v5.8h, #1
    sli v25.8h, v5.8h, #15
    ushr v26.8h, v5.8h, #8
    sli v26.8h, v5.8h, #8
    and v24.16b, v24.16b, v25.16b
    eor v24.16b, v24.16b, v26.16b
    eor v11.16b, v11.16b, v24.16b
    mov v24.16b, v6.16b
    mov v6.16b, v7.16b
    mov v7.16b, v24.16b
    mov v24.16b, v8.16b
    mov v8.16b, v9.16b
    mov v9.16b, v24.16b
    mov v24.16b, v10.16b
    mov v10.16b, v11.16b
    mov v11.16b, v24.16b
    eor v12.16b, v0.16b, v2.16b
    eor v12.16b, v12.16b, v8.16b
    eor v13.16b, v1.16b, v3.16b
    eor v13.16b, v13.16b, v9.16b
    eor v14.16b, v2.16b, v4.16b
    eor v14.16b, v14.16b, v10.16b
    eor v15.16b, v3.16b, v5.16b
    eor v15.16b, v15.16b, v11.16b
    eor v16.16b, v4.16b, v6.16b
    eor v16.16b, v16.16b, v0.16b
    eor v17.16b, v5.16b, v7.16b
    eor v17.16b, v17.16b, v1.16b
    eor v18.16b, v6.16b, v8.16b
    eor v18.16b, v18.16b, v2.16b
    eor v19.16b, v7.16b, v9.16b
    eor v19.16b, v19.16b, v3.16b
    eor v20.16b, v8.16b, v10.16b
    eor v20.16b, v20.16b, v4.16b
    eor v21.16b, v9.16b, v11.16b
    eor v21.16b, v21.16b, v5.16b
    eor v22.16b, v10.16b, v0.16b
    eor v22.16b, v22.16b, v6.16b
    eor v23.16b, v11.16b, v1.16b
    eor v23.16b, v23.16b, v7.16b
    mov v0.16b, v12.16b
    mov v1.16b, v13.16b
    mov v2.16b, v14.16b
    mov v3.16b, v15.16b
    mov v4.16b, v16.16b
    mov v5.16b, v17.16b
    mov v6.16b, v18.16b
    mov v7.16b, v19.16b
    mov v8.16b, v20.16b
    mov v9.16b, v21.16b
    mov v10.16b, v22.16b
    mov v11.16b, v23.16b
    subs w2, w2, #1
    b.ge .Lmc_round_1
.Lmc_done_1:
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
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
