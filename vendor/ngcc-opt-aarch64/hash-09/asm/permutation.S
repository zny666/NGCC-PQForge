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
    mov w4, #16
L_eijen_round:
    ld1r {v20.2d}, [x1], #8
    ld1r {v21.2d}, [x2], #8
    movi v19.2d, #0
    add v0.2d, v0.2d, v1.2d
    xar v3.2d, v3.2d, v0.2d, #28
    xar v0.2d, v0.2d, v19.2d, #46
    eor v0.16b, v0.16b, v20.16b
    add v2.2d, v2.2d, v3.2d
    xar v1.2d, v1.2d, v2.2d, #10
    xar v2.2d, v2.2d, v19.2d, #55
    add v0.2d, v0.2d, v1.2d
    xar v3.2d, v3.2d, v0.2d, #19
    add v2.2d, v2.2d, v3.2d
    xar v1.2d, v1.2d, v2.2d, #20
    add v4.2d, v4.2d, v5.2d
    xar v7.2d, v7.2d, v4.2d, #28
    xar v4.2d, v4.2d, v19.2d, #46
    eor v4.16b, v4.16b, v20.16b
    add v6.2d, v6.2d, v7.2d
    xar v5.2d, v5.2d, v6.2d, #10
    xar v6.2d, v6.2d, v19.2d, #55
    add v4.2d, v4.2d, v5.2d
    xar v7.2d, v7.2d, v4.2d, #19
    add v6.2d, v6.2d, v7.2d
    xar v5.2d, v5.2d, v6.2d, #20
    add v8.2d, v8.2d, v9.2d
    xar v11.2d, v11.2d, v8.2d, #8
    xar v8.2d, v8.2d, v19.2d, #45
    eor v8.16b, v8.16b, v21.16b
    add v10.2d, v10.2d, v11.2d
    xar v9.2d, v9.2d, v10.2d, #18
    xar v10.2d, v10.2d, v19.2d, #13
    add v8.2d, v8.2d, v9.2d
    xar v11.2d, v11.2d, v8.2d, #10
    add v10.2d, v10.2d, v11.2d
    xar v9.2d, v9.2d, v10.2d, #30
    add v12.2d, v12.2d, v13.2d
    xar v15.2d, v15.2d, v12.2d, #8
    xar v12.2d, v12.2d, v19.2d, #45
    eor v12.16b, v12.16b, v21.16b
    add v14.2d, v14.2d, v15.2d
    xar v13.2d, v13.2d, v14.2d, #18
    xar v14.2d, v14.2d, v19.2d, #13
    add v12.2d, v12.2d, v13.2d
    xar v15.2d, v15.2d, v12.2d, #10
    add v14.2d, v14.2d, v15.2d
    xar v13.2d, v13.2d, v14.2d, #30
    dup v16.2d, v10.d[1]
    ins v16.d[1], v14.d[0]
    dup v17.2d, v0.d[0]
    ins v17.d[1], v0.d[1]
    dup v18.2d, v13.d[1]
    ins v18.d[1], v1.d[0]
    dup v19.2d, v11.d[0]
    ins v19.d[1], v11.d[1]
    dup v20.2d, v14.d[1]
    ins v20.d[1], v2.d[0]
    dup v21.2d, v4.d[0]
    ins v21.d[1], v4.d[1]
    dup v22.2d, v1.d[1]
    ins v22.d[1], v5.d[0]
    dup v23.2d, v15.d[0]
    ins v23.d[1], v15.d[1]
    dup v24.2d, v2.d[1]
    ins v24.d[1], v6.d[0]
    dup v25.2d, v8.d[0]
    ins v25.d[1], v8.d[1]
    dup v26.2d, v5.d[1]
    ins v26.d[1], v9.d[0]
    dup v27.2d, v3.d[0]
    ins v27.d[1], v3.d[1]
    dup v28.2d, v6.d[1]
    ins v28.d[1], v10.d[0]
    dup v29.2d, v12.d[0]
    ins v29.d[1], v12.d[1]
    dup v30.2d, v9.d[1]
    ins v30.d[1], v13.d[0]
    dup v31.2d, v7.d[0]
    ins v31.d[1], v7.d[1]
    eor3 v0.16b, v16.16b, v17.16b, v18.16b
    eor v0.16b, v0.16b, v19.16b
    eor v16.16b, v16.16b, v0.16b
    eor v17.16b, v17.16b, v0.16b
    eor v18.16b, v18.16b, v0.16b
    eor v19.16b, v19.16b, v0.16b
    eor3 v0.16b, v20.16b, v21.16b, v22.16b
    eor v0.16b, v0.16b, v23.16b
    eor v20.16b, v20.16b, v0.16b
    eor v21.16b, v21.16b, v0.16b
    eor v22.16b, v22.16b, v0.16b
    eor v23.16b, v23.16b, v0.16b
    eor3 v0.16b, v24.16b, v25.16b, v26.16b
    eor v0.16b, v0.16b, v27.16b
    eor v24.16b, v24.16b, v0.16b
    eor v25.16b, v25.16b, v0.16b
    eor v26.16b, v26.16b, v0.16b
    eor v27.16b, v27.16b, v0.16b
    eor3 v0.16b, v28.16b, v29.16b, v30.16b
    eor v0.16b, v0.16b, v31.16b
    eor v28.16b, v28.16b, v0.16b
    eor v29.16b, v29.16b, v0.16b
    eor v30.16b, v30.16b, v0.16b
    eor v31.16b, v31.16b, v0.16b
    dup v0.2d, v26.d[1]
    ins v0.d[1], v30.d[0]
    dup v1.2d, v16.d[0]
    ins v1.d[1], v16.d[1]
    dup v2.2d, v29.d[1]
    ins v2.d[1], v17.d[0]
    dup v3.2d, v27.d[0]
    ins v3.d[1], v27.d[1]
    dup v4.2d, v30.d[1]
    ins v4.d[1], v18.d[0]
    dup v5.2d, v20.d[0]
    ins v5.d[1], v20.d[1]
    dup v6.2d, v17.d[1]
    ins v6.d[1], v21.d[0]
    dup v7.2d, v31.d[0]
    ins v7.d[1], v31.d[1]
    dup v8.2d, v18.d[1]
    ins v8.d[1], v22.d[0]
    dup v9.2d, v24.d[0]
    ins v9.d[1], v24.d[1]
    dup v10.2d, v21.d[1]
    ins v10.d[1], v25.d[0]
    dup v11.2d, v19.d[0]
    ins v11.d[1], v19.d[1]
    dup v12.2d, v22.d[1]
    ins v12.d[1], v26.d[0]
    dup v13.2d, v28.d[0]
    ins v13.d[1], v28.d[1]
    dup v14.2d, v25.d[1]
    ins v14.d[1], v29.d[0]
    dup v15.2d, v23.d[0]
    ins v15.d[1], v23.d[1]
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
