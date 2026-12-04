#ifdef __APPLE__
#define FN _pqf_eijen
#else
#define FN pqf_eijen
#endif
.text
.p2align 4
.globl FN
FN:
    sub sp, sp, #64
    stp d8, d9, [sp, #0]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    add x3, x0, #0
    ld4 {v0.2d-v3.2d}, [x3]
    add x3, x0, #64
    ld4 {v4.2d-v7.2d}, [x3]
    add x3, x0, #128
    ld4 {v8.2d-v11.2d}, [x3]
    add x3, x0, #192
    ld4 {v12.2d-v15.2d}, [x3]
    mov w4, #8
L_eijen_round:
    ld1r {v19.2d}, [x1], #8
    ld1r {v20.2d}, [x2], #8
    movi v21.2d, #0
    add v0.2d, v0.2d, v1.2d
    add v4.2d, v4.2d, v5.2d
    add v8.2d, v8.2d, v9.2d
    add v12.2d, v12.2d, v13.2d
    xar v3.2d, v3.2d, v0.2d, #28
    xar v7.2d, v7.2d, v4.2d, #28
    xar v11.2d, v11.2d, v8.2d, #8
    xar v15.2d, v15.2d, v12.2d, #8
    xar v0.2d, v0.2d, v21.2d, #46
    xar v4.2d, v4.2d, v21.2d, #46
    xar v8.2d, v8.2d, v21.2d, #45
    xar v12.2d, v12.2d, v21.2d, #45
    eor v0.16b, v0.16b, v19.16b
    eor v4.16b, v4.16b, v19.16b
    eor v8.16b, v8.16b, v20.16b
    eor v12.16b, v12.16b, v20.16b
    add v2.2d, v2.2d, v3.2d
    add v6.2d, v6.2d, v7.2d
    add v10.2d, v10.2d, v11.2d
    add v14.2d, v14.2d, v15.2d
    xar v1.2d, v1.2d, v2.2d, #10
    xar v5.2d, v5.2d, v6.2d, #10
    xar v9.2d, v9.2d, v10.2d, #18
    xar v13.2d, v13.2d, v14.2d, #18
    xar v2.2d, v2.2d, v21.2d, #55
    xar v6.2d, v6.2d, v21.2d, #55
    xar v10.2d, v10.2d, v21.2d, #13
    xar v14.2d, v14.2d, v21.2d, #13
    add v0.2d, v0.2d, v1.2d
    add v4.2d, v4.2d, v5.2d
    add v8.2d, v8.2d, v9.2d
    add v12.2d, v12.2d, v13.2d
    xar v3.2d, v3.2d, v0.2d, #19
    xar v7.2d, v7.2d, v4.2d, #19
    xar v11.2d, v11.2d, v8.2d, #10
    xar v15.2d, v15.2d, v12.2d, #10
    add v2.2d, v2.2d, v3.2d
    add v6.2d, v6.2d, v7.2d
    add v10.2d, v10.2d, v11.2d
    add v14.2d, v14.2d, v15.2d
    xar v1.2d, v1.2d, v2.2d, #20
    xar v5.2d, v5.2d, v6.2d, #20
    xar v9.2d, v9.2d, v10.2d, #30
    xar v13.2d, v13.2d, v14.2d, #30
    ext v16.16b, v8.16b, v12.16b, #8
    ext v31.16b, v3.16b, v7.16b, #8
    eor3 v16.16b, v16.16b, v31.16b, v6.16b
    ext v17.16b, v13.16b, v1.16b, #8
    eor3 v17.16b, v17.16b, v0.16b, v11.16b
    ext v18.16b, v7.16b, v11.16b, #8
    eor3 v18.16b, v18.16b, v10.16b, v13.16b
    ext v19.16b, v2.16b, v6.16b, #8
    ext v31.16b, v5.16b, v9.16b, #8
    eor3 v19.16b, v19.16b, v31.16b, v8.16b
    ext v20.16b, v12.16b, v0.16b, #8
    ext v31.16b, v7.16b, v11.16b, #8
    eor3 v20.16b, v20.16b, v31.16b, v10.16b
    ext v21.16b, v1.16b, v5.16b, #8
    eor3 v21.16b, v21.16b, v4.16b, v15.16b
    ext v22.16b, v11.16b, v15.16b, #8
    eor3 v22.16b, v22.16b, v14.16b, v1.16b
    ext v23.16b, v6.16b, v10.16b, #8
    ext v31.16b, v9.16b, v13.16b, #8
    eor3 v23.16b, v23.16b, v31.16b, v12.16b
    ext v24.16b, v0.16b, v4.16b, #8
    ext v31.16b, v11.16b, v15.16b, #8
    eor3 v24.16b, v24.16b, v31.16b, v14.16b
    ext v25.16b, v5.16b, v9.16b, #8
    eor3 v25.16b, v25.16b, v8.16b, v3.16b
    ext v26.16b, v15.16b, v3.16b, #8
    eor3 v26.16b, v26.16b, v2.16b, v5.16b
    ext v27.16b, v10.16b, v14.16b, #8
    ext v31.16b, v13.16b, v1.16b, #8
    eor3 v27.16b, v27.16b, v31.16b, v0.16b
    ext v28.16b, v4.16b, v8.16b, #8
    ext v31.16b, v15.16b, v3.16b, #8
    eor3 v28.16b, v28.16b, v31.16b, v2.16b
    ext v29.16b, v9.16b, v13.16b, #8
    eor3 v29.16b, v29.16b, v12.16b, v7.16b
    ext v30.16b, v3.16b, v7.16b, #8
    eor3 v30.16b, v30.16b, v6.16b, v9.16b
    ext v0.16b, v14.16b, v2.16b, #8
    ext v31.16b, v1.16b, v5.16b, #8
    eor3 v0.16b, v0.16b, v31.16b, v4.16b
    mov v31.16b, v0.16b
    ld1r {v3.2d}, [x1], #8
    ld1r {v4.2d}, [x2], #8
    movi v5.2d, #0
    add v16.2d, v16.2d, v17.2d
    add v20.2d, v20.2d, v21.2d
    add v24.2d, v24.2d, v25.2d
    add v28.2d, v28.2d, v29.2d
    xar v19.2d, v19.2d, v16.2d, #28
    xar v23.2d, v23.2d, v20.2d, #28
    xar v27.2d, v27.2d, v24.2d, #8
    xar v31.2d, v31.2d, v28.2d, #8
    xar v16.2d, v16.2d, v5.2d, #46
    xar v20.2d, v20.2d, v5.2d, #46
    xar v24.2d, v24.2d, v5.2d, #45
    xar v28.2d, v28.2d, v5.2d, #45
    eor v16.16b, v16.16b, v3.16b
    eor v20.16b, v20.16b, v3.16b
    eor v24.16b, v24.16b, v4.16b
    eor v28.16b, v28.16b, v4.16b
    add v18.2d, v18.2d, v19.2d
    add v22.2d, v22.2d, v23.2d
    add v26.2d, v26.2d, v27.2d
    add v30.2d, v30.2d, v31.2d
    xar v17.2d, v17.2d, v18.2d, #10
    xar v21.2d, v21.2d, v22.2d, #10
    xar v25.2d, v25.2d, v26.2d, #18
    xar v29.2d, v29.2d, v30.2d, #18
    xar v18.2d, v18.2d, v5.2d, #55
    xar v22.2d, v22.2d, v5.2d, #55
    xar v26.2d, v26.2d, v5.2d, #13
    xar v30.2d, v30.2d, v5.2d, #13
    add v16.2d, v16.2d, v17.2d
    add v20.2d, v20.2d, v21.2d
    add v24.2d, v24.2d, v25.2d
    add v28.2d, v28.2d, v29.2d
    xar v19.2d, v19.2d, v16.2d, #19
    xar v23.2d, v23.2d, v20.2d, #19
    xar v27.2d, v27.2d, v24.2d, #10
    xar v31.2d, v31.2d, v28.2d, #10
    add v18.2d, v18.2d, v19.2d
    add v22.2d, v22.2d, v23.2d
    add v26.2d, v26.2d, v27.2d
    add v30.2d, v30.2d, v31.2d
    xar v17.2d, v17.2d, v18.2d, #20
    xar v21.2d, v21.2d, v22.2d, #20
    xar v25.2d, v25.2d, v26.2d, #30
    xar v29.2d, v29.2d, v30.2d, #30
    ext v0.16b, v24.16b, v28.16b, #8
    ext v15.16b, v19.16b, v23.16b, #8
    eor3 v0.16b, v0.16b, v15.16b, v22.16b
    ext v1.16b, v29.16b, v17.16b, #8
    eor3 v1.16b, v1.16b, v16.16b, v27.16b
    ext v2.16b, v23.16b, v27.16b, #8
    eor3 v2.16b, v2.16b, v26.16b, v29.16b
    ext v3.16b, v18.16b, v22.16b, #8
    ext v15.16b, v21.16b, v25.16b, #8
    eor3 v3.16b, v3.16b, v15.16b, v24.16b
    ext v4.16b, v28.16b, v16.16b, #8
    ext v15.16b, v23.16b, v27.16b, #8
    eor3 v4.16b, v4.16b, v15.16b, v26.16b
    ext v5.16b, v17.16b, v21.16b, #8
    eor3 v5.16b, v5.16b, v20.16b, v31.16b
    ext v6.16b, v27.16b, v31.16b, #8
    eor3 v6.16b, v6.16b, v30.16b, v17.16b
    ext v7.16b, v22.16b, v26.16b, #8
    ext v15.16b, v25.16b, v29.16b, #8
    eor3 v7.16b, v7.16b, v15.16b, v28.16b
    ext v8.16b, v16.16b, v20.16b, #8
    ext v15.16b, v27.16b, v31.16b, #8
    eor3 v8.16b, v8.16b, v15.16b, v30.16b
    ext v9.16b, v21.16b, v25.16b, #8
    eor3 v9.16b, v9.16b, v24.16b, v19.16b
    ext v10.16b, v31.16b, v19.16b, #8
    eor3 v10.16b, v10.16b, v18.16b, v21.16b
    ext v11.16b, v26.16b, v30.16b, #8
    ext v15.16b, v29.16b, v17.16b, #8
    eor3 v11.16b, v11.16b, v15.16b, v16.16b
    ext v12.16b, v20.16b, v24.16b, #8
    ext v15.16b, v31.16b, v19.16b, #8
    eor3 v12.16b, v12.16b, v15.16b, v18.16b
    ext v13.16b, v25.16b, v29.16b, #8
    eor3 v13.16b, v13.16b, v28.16b, v23.16b
    ext v14.16b, v19.16b, v23.16b, #8
    eor3 v14.16b, v14.16b, v22.16b, v25.16b
    ext v16.16b, v30.16b, v18.16b, #8
    ext v15.16b, v17.16b, v21.16b, #8
    eor3 v16.16b, v16.16b, v15.16b, v20.16b
    mov v15.16b, v16.16b
    subs w4, w4, #1
    b.ne L_eijen_round
    add x3, x0, #0
    st4 {v0.2d-v3.2d}, [x3]
    add x3, x0, #64
    st4 {v4.2d-v7.2d}, [x3]
    add x3, x0, #128
    st4 {v8.2d-v11.2d}, [x3]
    add x3, x0, #192
    st4 {v12.2d-v15.2d}, [x3]
    ldp d8, d9, [sp, #0]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret
