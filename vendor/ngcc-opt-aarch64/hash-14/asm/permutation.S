#ifdef __APPLE__
#define FN _pqf_f1600
#else
#define FN pqf_f1600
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
    adr x1, L_f1600_rc
    movi v31.2d, #0
    ldr d0, [x0, #0]
    ldr d1, [x0, #8]
    ldr d2, [x0, #16]
    ldr d3, [x0, #24]
    ldr d4, [x0, #32]
    ldr d5, [x0, #40]
    ldr d6, [x0, #48]
    ldr d7, [x0, #56]
    ldr d8, [x0, #64]
    ldr d9, [x0, #72]
    ldr d10, [x0, #80]
    ldr d11, [x0, #88]
    ldr d12, [x0, #96]
    ldr d13, [x0, #104]
    ldr d14, [x0, #112]
    ldr d15, [x0, #120]
    ldr d16, [x0, #128]
    ldr d17, [x0, #136]
    ldr d18, [x0, #144]
    ldr d19, [x0, #152]
    ldr d20, [x0, #160]
    ldr d21, [x0, #168]
    ldr d22, [x0, #176]
    ldr d23, [x0, #184]
    ldr d24, [x0, #192]
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v20.16b
    and v25.16b, v25.16b, v10.16b
    and v25.16b, v25.16b, v15.16b
    eor v26.16b, v0.16b, v15.16b
    and v26.16b, v26.16b, v20.16b
    eor3 v25.16b, v25.16b, v26.16b, v5.16b
    and v26.16b, v5.16b, v15.16b
    and v26.16b, v26.16b, v20.16b
    and v27.16b, v0.16b, v5.16b
    eor3 v26.16b, v26.16b, v27.16b, v10.16b
    and v27.16b, v5.16b, v10.16b
    eor v27.16b, v27.16b, v15.16b
    and v28.16b, v10.16b, v15.16b
    eor v28.16b, v28.16b, v20.16b
    and v29.16b, v15.16b, v20.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v5.16b, v26.16b
    mov v10.16b, v27.16b
    mov v15.16b, v28.16b
    mov v20.16b, v29.16b
    eor v25.16b, v1.16b, v21.16b
    and v25.16b, v25.16b, v11.16b
    and v25.16b, v25.16b, v16.16b
    eor v26.16b, v1.16b, v16.16b
    and v26.16b, v26.16b, v21.16b
    eor3 v25.16b, v25.16b, v26.16b, v6.16b
    and v26.16b, v6.16b, v16.16b
    and v26.16b, v26.16b, v21.16b
    and v27.16b, v1.16b, v6.16b
    eor3 v26.16b, v26.16b, v27.16b, v11.16b
    and v27.16b, v6.16b, v11.16b
    eor v27.16b, v27.16b, v16.16b
    and v28.16b, v11.16b, v16.16b
    eor v28.16b, v28.16b, v21.16b
    and v29.16b, v16.16b, v21.16b
    eor v29.16b, v29.16b, v1.16b
    mov v1.16b, v25.16b
    mov v6.16b, v26.16b
    mov v11.16b, v27.16b
    mov v16.16b, v28.16b
    mov v21.16b, v29.16b
    eor v25.16b, v2.16b, v22.16b
    and v25.16b, v25.16b, v12.16b
    and v25.16b, v25.16b, v17.16b
    eor v26.16b, v2.16b, v17.16b
    and v26.16b, v26.16b, v22.16b
    eor3 v25.16b, v25.16b, v26.16b, v7.16b
    and v26.16b, v7.16b, v17.16b
    and v26.16b, v26.16b, v22.16b
    and v27.16b, v2.16b, v7.16b
    eor3 v26.16b, v26.16b, v27.16b, v12.16b
    and v27.16b, v7.16b, v12.16b
    eor v27.16b, v27.16b, v17.16b
    and v28.16b, v12.16b, v17.16b
    eor v28.16b, v28.16b, v22.16b
    and v29.16b, v17.16b, v22.16b
    eor v29.16b, v29.16b, v2.16b
    mov v2.16b, v25.16b
    mov v7.16b, v26.16b
    mov v12.16b, v27.16b
    mov v17.16b, v28.16b
    mov v22.16b, v29.16b
    eor v25.16b, v3.16b, v23.16b
    and v25.16b, v25.16b, v13.16b
    and v25.16b, v25.16b, v18.16b
    eor v26.16b, v3.16b, v18.16b
    and v26.16b, v26.16b, v23.16b
    eor3 v25.16b, v25.16b, v26.16b, v8.16b
    and v26.16b, v8.16b, v18.16b
    and v26.16b, v26.16b, v23.16b
    and v27.16b, v3.16b, v8.16b
    eor3 v26.16b, v26.16b, v27.16b, v13.16b
    and v27.16b, v8.16b, v13.16b
    eor v27.16b, v27.16b, v18.16b
    and v28.16b, v13.16b, v18.16b
    eor v28.16b, v28.16b, v23.16b
    and v29.16b, v18.16b, v23.16b
    eor v29.16b, v29.16b, v3.16b
    mov v3.16b, v25.16b
    mov v8.16b, v26.16b
    mov v13.16b, v27.16b
    mov v18.16b, v28.16b
    mov v23.16b, v29.16b
    eor v25.16b, v4.16b, v24.16b
    and v25.16b, v25.16b, v14.16b
    and v25.16b, v25.16b, v19.16b
    eor v26.16b, v4.16b, v19.16b
    and v26.16b, v26.16b, v24.16b
    eor3 v25.16b, v25.16b, v26.16b, v9.16b
    and v26.16b, v9.16b, v19.16b
    and v26.16b, v26.16b, v24.16b
    and v27.16b, v4.16b, v9.16b
    eor3 v26.16b, v26.16b, v27.16b, v14.16b
    and v27.16b, v9.16b, v14.16b
    eor v27.16b, v27.16b, v19.16b
    and v28.16b, v14.16b, v19.16b
    eor v28.16b, v28.16b, v24.16b
    and v29.16b, v19.16b, v24.16b
    eor v29.16b, v29.16b, v4.16b
    mov v4.16b, v25.16b
    mov v9.16b, v26.16b
    mov v14.16b, v27.16b
    mov v19.16b, v28.16b
    mov v24.16b, v29.16b
    eor3 v25.16b, v0.16b, v1.16b, v2.16b
    eor3 v25.16b, v25.16b, v3.16b, v4.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v1.2d, v31.2d, #63
    xar v28.2d, v2.2d, v31.2d, #60
    xar v29.2d, v3.2d, v31.2d, #43
    xar v30.2d, v4.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    eor3 v25.16b, v5.16b, v6.16b, v7.16b
    eor3 v25.16b, v25.16b, v8.16b, v9.16b
    xar v26.2d, v5.2d, v31.2d, #45
    xar v27.2d, v6.2d, v31.2d, #52
    xar v28.2d, v7.2d, v31.2d, #49
    xar v29.2d, v8.2d, v31.2d, #30
    xar v30.2d, v9.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    eor3 v25.16b, v10.16b, v11.16b, v12.16b
    eor3 v25.16b, v25.16b, v13.16b, v14.16b
    xar v26.2d, v10.2d, v31.2d, #36
    xar v27.2d, v11.2d, v31.2d, #29
    xar v28.2d, v12.2d, v31.2d, #6
    xar v29.2d, v13.2d, v31.2d, #55
    xar v30.2d, v14.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    eor3 v25.16b, v15.16b, v16.16b, v17.16b
    eor3 v25.16b, v25.16b, v18.16b, v19.16b
    xar v26.2d, v15.2d, v31.2d, #9
    xar v27.2d, v16.2d, v31.2d, #46
    xar v28.2d, v17.2d, v31.2d, #59
    xar v29.2d, v18.2d, v31.2d, #37
    xar v30.2d, v19.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    eor3 v25.16b, v20.16b, v21.16b, v22.16b
    eor3 v25.16b, v25.16b, v23.16b, v24.16b
    xar v26.2d, v20.2d, v31.2d, #50
    xar v27.2d, v21.2d, v31.2d, #21
    xar v28.2d, v22.2d, v31.2d, #11
    xar v29.2d, v23.2d, v31.2d, #44
    xar v30.2d, v24.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v22.16b
    and v25.16b, v25.16b, v11.16b
    and v25.16b, v25.16b, v19.16b
    eor v26.16b, v0.16b, v19.16b
    and v26.16b, v26.16b, v22.16b
    eor3 v25.16b, v25.16b, v26.16b, v8.16b
    and v26.16b, v8.16b, v19.16b
    and v26.16b, v26.16b, v22.16b
    and v27.16b, v0.16b, v8.16b
    eor3 v26.16b, v26.16b, v27.16b, v11.16b
    and v27.16b, v8.16b, v11.16b
    eor v27.16b, v27.16b, v19.16b
    and v28.16b, v11.16b, v19.16b
    eor v28.16b, v28.16b, v22.16b
    and v29.16b, v19.16b, v22.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v8.16b, v26.16b
    mov v11.16b, v27.16b
    mov v19.16b, v28.16b
    mov v22.16b, v29.16b
    eor v25.16b, v13.16b, v5.16b
    and v25.16b, v25.16b, v24.16b
    and v25.16b, v25.16b, v2.16b
    eor v26.16b, v13.16b, v2.16b
    and v26.16b, v26.16b, v5.16b
    eor3 v25.16b, v25.16b, v26.16b, v16.16b
    and v26.16b, v16.16b, v2.16b
    and v26.16b, v26.16b, v5.16b
    and v27.16b, v13.16b, v16.16b
    eor3 v26.16b, v26.16b, v27.16b, v24.16b
    and v27.16b, v16.16b, v24.16b
    eor v27.16b, v27.16b, v2.16b
    and v28.16b, v24.16b, v2.16b
    eor v28.16b, v28.16b, v5.16b
    and v29.16b, v2.16b, v5.16b
    eor v29.16b, v29.16b, v13.16b
    mov v13.16b, v25.16b
    mov v16.16b, v26.16b
    mov v24.16b, v27.16b
    mov v2.16b, v28.16b
    mov v5.16b, v29.16b
    eor v25.16b, v21.16b, v18.16b
    and v25.16b, v25.16b, v7.16b
    and v25.16b, v25.16b, v10.16b
    eor v26.16b, v21.16b, v10.16b
    and v26.16b, v26.16b, v18.16b
    eor3 v25.16b, v25.16b, v26.16b, v4.16b
    and v26.16b, v4.16b, v10.16b
    and v26.16b, v26.16b, v18.16b
    and v27.16b, v21.16b, v4.16b
    eor3 v26.16b, v26.16b, v27.16b, v7.16b
    and v27.16b, v4.16b, v7.16b
    eor v27.16b, v27.16b, v10.16b
    and v28.16b, v7.16b, v10.16b
    eor v28.16b, v28.16b, v18.16b
    and v29.16b, v10.16b, v18.16b
    eor v29.16b, v29.16b, v21.16b
    mov v21.16b, v25.16b
    mov v4.16b, v26.16b
    mov v7.16b, v27.16b
    mov v10.16b, v28.16b
    mov v18.16b, v29.16b
    eor v25.16b, v9.16b, v1.16b
    and v25.16b, v25.16b, v15.16b
    and v25.16b, v25.16b, v23.16b
    eor v26.16b, v9.16b, v23.16b
    and v26.16b, v26.16b, v1.16b
    eor3 v25.16b, v25.16b, v26.16b, v12.16b
    and v26.16b, v12.16b, v23.16b
    and v26.16b, v26.16b, v1.16b
    and v27.16b, v9.16b, v12.16b
    eor3 v26.16b, v26.16b, v27.16b, v15.16b
    and v27.16b, v12.16b, v15.16b
    eor v27.16b, v27.16b, v23.16b
    and v28.16b, v15.16b, v23.16b
    eor v28.16b, v28.16b, v1.16b
    and v29.16b, v23.16b, v1.16b
    eor v29.16b, v29.16b, v9.16b
    mov v9.16b, v25.16b
    mov v12.16b, v26.16b
    mov v15.16b, v27.16b
    mov v23.16b, v28.16b
    mov v1.16b, v29.16b
    eor v25.16b, v17.16b, v14.16b
    and v25.16b, v25.16b, v3.16b
    and v25.16b, v25.16b, v6.16b
    eor v26.16b, v17.16b, v6.16b
    and v26.16b, v26.16b, v14.16b
    eor3 v25.16b, v25.16b, v26.16b, v20.16b
    and v26.16b, v20.16b, v6.16b
    and v26.16b, v26.16b, v14.16b
    and v27.16b, v17.16b, v20.16b
    eor3 v26.16b, v26.16b, v27.16b, v3.16b
    and v27.16b, v20.16b, v3.16b
    eor v27.16b, v27.16b, v6.16b
    and v28.16b, v3.16b, v6.16b
    eor v28.16b, v28.16b, v14.16b
    and v29.16b, v6.16b, v14.16b
    eor v29.16b, v29.16b, v17.16b
    mov v17.16b, v25.16b
    mov v20.16b, v26.16b
    mov v3.16b, v27.16b
    mov v6.16b, v28.16b
    mov v14.16b, v29.16b
    eor3 v25.16b, v0.16b, v13.16b, v21.16b
    eor3 v25.16b, v25.16b, v9.16b, v17.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v13.2d, v31.2d, #63
    xar v28.2d, v21.2d, v31.2d, #60
    xar v29.2d, v9.2d, v31.2d, #43
    xar v30.2d, v17.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    eor3 v25.16b, v8.16b, v16.16b, v4.16b
    eor3 v25.16b, v25.16b, v12.16b, v20.16b
    xar v26.2d, v8.2d, v31.2d, #45
    xar v27.2d, v16.2d, v31.2d, #52
    xar v28.2d, v4.2d, v31.2d, #49
    xar v29.2d, v12.2d, v31.2d, #30
    xar v30.2d, v20.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    eor3 v25.16b, v11.16b, v24.16b, v7.16b
    eor3 v25.16b, v25.16b, v15.16b, v3.16b
    xar v26.2d, v11.2d, v31.2d, #36
    xar v27.2d, v24.2d, v31.2d, #29
    xar v28.2d, v7.2d, v31.2d, #6
    xar v29.2d, v15.2d, v31.2d, #55
    xar v30.2d, v3.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    eor3 v25.16b, v19.16b, v2.16b, v10.16b
    eor3 v25.16b, v25.16b, v23.16b, v6.16b
    xar v26.2d, v19.2d, v31.2d, #9
    xar v27.2d, v2.2d, v31.2d, #46
    xar v28.2d, v10.2d, v31.2d, #59
    xar v29.2d, v23.2d, v31.2d, #37
    xar v30.2d, v6.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    eor3 v25.16b, v22.16b, v5.16b, v18.16b
    eor3 v25.16b, v25.16b, v1.16b, v14.16b
    xar v26.2d, v22.2d, v31.2d, #50
    xar v27.2d, v5.2d, v31.2d, #21
    xar v28.2d, v18.2d, v31.2d, #11
    xar v29.2d, v1.2d, v31.2d, #44
    xar v30.2d, v14.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v18.16b
    and v25.16b, v25.16b, v24.16b
    and v25.16b, v25.16b, v6.16b
    eor v26.16b, v0.16b, v6.16b
    and v26.16b, v26.16b, v18.16b
    eor3 v25.16b, v25.16b, v26.16b, v12.16b
    and v26.16b, v12.16b, v6.16b
    and v26.16b, v26.16b, v18.16b
    and v27.16b, v0.16b, v12.16b
    eor3 v26.16b, v26.16b, v27.16b, v24.16b
    and v27.16b, v12.16b, v24.16b
    eor v27.16b, v27.16b, v6.16b
    and v28.16b, v24.16b, v6.16b
    eor v28.16b, v28.16b, v18.16b
    and v29.16b, v6.16b, v18.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v12.16b, v26.16b
    mov v24.16b, v27.16b
    mov v6.16b, v28.16b
    mov v18.16b, v29.16b
    eor v25.16b, v15.16b, v8.16b
    and v25.16b, v25.16b, v14.16b
    and v25.16b, v25.16b, v21.16b
    eor v26.16b, v15.16b, v21.16b
    and v26.16b, v26.16b, v8.16b
    eor3 v25.16b, v25.16b, v26.16b, v2.16b
    and v26.16b, v2.16b, v21.16b
    and v26.16b, v26.16b, v8.16b
    and v27.16b, v15.16b, v2.16b
    eor3 v26.16b, v26.16b, v27.16b, v14.16b
    and v27.16b, v2.16b, v14.16b
    eor v27.16b, v27.16b, v21.16b
    and v28.16b, v14.16b, v21.16b
    eor v28.16b, v28.16b, v8.16b
    and v29.16b, v21.16b, v8.16b
    eor v29.16b, v29.16b, v15.16b
    mov v15.16b, v25.16b
    mov v2.16b, v26.16b
    mov v14.16b, v27.16b
    mov v21.16b, v28.16b
    mov v8.16b, v29.16b
    eor v25.16b, v5.16b, v23.16b
    and v25.16b, v25.16b, v4.16b
    and v25.16b, v25.16b, v11.16b
    eor v26.16b, v5.16b, v11.16b
    and v26.16b, v26.16b, v23.16b
    eor3 v25.16b, v25.16b, v26.16b, v17.16b
    and v26.16b, v17.16b, v11.16b
    and v26.16b, v26.16b, v23.16b
    and v27.16b, v5.16b, v17.16b
    eor3 v26.16b, v26.16b, v27.16b, v4.16b
    and v27.16b, v17.16b, v4.16b
    eor v27.16b, v27.16b, v11.16b
    and v28.16b, v4.16b, v11.16b
    eor v28.16b, v28.16b, v23.16b
    and v29.16b, v11.16b, v23.16b
    eor v29.16b, v29.16b, v5.16b
    mov v5.16b, v25.16b
    mov v17.16b, v26.16b
    mov v4.16b, v27.16b
    mov v11.16b, v28.16b
    mov v23.16b, v29.16b
    eor v25.16b, v20.16b, v13.16b
    and v25.16b, v25.16b, v19.16b
    and v25.16b, v25.16b, v1.16b
    eor v26.16b, v20.16b, v1.16b
    and v26.16b, v26.16b, v13.16b
    eor3 v25.16b, v25.16b, v26.16b, v7.16b
    and v26.16b, v7.16b, v1.16b
    and v26.16b, v26.16b, v13.16b
    and v27.16b, v20.16b, v7.16b
    eor3 v26.16b, v26.16b, v27.16b, v19.16b
    and v27.16b, v7.16b, v19.16b
    eor v27.16b, v27.16b, v1.16b
    and v28.16b, v19.16b, v1.16b
    eor v28.16b, v28.16b, v13.16b
    and v29.16b, v1.16b, v13.16b
    eor v29.16b, v29.16b, v20.16b
    mov v20.16b, v25.16b
    mov v7.16b, v26.16b
    mov v19.16b, v27.16b
    mov v1.16b, v28.16b
    mov v13.16b, v29.16b
    eor v25.16b, v10.16b, v3.16b
    and v25.16b, v25.16b, v9.16b
    and v25.16b, v25.16b, v16.16b
    eor v26.16b, v10.16b, v16.16b
    and v26.16b, v26.16b, v3.16b
    eor3 v25.16b, v25.16b, v26.16b, v22.16b
    and v26.16b, v22.16b, v16.16b
    and v26.16b, v26.16b, v3.16b
    and v27.16b, v10.16b, v22.16b
    eor3 v26.16b, v26.16b, v27.16b, v9.16b
    and v27.16b, v22.16b, v9.16b
    eor v27.16b, v27.16b, v16.16b
    and v28.16b, v9.16b, v16.16b
    eor v28.16b, v28.16b, v3.16b
    and v29.16b, v16.16b, v3.16b
    eor v29.16b, v29.16b, v10.16b
    mov v10.16b, v25.16b
    mov v22.16b, v26.16b
    mov v9.16b, v27.16b
    mov v16.16b, v28.16b
    mov v3.16b, v29.16b
    eor3 v25.16b, v0.16b, v15.16b, v5.16b
    eor3 v25.16b, v25.16b, v20.16b, v10.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v15.2d, v31.2d, #63
    xar v28.2d, v5.2d, v31.2d, #60
    xar v29.2d, v20.2d, v31.2d, #43
    xar v30.2d, v10.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    eor3 v25.16b, v12.16b, v2.16b, v17.16b
    eor3 v25.16b, v25.16b, v7.16b, v22.16b
    xar v26.2d, v12.2d, v31.2d, #45
    xar v27.2d, v2.2d, v31.2d, #52
    xar v28.2d, v17.2d, v31.2d, #49
    xar v29.2d, v7.2d, v31.2d, #30
    xar v30.2d, v22.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    eor3 v25.16b, v24.16b, v14.16b, v4.16b
    eor3 v25.16b, v25.16b, v19.16b, v9.16b
    xar v26.2d, v24.2d, v31.2d, #36
    xar v27.2d, v14.2d, v31.2d, #29
    xar v28.2d, v4.2d, v31.2d, #6
    xar v29.2d, v19.2d, v31.2d, #55
    xar v30.2d, v9.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    eor3 v25.16b, v6.16b, v21.16b, v11.16b
    eor3 v25.16b, v25.16b, v1.16b, v16.16b
    xar v26.2d, v6.2d, v31.2d, #9
    xar v27.2d, v21.2d, v31.2d, #46
    xar v28.2d, v11.2d, v31.2d, #59
    xar v29.2d, v1.2d, v31.2d, #37
    xar v30.2d, v16.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    eor3 v25.16b, v18.16b, v8.16b, v23.16b
    eor3 v25.16b, v25.16b, v13.16b, v3.16b
    xar v26.2d, v18.2d, v31.2d, #50
    xar v27.2d, v8.2d, v31.2d, #21
    xar v28.2d, v23.2d, v31.2d, #11
    xar v29.2d, v13.2d, v31.2d, #44
    xar v30.2d, v3.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v23.16b
    and v25.16b, v25.16b, v14.16b
    and v25.16b, v25.16b, v16.16b
    eor v26.16b, v0.16b, v16.16b
    and v26.16b, v26.16b, v23.16b
    eor3 v25.16b, v25.16b, v26.16b, v7.16b
    and v26.16b, v7.16b, v16.16b
    and v26.16b, v26.16b, v23.16b
    and v27.16b, v0.16b, v7.16b
    eor3 v26.16b, v26.16b, v27.16b, v14.16b
    and v27.16b, v7.16b, v14.16b
    eor v27.16b, v27.16b, v16.16b
    and v28.16b, v14.16b, v16.16b
    eor v28.16b, v28.16b, v23.16b
    and v29.16b, v16.16b, v23.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v7.16b, v26.16b
    mov v14.16b, v27.16b
    mov v16.16b, v28.16b
    mov v23.16b, v29.16b
    eor v25.16b, v19.16b, v12.16b
    and v25.16b, v25.16b, v3.16b
    and v25.16b, v25.16b, v5.16b
    eor v26.16b, v19.16b, v5.16b
    and v26.16b, v26.16b, v12.16b
    eor3 v25.16b, v25.16b, v26.16b, v21.16b
    and v26.16b, v21.16b, v5.16b
    and v26.16b, v26.16b, v12.16b
    and v27.16b, v19.16b, v21.16b
    eor3 v26.16b, v26.16b, v27.16b, v3.16b
    and v27.16b, v21.16b, v3.16b
    eor v27.16b, v27.16b, v5.16b
    and v28.16b, v3.16b, v5.16b
    eor v28.16b, v28.16b, v12.16b
    and v29.16b, v5.16b, v12.16b
    eor v29.16b, v29.16b, v19.16b
    mov v19.16b, v25.16b
    mov v21.16b, v26.16b
    mov v3.16b, v27.16b
    mov v5.16b, v28.16b
    mov v12.16b, v29.16b
    eor v25.16b, v8.16b, v1.16b
    and v25.16b, v25.16b, v17.16b
    and v25.16b, v25.16b, v24.16b
    eor v26.16b, v8.16b, v24.16b
    and v26.16b, v26.16b, v1.16b
    eor3 v25.16b, v25.16b, v26.16b, v10.16b
    and v26.16b, v10.16b, v24.16b
    and v26.16b, v26.16b, v1.16b
    and v27.16b, v8.16b, v10.16b
    eor3 v26.16b, v26.16b, v27.16b, v17.16b
    and v27.16b, v10.16b, v17.16b
    eor v27.16b, v27.16b, v24.16b
    and v28.16b, v17.16b, v24.16b
    eor v28.16b, v28.16b, v1.16b
    and v29.16b, v24.16b, v1.16b
    eor v29.16b, v29.16b, v8.16b
    mov v8.16b, v25.16b
    mov v10.16b, v26.16b
    mov v17.16b, v27.16b
    mov v24.16b, v28.16b
    mov v1.16b, v29.16b
    eor v25.16b, v22.16b, v15.16b
    and v25.16b, v25.16b, v6.16b
    and v25.16b, v25.16b, v13.16b
    eor v26.16b, v22.16b, v13.16b
    and v26.16b, v26.16b, v15.16b
    eor3 v25.16b, v25.16b, v26.16b, v4.16b
    and v26.16b, v4.16b, v13.16b
    and v26.16b, v26.16b, v15.16b
    and v27.16b, v22.16b, v4.16b
    eor3 v26.16b, v26.16b, v27.16b, v6.16b
    and v27.16b, v4.16b, v6.16b
    eor v27.16b, v27.16b, v13.16b
    and v28.16b, v6.16b, v13.16b
    eor v28.16b, v28.16b, v15.16b
    and v29.16b, v13.16b, v15.16b
    eor v29.16b, v29.16b, v22.16b
    mov v22.16b, v25.16b
    mov v4.16b, v26.16b
    mov v6.16b, v27.16b
    mov v13.16b, v28.16b
    mov v15.16b, v29.16b
    eor v25.16b, v11.16b, v9.16b
    and v25.16b, v25.16b, v20.16b
    and v25.16b, v25.16b, v2.16b
    eor v26.16b, v11.16b, v2.16b
    and v26.16b, v26.16b, v9.16b
    eor3 v25.16b, v25.16b, v26.16b, v18.16b
    and v26.16b, v18.16b, v2.16b
    and v26.16b, v26.16b, v9.16b
    and v27.16b, v11.16b, v18.16b
    eor3 v26.16b, v26.16b, v27.16b, v20.16b
    and v27.16b, v18.16b, v20.16b
    eor v27.16b, v27.16b, v2.16b
    and v28.16b, v20.16b, v2.16b
    eor v28.16b, v28.16b, v9.16b
    and v29.16b, v2.16b, v9.16b
    eor v29.16b, v29.16b, v11.16b
    mov v11.16b, v25.16b
    mov v18.16b, v26.16b
    mov v20.16b, v27.16b
    mov v2.16b, v28.16b
    mov v9.16b, v29.16b
    eor3 v25.16b, v0.16b, v19.16b, v8.16b
    eor3 v25.16b, v25.16b, v22.16b, v11.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v19.2d, v31.2d, #63
    xar v28.2d, v8.2d, v31.2d, #60
    xar v29.2d, v22.2d, v31.2d, #43
    xar v30.2d, v11.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    eor3 v25.16b, v7.16b, v21.16b, v10.16b
    eor3 v25.16b, v25.16b, v4.16b, v18.16b
    xar v26.2d, v7.2d, v31.2d, #45
    xar v27.2d, v21.2d, v31.2d, #52
    xar v28.2d, v10.2d, v31.2d, #49
    xar v29.2d, v4.2d, v31.2d, #30
    xar v30.2d, v18.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    eor3 v25.16b, v14.16b, v3.16b, v17.16b
    eor3 v25.16b, v25.16b, v6.16b, v20.16b
    xar v26.2d, v14.2d, v31.2d, #36
    xar v27.2d, v3.2d, v31.2d, #29
    xar v28.2d, v17.2d, v31.2d, #6
    xar v29.2d, v6.2d, v31.2d, #55
    xar v30.2d, v20.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    eor3 v25.16b, v16.16b, v5.16b, v24.16b
    eor3 v25.16b, v25.16b, v13.16b, v2.16b
    xar v26.2d, v16.2d, v31.2d, #9
    xar v27.2d, v5.2d, v31.2d, #46
    xar v28.2d, v24.2d, v31.2d, #59
    xar v29.2d, v13.2d, v31.2d, #37
    xar v30.2d, v2.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    eor3 v25.16b, v23.16b, v12.16b, v1.16b
    eor3 v25.16b, v25.16b, v15.16b, v9.16b
    xar v26.2d, v23.2d, v31.2d, #50
    xar v27.2d, v12.2d, v31.2d, #21
    xar v28.2d, v1.2d, v31.2d, #11
    xar v29.2d, v15.2d, v31.2d, #44
    xar v30.2d, v9.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v1.16b
    and v25.16b, v25.16b, v3.16b
    and v25.16b, v25.16b, v2.16b
    eor v26.16b, v0.16b, v2.16b
    and v26.16b, v26.16b, v1.16b
    eor3 v25.16b, v25.16b, v26.16b, v4.16b
    and v26.16b, v4.16b, v2.16b
    and v26.16b, v26.16b, v1.16b
    and v27.16b, v0.16b, v4.16b
    eor3 v26.16b, v26.16b, v27.16b, v3.16b
    and v27.16b, v4.16b, v3.16b
    eor v27.16b, v27.16b, v2.16b
    and v28.16b, v3.16b, v2.16b
    eor v28.16b, v28.16b, v1.16b
    and v29.16b, v2.16b, v1.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v4.16b, v26.16b
    mov v3.16b, v27.16b
    mov v2.16b, v28.16b
    mov v1.16b, v29.16b
    eor v25.16b, v6.16b, v7.16b
    and v25.16b, v25.16b, v9.16b
    and v25.16b, v25.16b, v8.16b
    eor v26.16b, v6.16b, v8.16b
    and v26.16b, v26.16b, v7.16b
    eor3 v25.16b, v25.16b, v26.16b, v5.16b
    and v26.16b, v5.16b, v8.16b
    and v26.16b, v26.16b, v7.16b
    and v27.16b, v6.16b, v5.16b
    eor3 v26.16b, v26.16b, v27.16b, v9.16b
    and v27.16b, v5.16b, v9.16b
    eor v27.16b, v27.16b, v8.16b
    and v28.16b, v9.16b, v8.16b
    eor v28.16b, v28.16b, v7.16b
    and v29.16b, v8.16b, v7.16b
    eor v29.16b, v29.16b, v6.16b
    mov v6.16b, v25.16b
    mov v5.16b, v26.16b
    mov v9.16b, v27.16b
    mov v8.16b, v28.16b
    mov v7.16b, v29.16b
    eor v25.16b, v12.16b, v13.16b
    and v25.16b, v25.16b, v10.16b
    and v25.16b, v25.16b, v14.16b
    eor v26.16b, v12.16b, v14.16b
    and v26.16b, v26.16b, v13.16b
    eor3 v25.16b, v25.16b, v26.16b, v11.16b
    and v26.16b, v11.16b, v14.16b
    and v26.16b, v26.16b, v13.16b
    and v27.16b, v12.16b, v11.16b
    eor3 v26.16b, v26.16b, v27.16b, v10.16b
    and v27.16b, v11.16b, v10.16b
    eor v27.16b, v27.16b, v14.16b
    and v28.16b, v10.16b, v14.16b
    eor v28.16b, v28.16b, v13.16b
    and v29.16b, v14.16b, v13.16b
    eor v29.16b, v29.16b, v12.16b
    mov v12.16b, v25.16b
    mov v11.16b, v26.16b
    mov v10.16b, v27.16b
    mov v14.16b, v28.16b
    mov v13.16b, v29.16b
    eor v25.16b, v18.16b, v19.16b
    and v25.16b, v25.16b, v16.16b
    and v25.16b, v25.16b, v15.16b
    eor v26.16b, v18.16b, v15.16b
    and v26.16b, v26.16b, v19.16b
    eor3 v25.16b, v25.16b, v26.16b, v17.16b
    and v26.16b, v17.16b, v15.16b
    and v26.16b, v26.16b, v19.16b
    and v27.16b, v18.16b, v17.16b
    eor3 v26.16b, v26.16b, v27.16b, v16.16b
    and v27.16b, v17.16b, v16.16b
    eor v27.16b, v27.16b, v15.16b
    and v28.16b, v16.16b, v15.16b
    eor v28.16b, v28.16b, v19.16b
    and v29.16b, v15.16b, v19.16b
    eor v29.16b, v29.16b, v18.16b
    mov v18.16b, v25.16b
    mov v17.16b, v26.16b
    mov v16.16b, v27.16b
    mov v15.16b, v28.16b
    mov v19.16b, v29.16b
    eor v25.16b, v24.16b, v20.16b
    and v25.16b, v25.16b, v22.16b
    and v25.16b, v25.16b, v21.16b
    eor v26.16b, v24.16b, v21.16b
    and v26.16b, v26.16b, v20.16b
    eor3 v25.16b, v25.16b, v26.16b, v23.16b
    and v26.16b, v23.16b, v21.16b
    and v26.16b, v26.16b, v20.16b
    and v27.16b, v24.16b, v23.16b
    eor3 v26.16b, v26.16b, v27.16b, v22.16b
    and v27.16b, v23.16b, v22.16b
    eor v27.16b, v27.16b, v21.16b
    and v28.16b, v22.16b, v21.16b
    eor v28.16b, v28.16b, v20.16b
    and v29.16b, v21.16b, v20.16b
    eor v29.16b, v29.16b, v24.16b
    mov v24.16b, v25.16b
    mov v23.16b, v26.16b
    mov v22.16b, v27.16b
    mov v21.16b, v28.16b
    mov v20.16b, v29.16b
    eor3 v25.16b, v0.16b, v6.16b, v12.16b
    eor3 v25.16b, v25.16b, v18.16b, v24.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v6.2d, v31.2d, #63
    xar v28.2d, v12.2d, v31.2d, #60
    xar v29.2d, v18.2d, v31.2d, #43
    xar v30.2d, v24.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    eor3 v25.16b, v4.16b, v5.16b, v11.16b
    eor3 v25.16b, v25.16b, v17.16b, v23.16b
    xar v26.2d, v4.2d, v31.2d, #45
    xar v27.2d, v5.2d, v31.2d, #52
    xar v28.2d, v11.2d, v31.2d, #49
    xar v29.2d, v17.2d, v31.2d, #30
    xar v30.2d, v23.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    eor3 v25.16b, v3.16b, v9.16b, v10.16b
    eor3 v25.16b, v25.16b, v16.16b, v22.16b
    xar v26.2d, v3.2d, v31.2d, #36
    xar v27.2d, v9.2d, v31.2d, #29
    xar v28.2d, v10.2d, v31.2d, #6
    xar v29.2d, v16.2d, v31.2d, #55
    xar v30.2d, v22.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    eor3 v25.16b, v2.16b, v8.16b, v14.16b
    eor3 v25.16b, v25.16b, v15.16b, v21.16b
    xar v26.2d, v2.2d, v31.2d, #9
    xar v27.2d, v8.2d, v31.2d, #46
    xar v28.2d, v14.2d, v31.2d, #59
    xar v29.2d, v15.2d, v31.2d, #37
    xar v30.2d, v21.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    eor3 v25.16b, v1.16b, v7.16b, v13.16b
    eor3 v25.16b, v25.16b, v19.16b, v20.16b
    xar v26.2d, v1.2d, v31.2d, #50
    xar v27.2d, v7.2d, v31.2d, #21
    xar v28.2d, v13.2d, v31.2d, #11
    xar v29.2d, v19.2d, v31.2d, #44
    xar v30.2d, v20.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v13.16b
    and v25.16b, v25.16b, v9.16b
    and v25.16b, v25.16b, v21.16b
    eor v26.16b, v0.16b, v21.16b
    and v26.16b, v26.16b, v13.16b
    eor3 v25.16b, v25.16b, v26.16b, v17.16b
    and v26.16b, v17.16b, v21.16b
    and v26.16b, v26.16b, v13.16b
    and v27.16b, v0.16b, v17.16b
    eor3 v26.16b, v26.16b, v27.16b, v9.16b
    and v27.16b, v17.16b, v9.16b
    eor v27.16b, v27.16b, v21.16b
    and v28.16b, v9.16b, v21.16b
    eor v28.16b, v28.16b, v13.16b
    and v29.16b, v21.16b, v13.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v17.16b, v26.16b
    mov v9.16b, v27.16b
    mov v21.16b, v28.16b
    mov v13.16b, v29.16b
    eor v25.16b, v16.16b, v4.16b
    and v25.16b, v25.16b, v20.16b
    and v25.16b, v25.16b, v12.16b
    eor v26.16b, v16.16b, v12.16b
    and v26.16b, v26.16b, v4.16b
    eor3 v25.16b, v25.16b, v26.16b, v8.16b
    and v26.16b, v8.16b, v12.16b
    and v26.16b, v26.16b, v4.16b
    and v27.16b, v16.16b, v8.16b
    eor3 v26.16b, v26.16b, v27.16b, v20.16b
    and v27.16b, v8.16b, v20.16b
    eor v27.16b, v27.16b, v12.16b
    and v28.16b, v20.16b, v12.16b
    eor v28.16b, v28.16b, v4.16b
    and v29.16b, v12.16b, v4.16b
    eor v29.16b, v29.16b, v16.16b
    mov v16.16b, v25.16b
    mov v8.16b, v26.16b
    mov v20.16b, v27.16b
    mov v12.16b, v28.16b
    mov v4.16b, v29.16b
    eor v25.16b, v7.16b, v15.16b
    and v25.16b, v25.16b, v11.16b
    and v25.16b, v25.16b, v3.16b
    eor v26.16b, v7.16b, v3.16b
    and v26.16b, v26.16b, v15.16b
    eor3 v25.16b, v25.16b, v26.16b, v24.16b
    and v26.16b, v24.16b, v3.16b
    and v26.16b, v26.16b, v15.16b
    and v27.16b, v7.16b, v24.16b
    eor3 v26.16b, v26.16b, v27.16b, v11.16b
    and v27.16b, v24.16b, v11.16b
    eor v27.16b, v27.16b, v3.16b
    and v28.16b, v11.16b, v3.16b
    eor v28.16b, v28.16b, v15.16b
    and v29.16b, v3.16b, v15.16b
    eor v29.16b, v29.16b, v7.16b
    mov v7.16b, v25.16b
    mov v24.16b, v26.16b
    mov v11.16b, v27.16b
    mov v3.16b, v28.16b
    mov v15.16b, v29.16b
    eor v25.16b, v23.16b, v6.16b
    and v25.16b, v25.16b, v2.16b
    and v25.16b, v25.16b, v19.16b
    eor v26.16b, v23.16b, v19.16b
    and v26.16b, v26.16b, v6.16b
    eor3 v25.16b, v25.16b, v26.16b, v10.16b
    and v26.16b, v10.16b, v19.16b
    and v26.16b, v26.16b, v6.16b
    and v27.16b, v23.16b, v10.16b
    eor3 v26.16b, v26.16b, v27.16b, v2.16b
    and v27.16b, v10.16b, v2.16b
    eor v27.16b, v27.16b, v19.16b
    and v28.16b, v2.16b, v19.16b
    eor v28.16b, v28.16b, v6.16b
    and v29.16b, v19.16b, v6.16b
    eor v29.16b, v29.16b, v23.16b
    mov v23.16b, v25.16b
    mov v10.16b, v26.16b
    mov v2.16b, v27.16b
    mov v19.16b, v28.16b
    mov v6.16b, v29.16b
    eor v25.16b, v14.16b, v22.16b
    and v25.16b, v25.16b, v18.16b
    and v25.16b, v25.16b, v5.16b
    eor v26.16b, v14.16b, v5.16b
    and v26.16b, v26.16b, v22.16b
    eor3 v25.16b, v25.16b, v26.16b, v1.16b
    and v26.16b, v1.16b, v5.16b
    and v26.16b, v26.16b, v22.16b
    and v27.16b, v14.16b, v1.16b
    eor3 v26.16b, v26.16b, v27.16b, v18.16b
    and v27.16b, v1.16b, v18.16b
    eor v27.16b, v27.16b, v5.16b
    and v28.16b, v18.16b, v5.16b
    eor v28.16b, v28.16b, v22.16b
    and v29.16b, v5.16b, v22.16b
    eor v29.16b, v29.16b, v14.16b
    mov v14.16b, v25.16b
    mov v1.16b, v26.16b
    mov v18.16b, v27.16b
    mov v5.16b, v28.16b
    mov v22.16b, v29.16b
    eor3 v25.16b, v0.16b, v16.16b, v7.16b
    eor3 v25.16b, v25.16b, v23.16b, v14.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v16.2d, v31.2d, #63
    xar v28.2d, v7.2d, v31.2d, #60
    xar v29.2d, v23.2d, v31.2d, #43
    xar v30.2d, v14.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    eor3 v25.16b, v17.16b, v8.16b, v24.16b
    eor3 v25.16b, v25.16b, v10.16b, v1.16b
    xar v26.2d, v17.2d, v31.2d, #45
    xar v27.2d, v8.2d, v31.2d, #52
    xar v28.2d, v24.2d, v31.2d, #49
    xar v29.2d, v10.2d, v31.2d, #30
    xar v30.2d, v1.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    eor3 v25.16b, v9.16b, v20.16b, v11.16b
    eor3 v25.16b, v25.16b, v2.16b, v18.16b
    xar v26.2d, v9.2d, v31.2d, #36
    xar v27.2d, v20.2d, v31.2d, #29
    xar v28.2d, v11.2d, v31.2d, #6
    xar v29.2d, v2.2d, v31.2d, #55
    xar v30.2d, v18.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    eor3 v25.16b, v21.16b, v12.16b, v3.16b
    eor3 v25.16b, v25.16b, v19.16b, v5.16b
    xar v26.2d, v21.2d, v31.2d, #9
    xar v27.2d, v12.2d, v31.2d, #46
    xar v28.2d, v3.2d, v31.2d, #59
    xar v29.2d, v19.2d, v31.2d, #37
    xar v30.2d, v5.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    eor3 v25.16b, v13.16b, v4.16b, v15.16b
    eor3 v25.16b, v25.16b, v6.16b, v22.16b
    xar v26.2d, v13.2d, v31.2d, #50
    xar v27.2d, v4.2d, v31.2d, #21
    xar v28.2d, v15.2d, v31.2d, #11
    xar v29.2d, v6.2d, v31.2d, #44
    xar v30.2d, v22.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v15.16b
    and v25.16b, v25.16b, v20.16b
    and v25.16b, v25.16b, v5.16b
    eor v26.16b, v0.16b, v5.16b
    and v26.16b, v26.16b, v15.16b
    eor3 v25.16b, v25.16b, v26.16b, v10.16b
    and v26.16b, v10.16b, v5.16b
    and v26.16b, v26.16b, v15.16b
    and v27.16b, v0.16b, v10.16b
    eor3 v26.16b, v26.16b, v27.16b, v20.16b
    and v27.16b, v10.16b, v20.16b
    eor v27.16b, v27.16b, v5.16b
    and v28.16b, v20.16b, v5.16b
    eor v28.16b, v28.16b, v15.16b
    and v29.16b, v5.16b, v15.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v10.16b, v26.16b
    mov v20.16b, v27.16b
    mov v5.16b, v28.16b
    mov v15.16b, v29.16b
    eor v25.16b, v2.16b, v17.16b
    and v25.16b, v25.16b, v22.16b
    and v25.16b, v25.16b, v7.16b
    eor v26.16b, v2.16b, v7.16b
    and v26.16b, v26.16b, v17.16b
    eor3 v25.16b, v25.16b, v26.16b, v12.16b
    and v26.16b, v12.16b, v7.16b
    and v26.16b, v26.16b, v17.16b
    and v27.16b, v2.16b, v12.16b
    eor3 v26.16b, v26.16b, v27.16b, v22.16b
    and v27.16b, v12.16b, v22.16b
    eor v27.16b, v27.16b, v7.16b
    and v28.16b, v22.16b, v7.16b
    eor v28.16b, v28.16b, v17.16b
    and v29.16b, v7.16b, v17.16b
    eor v29.16b, v29.16b, v2.16b
    mov v2.16b, v25.16b
    mov v12.16b, v26.16b
    mov v22.16b, v27.16b
    mov v7.16b, v28.16b
    mov v17.16b, v29.16b
    eor v25.16b, v4.16b, v19.16b
    and v25.16b, v25.16b, v24.16b
    and v25.16b, v25.16b, v9.16b
    eor v26.16b, v4.16b, v9.16b
    and v26.16b, v26.16b, v19.16b
    eor3 v25.16b, v25.16b, v26.16b, v14.16b
    and v26.16b, v14.16b, v9.16b
    and v26.16b, v26.16b, v19.16b
    and v27.16b, v4.16b, v14.16b
    eor3 v26.16b, v26.16b, v27.16b, v24.16b
    and v27.16b, v14.16b, v24.16b
    eor v27.16b, v27.16b, v9.16b
    and v28.16b, v24.16b, v9.16b
    eor v28.16b, v28.16b, v19.16b
    and v29.16b, v9.16b, v19.16b
    eor v29.16b, v29.16b, v4.16b
    mov v4.16b, v25.16b
    mov v14.16b, v26.16b
    mov v24.16b, v27.16b
    mov v9.16b, v28.16b
    mov v19.16b, v29.16b
    eor v25.16b, v1.16b, v16.16b
    and v25.16b, v25.16b, v21.16b
    and v25.16b, v25.16b, v6.16b
    eor v26.16b, v1.16b, v6.16b
    and v26.16b, v26.16b, v16.16b
    eor3 v25.16b, v25.16b, v26.16b, v11.16b
    and v26.16b, v11.16b, v6.16b
    and v26.16b, v26.16b, v16.16b
    and v27.16b, v1.16b, v11.16b
    eor3 v26.16b, v26.16b, v27.16b, v21.16b
    and v27.16b, v11.16b, v21.16b
    eor v27.16b, v27.16b, v6.16b
    and v28.16b, v21.16b, v6.16b
    eor v28.16b, v28.16b, v16.16b
    and v29.16b, v6.16b, v16.16b
    eor v29.16b, v29.16b, v1.16b
    mov v1.16b, v25.16b
    mov v11.16b, v26.16b
    mov v21.16b, v27.16b
    mov v6.16b, v28.16b
    mov v16.16b, v29.16b
    eor v25.16b, v3.16b, v18.16b
    and v25.16b, v25.16b, v23.16b
    and v25.16b, v25.16b, v8.16b
    eor v26.16b, v3.16b, v8.16b
    and v26.16b, v26.16b, v18.16b
    eor3 v25.16b, v25.16b, v26.16b, v13.16b
    and v26.16b, v13.16b, v8.16b
    and v26.16b, v26.16b, v18.16b
    and v27.16b, v3.16b, v13.16b
    eor3 v26.16b, v26.16b, v27.16b, v23.16b
    and v27.16b, v13.16b, v23.16b
    eor v27.16b, v27.16b, v8.16b
    and v28.16b, v23.16b, v8.16b
    eor v28.16b, v28.16b, v18.16b
    and v29.16b, v8.16b, v18.16b
    eor v29.16b, v29.16b, v3.16b
    mov v3.16b, v25.16b
    mov v13.16b, v26.16b
    mov v23.16b, v27.16b
    mov v8.16b, v28.16b
    mov v18.16b, v29.16b
    eor3 v25.16b, v0.16b, v2.16b, v4.16b
    eor3 v25.16b, v25.16b, v1.16b, v3.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v2.2d, v31.2d, #63
    xar v28.2d, v4.2d, v31.2d, #60
    xar v29.2d, v1.2d, v31.2d, #43
    xar v30.2d, v3.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    eor3 v25.16b, v10.16b, v12.16b, v14.16b
    eor3 v25.16b, v25.16b, v11.16b, v13.16b
    xar v26.2d, v10.2d, v31.2d, #45
    xar v27.2d, v12.2d, v31.2d, #52
    xar v28.2d, v14.2d, v31.2d, #49
    xar v29.2d, v11.2d, v31.2d, #30
    xar v30.2d, v13.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    eor3 v25.16b, v20.16b, v22.16b, v24.16b
    eor3 v25.16b, v25.16b, v21.16b, v23.16b
    xar v26.2d, v20.2d, v31.2d, #36
    xar v27.2d, v22.2d, v31.2d, #29
    xar v28.2d, v24.2d, v31.2d, #6
    xar v29.2d, v21.2d, v31.2d, #55
    xar v30.2d, v23.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    eor3 v25.16b, v5.16b, v7.16b, v9.16b
    eor3 v25.16b, v25.16b, v6.16b, v8.16b
    xar v26.2d, v5.2d, v31.2d, #9
    xar v27.2d, v7.2d, v31.2d, #46
    xar v28.2d, v9.2d, v31.2d, #59
    xar v29.2d, v6.2d, v31.2d, #37
    xar v30.2d, v8.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    eor3 v25.16b, v15.16b, v17.16b, v19.16b
    eor3 v25.16b, v25.16b, v16.16b, v18.16b
    xar v26.2d, v15.2d, v31.2d, #50
    xar v27.2d, v17.2d, v31.2d, #21
    xar v28.2d, v19.2d, v31.2d, #11
    xar v29.2d, v16.2d, v31.2d, #44
    xar v30.2d, v18.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v19.16b
    and v25.16b, v25.16b, v22.16b
    and v25.16b, v25.16b, v8.16b
    eor v26.16b, v0.16b, v8.16b
    and v26.16b, v26.16b, v19.16b
    eor3 v25.16b, v25.16b, v26.16b, v11.16b
    and v26.16b, v11.16b, v8.16b
    and v26.16b, v26.16b, v19.16b
    and v27.16b, v0.16b, v11.16b
    eor3 v26.16b, v26.16b, v27.16b, v22.16b
    and v27.16b, v11.16b, v22.16b
    eor v27.16b, v27.16b, v8.16b
    and v28.16b, v22.16b, v8.16b
    eor v28.16b, v28.16b, v19.16b
    and v29.16b, v8.16b, v19.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v11.16b, v26.16b
    mov v22.16b, v27.16b
    mov v8.16b, v28.16b
    mov v19.16b, v29.16b
    eor v25.16b, v21.16b, v10.16b
    and v25.16b, v25.16b, v18.16b
    and v25.16b, v25.16b, v4.16b
    eor v26.16b, v21.16b, v4.16b
    and v26.16b, v26.16b, v10.16b
    eor3 v25.16b, v25.16b, v26.16b, v7.16b
    and v26.16b, v7.16b, v4.16b
    and v26.16b, v26.16b, v10.16b
    and v27.16b, v21.16b, v7.16b
    eor3 v26.16b, v26.16b, v27.16b, v18.16b
    and v27.16b, v7.16b, v18.16b
    eor v27.16b, v27.16b, v4.16b
    and v28.16b, v18.16b, v4.16b
    eor v28.16b, v28.16b, v10.16b
    and v29.16b, v4.16b, v10.16b
    eor v29.16b, v29.16b, v21.16b
    mov v21.16b, v25.16b
    mov v7.16b, v26.16b
    mov v18.16b, v27.16b
    mov v4.16b, v28.16b
    mov v10.16b, v29.16b
    eor v25.16b, v17.16b, v6.16b
    and v25.16b, v25.16b, v14.16b
    and v25.16b, v25.16b, v20.16b
    eor v26.16b, v17.16b, v20.16b
    and v26.16b, v26.16b, v6.16b
    eor3 v25.16b, v25.16b, v26.16b, v3.16b
    and v26.16b, v3.16b, v20.16b
    and v26.16b, v26.16b, v6.16b
    and v27.16b, v17.16b, v3.16b
    eor3 v26.16b, v26.16b, v27.16b, v14.16b
    and v27.16b, v3.16b, v14.16b
    eor v27.16b, v27.16b, v20.16b
    and v28.16b, v14.16b, v20.16b
    eor v28.16b, v28.16b, v6.16b
    and v29.16b, v20.16b, v6.16b
    eor v29.16b, v29.16b, v17.16b
    mov v17.16b, v25.16b
    mov v3.16b, v26.16b
    mov v14.16b, v27.16b
    mov v20.16b, v28.16b
    mov v6.16b, v29.16b
    eor v25.16b, v13.16b, v2.16b
    and v25.16b, v25.16b, v5.16b
    and v25.16b, v25.16b, v16.16b
    eor v26.16b, v13.16b, v16.16b
    and v26.16b, v26.16b, v2.16b
    eor3 v25.16b, v25.16b, v26.16b, v24.16b
    and v26.16b, v24.16b, v16.16b
    and v26.16b, v26.16b, v2.16b
    and v27.16b, v13.16b, v24.16b
    eor3 v26.16b, v26.16b, v27.16b, v5.16b
    and v27.16b, v24.16b, v5.16b
    eor v27.16b, v27.16b, v16.16b
    and v28.16b, v5.16b, v16.16b
    eor v28.16b, v28.16b, v2.16b
    and v29.16b, v16.16b, v2.16b
    eor v29.16b, v29.16b, v13.16b
    mov v13.16b, v25.16b
    mov v24.16b, v26.16b
    mov v5.16b, v27.16b
    mov v16.16b, v28.16b
    mov v2.16b, v29.16b
    eor v25.16b, v9.16b, v23.16b
    and v25.16b, v25.16b, v1.16b
    and v25.16b, v25.16b, v12.16b
    eor v26.16b, v9.16b, v12.16b
    and v26.16b, v26.16b, v23.16b
    eor3 v25.16b, v25.16b, v26.16b, v15.16b
    and v26.16b, v15.16b, v12.16b
    and v26.16b, v26.16b, v23.16b
    and v27.16b, v9.16b, v15.16b
    eor3 v26.16b, v26.16b, v27.16b, v1.16b
    and v27.16b, v15.16b, v1.16b
    eor v27.16b, v27.16b, v12.16b
    and v28.16b, v1.16b, v12.16b
    eor v28.16b, v28.16b, v23.16b
    and v29.16b, v12.16b, v23.16b
    eor v29.16b, v29.16b, v9.16b
    mov v9.16b, v25.16b
    mov v15.16b, v26.16b
    mov v1.16b, v27.16b
    mov v12.16b, v28.16b
    mov v23.16b, v29.16b
    eor3 v25.16b, v0.16b, v21.16b, v17.16b
    eor3 v25.16b, v25.16b, v13.16b, v9.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v21.2d, v31.2d, #63
    xar v28.2d, v17.2d, v31.2d, #60
    xar v29.2d, v13.2d, v31.2d, #43
    xar v30.2d, v9.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    eor3 v25.16b, v11.16b, v7.16b, v3.16b
    eor3 v25.16b, v25.16b, v24.16b, v15.16b
    xar v26.2d, v11.2d, v31.2d, #45
    xar v27.2d, v7.2d, v31.2d, #52
    xar v28.2d, v3.2d, v31.2d, #49
    xar v29.2d, v24.2d, v31.2d, #30
    xar v30.2d, v15.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    eor3 v25.16b, v22.16b, v18.16b, v14.16b
    eor3 v25.16b, v25.16b, v5.16b, v1.16b
    xar v26.2d, v22.2d, v31.2d, #36
    xar v27.2d, v18.2d, v31.2d, #29
    xar v28.2d, v14.2d, v31.2d, #6
    xar v29.2d, v5.2d, v31.2d, #55
    xar v30.2d, v1.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    eor3 v25.16b, v8.16b, v4.16b, v20.16b
    eor3 v25.16b, v25.16b, v16.16b, v12.16b
    xar v26.2d, v8.2d, v31.2d, #9
    xar v27.2d, v4.2d, v31.2d, #46
    xar v28.2d, v20.2d, v31.2d, #59
    xar v29.2d, v16.2d, v31.2d, #37
    xar v30.2d, v12.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    eor3 v25.16b, v19.16b, v10.16b, v6.16b
    eor3 v25.16b, v25.16b, v2.16b, v23.16b
    xar v26.2d, v19.2d, v31.2d, #50
    xar v27.2d, v10.2d, v31.2d, #21
    xar v28.2d, v6.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #44
    xar v30.2d, v23.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v6.16b
    and v25.16b, v25.16b, v18.16b
    and v25.16b, v25.16b, v12.16b
    eor v26.16b, v0.16b, v12.16b
    and v26.16b, v26.16b, v6.16b
    eor3 v25.16b, v25.16b, v26.16b, v24.16b
    and v26.16b, v24.16b, v12.16b
    and v26.16b, v26.16b, v6.16b
    and v27.16b, v0.16b, v24.16b
    eor3 v26.16b, v26.16b, v27.16b, v18.16b
    and v27.16b, v24.16b, v18.16b
    eor v27.16b, v27.16b, v12.16b
    and v28.16b, v18.16b, v12.16b
    eor v28.16b, v28.16b, v6.16b
    and v29.16b, v12.16b, v6.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v24.16b, v26.16b
    mov v18.16b, v27.16b
    mov v12.16b, v28.16b
    mov v6.16b, v29.16b
    eor v25.16b, v5.16b, v11.16b
    and v25.16b, v25.16b, v23.16b
    and v25.16b, v25.16b, v17.16b
    eor v26.16b, v5.16b, v17.16b
    and v26.16b, v26.16b, v11.16b
    eor3 v25.16b, v25.16b, v26.16b, v4.16b
    and v26.16b, v4.16b, v17.16b
    and v26.16b, v26.16b, v11.16b
    and v27.16b, v5.16b, v4.16b
    eor3 v26.16b, v26.16b, v27.16b, v23.16b
    and v27.16b, v4.16b, v23.16b
    eor v27.16b, v27.16b, v17.16b
    and v28.16b, v23.16b, v17.16b
    eor v28.16b, v28.16b, v11.16b
    and v29.16b, v17.16b, v11.16b
    eor v29.16b, v29.16b, v5.16b
    mov v5.16b, v25.16b
    mov v4.16b, v26.16b
    mov v23.16b, v27.16b
    mov v17.16b, v28.16b
    mov v11.16b, v29.16b
    eor v25.16b, v10.16b, v16.16b
    and v25.16b, v25.16b, v3.16b
    and v25.16b, v25.16b, v22.16b
    eor v26.16b, v10.16b, v22.16b
    and v26.16b, v26.16b, v16.16b
    eor3 v25.16b, v25.16b, v26.16b, v9.16b
    and v26.16b, v9.16b, v22.16b
    and v26.16b, v26.16b, v16.16b
    and v27.16b, v10.16b, v9.16b
    eor3 v26.16b, v26.16b, v27.16b, v3.16b
    and v27.16b, v9.16b, v3.16b
    eor v27.16b, v27.16b, v22.16b
    and v28.16b, v3.16b, v22.16b
    eor v28.16b, v28.16b, v16.16b
    and v29.16b, v22.16b, v16.16b
    eor v29.16b, v29.16b, v10.16b
    mov v10.16b, v25.16b
    mov v9.16b, v26.16b
    mov v3.16b, v27.16b
    mov v22.16b, v28.16b
    mov v16.16b, v29.16b
    eor v25.16b, v15.16b, v21.16b
    and v25.16b, v25.16b, v8.16b
    and v25.16b, v25.16b, v2.16b
    eor v26.16b, v15.16b, v2.16b
    and v26.16b, v26.16b, v21.16b
    eor3 v25.16b, v25.16b, v26.16b, v14.16b
    and v26.16b, v14.16b, v2.16b
    and v26.16b, v26.16b, v21.16b
    and v27.16b, v15.16b, v14.16b
    eor3 v26.16b, v26.16b, v27.16b, v8.16b
    and v27.16b, v14.16b, v8.16b
    eor v27.16b, v27.16b, v2.16b
    and v28.16b, v8.16b, v2.16b
    eor v28.16b, v28.16b, v21.16b
    and v29.16b, v2.16b, v21.16b
    eor v29.16b, v29.16b, v15.16b
    mov v15.16b, v25.16b
    mov v14.16b, v26.16b
    mov v8.16b, v27.16b
    mov v2.16b, v28.16b
    mov v21.16b, v29.16b
    eor v25.16b, v20.16b, v1.16b
    and v25.16b, v25.16b, v13.16b
    and v25.16b, v25.16b, v7.16b
    eor v26.16b, v20.16b, v7.16b
    and v26.16b, v26.16b, v1.16b
    eor3 v25.16b, v25.16b, v26.16b, v19.16b
    and v26.16b, v19.16b, v7.16b
    and v26.16b, v26.16b, v1.16b
    and v27.16b, v20.16b, v19.16b
    eor3 v26.16b, v26.16b, v27.16b, v13.16b
    and v27.16b, v19.16b, v13.16b
    eor v27.16b, v27.16b, v7.16b
    and v28.16b, v13.16b, v7.16b
    eor v28.16b, v28.16b, v1.16b
    and v29.16b, v7.16b, v1.16b
    eor v29.16b, v29.16b, v20.16b
    mov v20.16b, v25.16b
    mov v19.16b, v26.16b
    mov v13.16b, v27.16b
    mov v7.16b, v28.16b
    mov v1.16b, v29.16b
    eor3 v25.16b, v0.16b, v5.16b, v10.16b
    eor3 v25.16b, v25.16b, v15.16b, v20.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v5.2d, v31.2d, #63
    xar v28.2d, v10.2d, v31.2d, #60
    xar v29.2d, v15.2d, v31.2d, #43
    xar v30.2d, v20.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    eor3 v25.16b, v24.16b, v4.16b, v9.16b
    eor3 v25.16b, v25.16b, v14.16b, v19.16b
    xar v26.2d, v24.2d, v31.2d, #45
    xar v27.2d, v4.2d, v31.2d, #52
    xar v28.2d, v9.2d, v31.2d, #49
    xar v29.2d, v14.2d, v31.2d, #30
    xar v30.2d, v19.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    eor3 v25.16b, v18.16b, v23.16b, v3.16b
    eor3 v25.16b, v25.16b, v8.16b, v13.16b
    xar v26.2d, v18.2d, v31.2d, #36
    xar v27.2d, v23.2d, v31.2d, #29
    xar v28.2d, v3.2d, v31.2d, #6
    xar v29.2d, v8.2d, v31.2d, #55
    xar v30.2d, v13.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    eor3 v25.16b, v12.16b, v17.16b, v22.16b
    eor3 v25.16b, v25.16b, v2.16b, v7.16b
    xar v26.2d, v12.2d, v31.2d, #9
    xar v27.2d, v17.2d, v31.2d, #46
    xar v28.2d, v22.2d, v31.2d, #59
    xar v29.2d, v2.2d, v31.2d, #37
    xar v30.2d, v7.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    eor3 v25.16b, v6.16b, v11.16b, v16.16b
    eor3 v25.16b, v25.16b, v21.16b, v1.16b
    xar v26.2d, v6.2d, v31.2d, #50
    xar v27.2d, v11.2d, v31.2d, #21
    xar v28.2d, v16.2d, v31.2d, #11
    xar v29.2d, v21.2d, v31.2d, #44
    xar v30.2d, v1.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v16.16b
    and v25.16b, v25.16b, v23.16b
    and v25.16b, v25.16b, v7.16b
    eor v26.16b, v0.16b, v7.16b
    and v26.16b, v26.16b, v16.16b
    eor3 v25.16b, v25.16b, v26.16b, v14.16b
    and v26.16b, v14.16b, v7.16b
    and v26.16b, v26.16b, v16.16b
    and v27.16b, v0.16b, v14.16b
    eor3 v26.16b, v26.16b, v27.16b, v23.16b
    and v27.16b, v14.16b, v23.16b
    eor v27.16b, v27.16b, v7.16b
    and v28.16b, v23.16b, v7.16b
    eor v28.16b, v28.16b, v16.16b
    and v29.16b, v7.16b, v16.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v14.16b, v26.16b
    mov v23.16b, v27.16b
    mov v7.16b, v28.16b
    mov v16.16b, v29.16b
    eor v25.16b, v8.16b, v24.16b
    and v25.16b, v25.16b, v1.16b
    and v25.16b, v25.16b, v10.16b
    eor v26.16b, v8.16b, v10.16b
    and v26.16b, v26.16b, v24.16b
    eor3 v25.16b, v25.16b, v26.16b, v17.16b
    and v26.16b, v17.16b, v10.16b
    and v26.16b, v26.16b, v24.16b
    and v27.16b, v8.16b, v17.16b
    eor3 v26.16b, v26.16b, v27.16b, v1.16b
    and v27.16b, v17.16b, v1.16b
    eor v27.16b, v27.16b, v10.16b
    and v28.16b, v1.16b, v10.16b
    eor v28.16b, v28.16b, v24.16b
    and v29.16b, v10.16b, v24.16b
    eor v29.16b, v29.16b, v8.16b
    mov v8.16b, v25.16b
    mov v17.16b, v26.16b
    mov v1.16b, v27.16b
    mov v10.16b, v28.16b
    mov v24.16b, v29.16b
    eor v25.16b, v11.16b, v2.16b
    and v25.16b, v25.16b, v9.16b
    and v25.16b, v25.16b, v18.16b
    eor v26.16b, v11.16b, v18.16b
    and v26.16b, v26.16b, v2.16b
    eor3 v25.16b, v25.16b, v26.16b, v20.16b
    and v26.16b, v20.16b, v18.16b
    and v26.16b, v26.16b, v2.16b
    and v27.16b, v11.16b, v20.16b
    eor3 v26.16b, v26.16b, v27.16b, v9.16b
    and v27.16b, v20.16b, v9.16b
    eor v27.16b, v27.16b, v18.16b
    and v28.16b, v9.16b, v18.16b
    eor v28.16b, v28.16b, v2.16b
    and v29.16b, v18.16b, v2.16b
    eor v29.16b, v29.16b, v11.16b
    mov v11.16b, v25.16b
    mov v20.16b, v26.16b
    mov v9.16b, v27.16b
    mov v18.16b, v28.16b
    mov v2.16b, v29.16b
    eor v25.16b, v19.16b, v5.16b
    and v25.16b, v25.16b, v12.16b
    and v25.16b, v25.16b, v21.16b
    eor v26.16b, v19.16b, v21.16b
    and v26.16b, v26.16b, v5.16b
    eor3 v25.16b, v25.16b, v26.16b, v3.16b
    and v26.16b, v3.16b, v21.16b
    and v26.16b, v26.16b, v5.16b
    and v27.16b, v19.16b, v3.16b
    eor3 v26.16b, v26.16b, v27.16b, v12.16b
    and v27.16b, v3.16b, v12.16b
    eor v27.16b, v27.16b, v21.16b
    and v28.16b, v12.16b, v21.16b
    eor v28.16b, v28.16b, v5.16b
    and v29.16b, v21.16b, v5.16b
    eor v29.16b, v29.16b, v19.16b
    mov v19.16b, v25.16b
    mov v3.16b, v26.16b
    mov v12.16b, v27.16b
    mov v21.16b, v28.16b
    mov v5.16b, v29.16b
    eor v25.16b, v22.16b, v13.16b
    and v25.16b, v25.16b, v15.16b
    and v25.16b, v25.16b, v4.16b
    eor v26.16b, v22.16b, v4.16b
    and v26.16b, v26.16b, v13.16b
    eor3 v25.16b, v25.16b, v26.16b, v6.16b
    and v26.16b, v6.16b, v4.16b
    and v26.16b, v26.16b, v13.16b
    and v27.16b, v22.16b, v6.16b
    eor3 v26.16b, v26.16b, v27.16b, v15.16b
    and v27.16b, v6.16b, v15.16b
    eor v27.16b, v27.16b, v4.16b
    and v28.16b, v15.16b, v4.16b
    eor v28.16b, v28.16b, v13.16b
    and v29.16b, v4.16b, v13.16b
    eor v29.16b, v29.16b, v22.16b
    mov v22.16b, v25.16b
    mov v6.16b, v26.16b
    mov v15.16b, v27.16b
    mov v4.16b, v28.16b
    mov v13.16b, v29.16b
    eor3 v25.16b, v0.16b, v8.16b, v11.16b
    eor3 v25.16b, v25.16b, v19.16b, v22.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v8.2d, v31.2d, #63
    xar v28.2d, v11.2d, v31.2d, #60
    xar v29.2d, v19.2d, v31.2d, #43
    xar v30.2d, v22.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    eor3 v25.16b, v14.16b, v17.16b, v20.16b
    eor3 v25.16b, v25.16b, v3.16b, v6.16b
    xar v26.2d, v14.2d, v31.2d, #45
    xar v27.2d, v17.2d, v31.2d, #52
    xar v28.2d, v20.2d, v31.2d, #49
    xar v29.2d, v3.2d, v31.2d, #30
    xar v30.2d, v6.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    eor3 v25.16b, v23.16b, v1.16b, v9.16b
    eor3 v25.16b, v25.16b, v12.16b, v15.16b
    xar v26.2d, v23.2d, v31.2d, #36
    xar v27.2d, v1.2d, v31.2d, #29
    xar v28.2d, v9.2d, v31.2d, #6
    xar v29.2d, v12.2d, v31.2d, #55
    xar v30.2d, v15.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    eor3 v25.16b, v7.16b, v10.16b, v18.16b
    eor3 v25.16b, v25.16b, v21.16b, v4.16b
    xar v26.2d, v7.2d, v31.2d, #9
    xar v27.2d, v10.2d, v31.2d, #46
    xar v28.2d, v18.2d, v31.2d, #59
    xar v29.2d, v21.2d, v31.2d, #37
    xar v30.2d, v4.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    eor3 v25.16b, v16.16b, v24.16b, v2.16b
    eor3 v25.16b, v25.16b, v5.16b, v13.16b
    xar v26.2d, v16.2d, v31.2d, #50
    xar v27.2d, v24.2d, v31.2d, #21
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v5.2d, v31.2d, #44
    xar v30.2d, v13.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v2.16b
    and v25.16b, v25.16b, v1.16b
    and v25.16b, v25.16b, v4.16b
    eor v26.16b, v0.16b, v4.16b
    and v26.16b, v26.16b, v2.16b
    eor3 v25.16b, v25.16b, v26.16b, v3.16b
    and v26.16b, v3.16b, v4.16b
    and v26.16b, v26.16b, v2.16b
    and v27.16b, v0.16b, v3.16b
    eor3 v26.16b, v26.16b, v27.16b, v1.16b
    and v27.16b, v3.16b, v1.16b
    eor v27.16b, v27.16b, v4.16b
    and v28.16b, v1.16b, v4.16b
    eor v28.16b, v28.16b, v2.16b
    and v29.16b, v4.16b, v2.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v3.16b, v26.16b
    mov v1.16b, v27.16b
    mov v4.16b, v28.16b
    mov v2.16b, v29.16b
    eor v25.16b, v12.16b, v14.16b
    and v25.16b, v25.16b, v13.16b
    and v25.16b, v25.16b, v11.16b
    eor v26.16b, v12.16b, v11.16b
    and v26.16b, v26.16b, v14.16b
    eor3 v25.16b, v25.16b, v26.16b, v10.16b
    and v26.16b, v10.16b, v11.16b
    and v26.16b, v26.16b, v14.16b
    and v27.16b, v12.16b, v10.16b
    eor3 v26.16b, v26.16b, v27.16b, v13.16b
    and v27.16b, v10.16b, v13.16b
    eor v27.16b, v27.16b, v11.16b
    and v28.16b, v13.16b, v11.16b
    eor v28.16b, v28.16b, v14.16b
    and v29.16b, v11.16b, v14.16b
    eor v29.16b, v29.16b, v12.16b
    mov v12.16b, v25.16b
    mov v10.16b, v26.16b
    mov v13.16b, v27.16b
    mov v11.16b, v28.16b
    mov v14.16b, v29.16b
    eor v25.16b, v24.16b, v21.16b
    and v25.16b, v25.16b, v20.16b
    and v25.16b, v25.16b, v23.16b
    eor v26.16b, v24.16b, v23.16b
    and v26.16b, v26.16b, v21.16b
    eor3 v25.16b, v25.16b, v26.16b, v22.16b
    and v26.16b, v22.16b, v23.16b
    and v26.16b, v26.16b, v21.16b
    and v27.16b, v24.16b, v22.16b
    eor3 v26.16b, v26.16b, v27.16b, v20.16b
    and v27.16b, v22.16b, v20.16b
    eor v27.16b, v27.16b, v23.16b
    and v28.16b, v20.16b, v23.16b
    eor v28.16b, v28.16b, v21.16b
    and v29.16b, v23.16b, v21.16b
    eor v29.16b, v29.16b, v24.16b
    mov v24.16b, v25.16b
    mov v22.16b, v26.16b
    mov v20.16b, v27.16b
    mov v23.16b, v28.16b
    mov v21.16b, v29.16b
    eor v25.16b, v6.16b, v8.16b
    and v25.16b, v25.16b, v7.16b
    and v25.16b, v25.16b, v5.16b
    eor v26.16b, v6.16b, v5.16b
    and v26.16b, v26.16b, v8.16b
    eor3 v25.16b, v25.16b, v26.16b, v9.16b
    and v26.16b, v9.16b, v5.16b
    and v26.16b, v26.16b, v8.16b
    and v27.16b, v6.16b, v9.16b
    eor3 v26.16b, v26.16b, v27.16b, v7.16b
    and v27.16b, v9.16b, v7.16b
    eor v27.16b, v27.16b, v5.16b
    and v28.16b, v7.16b, v5.16b
    eor v28.16b, v28.16b, v8.16b
    and v29.16b, v5.16b, v8.16b
    eor v29.16b, v29.16b, v6.16b
    mov v6.16b, v25.16b
    mov v9.16b, v26.16b
    mov v7.16b, v27.16b
    mov v5.16b, v28.16b
    mov v8.16b, v29.16b
    eor v25.16b, v18.16b, v15.16b
    and v25.16b, v25.16b, v19.16b
    and v25.16b, v25.16b, v17.16b
    eor v26.16b, v18.16b, v17.16b
    and v26.16b, v26.16b, v15.16b
    eor3 v25.16b, v25.16b, v26.16b, v16.16b
    and v26.16b, v16.16b, v17.16b
    and v26.16b, v26.16b, v15.16b
    and v27.16b, v18.16b, v16.16b
    eor3 v26.16b, v26.16b, v27.16b, v19.16b
    and v27.16b, v16.16b, v19.16b
    eor v27.16b, v27.16b, v17.16b
    and v28.16b, v19.16b, v17.16b
    eor v28.16b, v28.16b, v15.16b
    and v29.16b, v17.16b, v15.16b
    eor v29.16b, v29.16b, v18.16b
    mov v18.16b, v25.16b
    mov v16.16b, v26.16b
    mov v19.16b, v27.16b
    mov v17.16b, v28.16b
    mov v15.16b, v29.16b
    eor3 v25.16b, v0.16b, v12.16b, v24.16b
    eor3 v25.16b, v25.16b, v6.16b, v18.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v12.2d, v31.2d, #63
    xar v28.2d, v24.2d, v31.2d, #60
    xar v29.2d, v6.2d, v31.2d, #43
    xar v30.2d, v18.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    eor3 v25.16b, v3.16b, v10.16b, v22.16b
    eor3 v25.16b, v25.16b, v9.16b, v16.16b
    xar v26.2d, v3.2d, v31.2d, #45
    xar v27.2d, v10.2d, v31.2d, #52
    xar v28.2d, v22.2d, v31.2d, #49
    xar v29.2d, v9.2d, v31.2d, #30
    xar v30.2d, v16.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    eor3 v25.16b, v1.16b, v13.16b, v20.16b
    eor3 v25.16b, v25.16b, v7.16b, v19.16b
    xar v26.2d, v1.2d, v31.2d, #36
    xar v27.2d, v13.2d, v31.2d, #29
    xar v28.2d, v20.2d, v31.2d, #6
    xar v29.2d, v7.2d, v31.2d, #55
    xar v30.2d, v19.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    eor3 v25.16b, v4.16b, v11.16b, v23.16b
    eor3 v25.16b, v25.16b, v5.16b, v17.16b
    xar v26.2d, v4.2d, v31.2d, #9
    xar v27.2d, v11.2d, v31.2d, #46
    xar v28.2d, v23.2d, v31.2d, #59
    xar v29.2d, v5.2d, v31.2d, #37
    xar v30.2d, v17.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    eor3 v25.16b, v2.16b, v14.16b, v21.16b
    eor3 v25.16b, v25.16b, v8.16b, v15.16b
    xar v26.2d, v2.2d, v31.2d, #50
    xar v27.2d, v14.2d, v31.2d, #21
    xar v28.2d, v21.2d, v31.2d, #11
    xar v29.2d, v8.2d, v31.2d, #44
    xar v30.2d, v15.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v21.16b
    and v25.16b, v25.16b, v13.16b
    and v25.16b, v25.16b, v17.16b
    eor v26.16b, v0.16b, v17.16b
    and v26.16b, v26.16b, v21.16b
    eor3 v25.16b, v25.16b, v26.16b, v9.16b
    and v26.16b, v9.16b, v17.16b
    and v26.16b, v26.16b, v21.16b
    and v27.16b, v0.16b, v9.16b
    eor3 v26.16b, v26.16b, v27.16b, v13.16b
    and v27.16b, v9.16b, v13.16b
    eor v27.16b, v27.16b, v17.16b
    and v28.16b, v13.16b, v17.16b
    eor v28.16b, v28.16b, v21.16b
    and v29.16b, v17.16b, v21.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v9.16b, v26.16b
    mov v13.16b, v27.16b
    mov v17.16b, v28.16b
    mov v21.16b, v29.16b
    eor v25.16b, v7.16b, v3.16b
    and v25.16b, v25.16b, v15.16b
    and v25.16b, v25.16b, v24.16b
    eor v26.16b, v7.16b, v24.16b
    and v26.16b, v26.16b, v3.16b
    eor3 v25.16b, v25.16b, v26.16b, v11.16b
    and v26.16b, v11.16b, v24.16b
    and v26.16b, v26.16b, v3.16b
    and v27.16b, v7.16b, v11.16b
    eor3 v26.16b, v26.16b, v27.16b, v15.16b
    and v27.16b, v11.16b, v15.16b
    eor v27.16b, v27.16b, v24.16b
    and v28.16b, v15.16b, v24.16b
    eor v28.16b, v28.16b, v3.16b
    and v29.16b, v24.16b, v3.16b
    eor v29.16b, v29.16b, v7.16b
    mov v7.16b, v25.16b
    mov v11.16b, v26.16b
    mov v15.16b, v27.16b
    mov v24.16b, v28.16b
    mov v3.16b, v29.16b
    eor v25.16b, v14.16b, v5.16b
    and v25.16b, v25.16b, v22.16b
    and v25.16b, v25.16b, v1.16b
    eor v26.16b, v14.16b, v1.16b
    and v26.16b, v26.16b, v5.16b
    eor3 v25.16b, v25.16b, v26.16b, v18.16b
    and v26.16b, v18.16b, v1.16b
    and v26.16b, v26.16b, v5.16b
    and v27.16b, v14.16b, v18.16b
    eor3 v26.16b, v26.16b, v27.16b, v22.16b
    and v27.16b, v18.16b, v22.16b
    eor v27.16b, v27.16b, v1.16b
    and v28.16b, v22.16b, v1.16b
    eor v28.16b, v28.16b, v5.16b
    and v29.16b, v1.16b, v5.16b
    eor v29.16b, v29.16b, v14.16b
    mov v14.16b, v25.16b
    mov v18.16b, v26.16b
    mov v22.16b, v27.16b
    mov v1.16b, v28.16b
    mov v5.16b, v29.16b
    eor v25.16b, v16.16b, v12.16b
    and v25.16b, v25.16b, v4.16b
    and v25.16b, v25.16b, v8.16b
    eor v26.16b, v16.16b, v8.16b
    and v26.16b, v26.16b, v12.16b
    eor3 v25.16b, v25.16b, v26.16b, v20.16b
    and v26.16b, v20.16b, v8.16b
    and v26.16b, v26.16b, v12.16b
    and v27.16b, v16.16b, v20.16b
    eor3 v26.16b, v26.16b, v27.16b, v4.16b
    and v27.16b, v20.16b, v4.16b
    eor v27.16b, v27.16b, v8.16b
    and v28.16b, v4.16b, v8.16b
    eor v28.16b, v28.16b, v12.16b
    and v29.16b, v8.16b, v12.16b
    eor v29.16b, v29.16b, v16.16b
    mov v16.16b, v25.16b
    mov v20.16b, v26.16b
    mov v4.16b, v27.16b
    mov v8.16b, v28.16b
    mov v12.16b, v29.16b
    eor v25.16b, v23.16b, v19.16b
    and v25.16b, v25.16b, v6.16b
    and v25.16b, v25.16b, v10.16b
    eor v26.16b, v23.16b, v10.16b
    and v26.16b, v26.16b, v19.16b
    eor3 v25.16b, v25.16b, v26.16b, v2.16b
    and v26.16b, v2.16b, v10.16b
    and v26.16b, v26.16b, v19.16b
    and v27.16b, v23.16b, v2.16b
    eor3 v26.16b, v26.16b, v27.16b, v6.16b
    and v27.16b, v2.16b, v6.16b
    eor v27.16b, v27.16b, v10.16b
    and v28.16b, v6.16b, v10.16b
    eor v28.16b, v28.16b, v19.16b
    and v29.16b, v10.16b, v19.16b
    eor v29.16b, v29.16b, v23.16b
    mov v23.16b, v25.16b
    mov v2.16b, v26.16b
    mov v6.16b, v27.16b
    mov v10.16b, v28.16b
    mov v19.16b, v29.16b
    eor3 v25.16b, v0.16b, v7.16b, v14.16b
    eor3 v25.16b, v25.16b, v16.16b, v23.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v7.2d, v31.2d, #63
    xar v28.2d, v14.2d, v31.2d, #60
    xar v29.2d, v16.2d, v31.2d, #43
    xar v30.2d, v23.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    eor3 v25.16b, v9.16b, v11.16b, v18.16b
    eor3 v25.16b, v25.16b, v20.16b, v2.16b
    xar v26.2d, v9.2d, v31.2d, #45
    xar v27.2d, v11.2d, v31.2d, #52
    xar v28.2d, v18.2d, v31.2d, #49
    xar v29.2d, v20.2d, v31.2d, #30
    xar v30.2d, v2.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    eor3 v25.16b, v13.16b, v15.16b, v22.16b
    eor3 v25.16b, v25.16b, v4.16b, v6.16b
    xar v26.2d, v13.2d, v31.2d, #36
    xar v27.2d, v15.2d, v31.2d, #29
    xar v28.2d, v22.2d, v31.2d, #6
    xar v29.2d, v4.2d, v31.2d, #55
    xar v30.2d, v6.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    eor3 v25.16b, v17.16b, v24.16b, v1.16b
    eor3 v25.16b, v25.16b, v8.16b, v10.16b
    xar v26.2d, v17.2d, v31.2d, #9
    xar v27.2d, v24.2d, v31.2d, #46
    xar v28.2d, v1.2d, v31.2d, #59
    xar v29.2d, v8.2d, v31.2d, #37
    xar v30.2d, v10.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    eor3 v25.16b, v21.16b, v3.16b, v5.16b
    eor3 v25.16b, v25.16b, v12.16b, v19.16b
    xar v26.2d, v21.2d, v31.2d, #50
    xar v27.2d, v3.2d, v31.2d, #21
    xar v28.2d, v5.2d, v31.2d, #11
    xar v29.2d, v12.2d, v31.2d, #44
    xar v30.2d, v19.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v5.16b
    and v25.16b, v25.16b, v15.16b
    and v25.16b, v25.16b, v10.16b
    eor v26.16b, v0.16b, v10.16b
    and v26.16b, v26.16b, v5.16b
    eor3 v25.16b, v25.16b, v26.16b, v20.16b
    and v26.16b, v20.16b, v10.16b
    and v26.16b, v26.16b, v5.16b
    and v27.16b, v0.16b, v20.16b
    eor3 v26.16b, v26.16b, v27.16b, v15.16b
    and v27.16b, v20.16b, v15.16b
    eor v27.16b, v27.16b, v10.16b
    and v28.16b, v15.16b, v10.16b
    eor v28.16b, v28.16b, v5.16b
    and v29.16b, v10.16b, v5.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v20.16b, v26.16b
    mov v15.16b, v27.16b
    mov v10.16b, v28.16b
    mov v5.16b, v29.16b
    eor v25.16b, v4.16b, v9.16b
    and v25.16b, v25.16b, v19.16b
    and v25.16b, v25.16b, v14.16b
    eor v26.16b, v4.16b, v14.16b
    and v26.16b, v26.16b, v9.16b
    eor3 v25.16b, v25.16b, v26.16b, v24.16b
    and v26.16b, v24.16b, v14.16b
    and v26.16b, v26.16b, v9.16b
    and v27.16b, v4.16b, v24.16b
    eor3 v26.16b, v26.16b, v27.16b, v19.16b
    and v27.16b, v24.16b, v19.16b
    eor v27.16b, v27.16b, v14.16b
    and v28.16b, v19.16b, v14.16b
    eor v28.16b, v28.16b, v9.16b
    and v29.16b, v14.16b, v9.16b
    eor v29.16b, v29.16b, v4.16b
    mov v4.16b, v25.16b
    mov v24.16b, v26.16b
    mov v19.16b, v27.16b
    mov v14.16b, v28.16b
    mov v9.16b, v29.16b
    eor v25.16b, v3.16b, v8.16b
    and v25.16b, v25.16b, v18.16b
    and v25.16b, v25.16b, v13.16b
    eor v26.16b, v3.16b, v13.16b
    and v26.16b, v26.16b, v8.16b
    eor3 v25.16b, v25.16b, v26.16b, v23.16b
    and v26.16b, v23.16b, v13.16b
    and v26.16b, v26.16b, v8.16b
    and v27.16b, v3.16b, v23.16b
    eor3 v26.16b, v26.16b, v27.16b, v18.16b
    and v27.16b, v23.16b, v18.16b
    eor v27.16b, v27.16b, v13.16b
    and v28.16b, v18.16b, v13.16b
    eor v28.16b, v28.16b, v8.16b
    and v29.16b, v13.16b, v8.16b
    eor v29.16b, v29.16b, v3.16b
    mov v3.16b, v25.16b
    mov v23.16b, v26.16b
    mov v18.16b, v27.16b
    mov v13.16b, v28.16b
    mov v8.16b, v29.16b
    eor v25.16b, v2.16b, v7.16b
    and v25.16b, v25.16b, v17.16b
    and v25.16b, v25.16b, v12.16b
    eor v26.16b, v2.16b, v12.16b
    and v26.16b, v26.16b, v7.16b
    eor3 v25.16b, v25.16b, v26.16b, v22.16b
    and v26.16b, v22.16b, v12.16b
    and v26.16b, v26.16b, v7.16b
    and v27.16b, v2.16b, v22.16b
    eor3 v26.16b, v26.16b, v27.16b, v17.16b
    and v27.16b, v22.16b, v17.16b
    eor v27.16b, v27.16b, v12.16b
    and v28.16b, v17.16b, v12.16b
    eor v28.16b, v28.16b, v7.16b
    and v29.16b, v12.16b, v7.16b
    eor v29.16b, v29.16b, v2.16b
    mov v2.16b, v25.16b
    mov v22.16b, v26.16b
    mov v17.16b, v27.16b
    mov v12.16b, v28.16b
    mov v7.16b, v29.16b
    eor v25.16b, v1.16b, v6.16b
    and v25.16b, v25.16b, v16.16b
    and v25.16b, v25.16b, v11.16b
    eor v26.16b, v1.16b, v11.16b
    and v26.16b, v26.16b, v6.16b
    eor3 v25.16b, v25.16b, v26.16b, v21.16b
    and v26.16b, v21.16b, v11.16b
    and v26.16b, v26.16b, v6.16b
    and v27.16b, v1.16b, v21.16b
    eor3 v26.16b, v26.16b, v27.16b, v16.16b
    and v27.16b, v21.16b, v16.16b
    eor v27.16b, v27.16b, v11.16b
    and v28.16b, v16.16b, v11.16b
    eor v28.16b, v28.16b, v6.16b
    and v29.16b, v11.16b, v6.16b
    eor v29.16b, v29.16b, v1.16b
    mov v1.16b, v25.16b
    mov v21.16b, v26.16b
    mov v16.16b, v27.16b
    mov v11.16b, v28.16b
    mov v6.16b, v29.16b
    eor3 v25.16b, v0.16b, v4.16b, v3.16b
    eor3 v25.16b, v25.16b, v2.16b, v1.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v4.2d, v31.2d, #63
    xar v28.2d, v3.2d, v31.2d, #60
    xar v29.2d, v2.2d, v31.2d, #43
    xar v30.2d, v1.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    eor3 v25.16b, v20.16b, v24.16b, v23.16b
    eor3 v25.16b, v25.16b, v22.16b, v21.16b
    xar v26.2d, v20.2d, v31.2d, #45
    xar v27.2d, v24.2d, v31.2d, #52
    xar v28.2d, v23.2d, v31.2d, #49
    xar v29.2d, v22.2d, v31.2d, #30
    xar v30.2d, v21.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    eor3 v25.16b, v15.16b, v19.16b, v18.16b
    eor3 v25.16b, v25.16b, v17.16b, v16.16b
    xar v26.2d, v15.2d, v31.2d, #36
    xar v27.2d, v19.2d, v31.2d, #29
    xar v28.2d, v18.2d, v31.2d, #6
    xar v29.2d, v17.2d, v31.2d, #55
    xar v30.2d, v16.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    eor3 v25.16b, v10.16b, v14.16b, v13.16b
    eor3 v25.16b, v25.16b, v12.16b, v11.16b
    xar v26.2d, v10.2d, v31.2d, #9
    xar v27.2d, v14.2d, v31.2d, #46
    xar v28.2d, v13.2d, v31.2d, #59
    xar v29.2d, v12.2d, v31.2d, #37
    xar v30.2d, v11.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    eor3 v25.16b, v5.16b, v9.16b, v8.16b
    eor3 v25.16b, v25.16b, v7.16b, v6.16b
    xar v26.2d, v5.2d, v31.2d, #50
    xar v27.2d, v9.2d, v31.2d, #21
    xar v28.2d, v8.2d, v31.2d, #11
    xar v29.2d, v7.2d, v31.2d, #44
    xar v30.2d, v6.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v8.16b
    and v25.16b, v25.16b, v19.16b
    and v25.16b, v25.16b, v11.16b
    eor v26.16b, v0.16b, v11.16b
    and v26.16b, v26.16b, v8.16b
    eor3 v25.16b, v25.16b, v26.16b, v22.16b
    and v26.16b, v22.16b, v11.16b
    and v26.16b, v26.16b, v8.16b
    and v27.16b, v0.16b, v22.16b
    eor3 v26.16b, v26.16b, v27.16b, v19.16b
    and v27.16b, v22.16b, v19.16b
    eor v27.16b, v27.16b, v11.16b
    and v28.16b, v19.16b, v11.16b
    eor v28.16b, v28.16b, v8.16b
    and v29.16b, v11.16b, v8.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v22.16b, v26.16b
    mov v19.16b, v27.16b
    mov v11.16b, v28.16b
    mov v8.16b, v29.16b
    eor v25.16b, v17.16b, v20.16b
    and v25.16b, v25.16b, v6.16b
    and v25.16b, v25.16b, v3.16b
    eor v26.16b, v17.16b, v3.16b
    and v26.16b, v26.16b, v20.16b
    eor3 v25.16b, v25.16b, v26.16b, v14.16b
    and v26.16b, v14.16b, v3.16b
    and v26.16b, v26.16b, v20.16b
    and v27.16b, v17.16b, v14.16b
    eor3 v26.16b, v26.16b, v27.16b, v6.16b
    and v27.16b, v14.16b, v6.16b
    eor v27.16b, v27.16b, v3.16b
    and v28.16b, v6.16b, v3.16b
    eor v28.16b, v28.16b, v20.16b
    and v29.16b, v3.16b, v20.16b
    eor v29.16b, v29.16b, v17.16b
    mov v17.16b, v25.16b
    mov v14.16b, v26.16b
    mov v6.16b, v27.16b
    mov v3.16b, v28.16b
    mov v20.16b, v29.16b
    eor v25.16b, v9.16b, v12.16b
    and v25.16b, v25.16b, v23.16b
    and v25.16b, v25.16b, v15.16b
    eor v26.16b, v9.16b, v15.16b
    and v26.16b, v26.16b, v12.16b
    eor3 v25.16b, v25.16b, v26.16b, v1.16b
    and v26.16b, v1.16b, v15.16b
    and v26.16b, v26.16b, v12.16b
    and v27.16b, v9.16b, v1.16b
    eor3 v26.16b, v26.16b, v27.16b, v23.16b
    and v27.16b, v1.16b, v23.16b
    eor v27.16b, v27.16b, v15.16b
    and v28.16b, v23.16b, v15.16b
    eor v28.16b, v28.16b, v12.16b
    and v29.16b, v15.16b, v12.16b
    eor v29.16b, v29.16b, v9.16b
    mov v9.16b, v25.16b
    mov v1.16b, v26.16b
    mov v23.16b, v27.16b
    mov v15.16b, v28.16b
    mov v12.16b, v29.16b
    eor v25.16b, v21.16b, v4.16b
    and v25.16b, v25.16b, v10.16b
    and v25.16b, v25.16b, v7.16b
    eor v26.16b, v21.16b, v7.16b
    and v26.16b, v26.16b, v4.16b
    eor3 v25.16b, v25.16b, v26.16b, v18.16b
    and v26.16b, v18.16b, v7.16b
    and v26.16b, v26.16b, v4.16b
    and v27.16b, v21.16b, v18.16b
    eor3 v26.16b, v26.16b, v27.16b, v10.16b
    and v27.16b, v18.16b, v10.16b
    eor v27.16b, v27.16b, v7.16b
    and v28.16b, v10.16b, v7.16b
    eor v28.16b, v28.16b, v4.16b
    and v29.16b, v7.16b, v4.16b
    eor v29.16b, v29.16b, v21.16b
    mov v21.16b, v25.16b
    mov v18.16b, v26.16b
    mov v10.16b, v27.16b
    mov v7.16b, v28.16b
    mov v4.16b, v29.16b
    eor v25.16b, v13.16b, v16.16b
    and v25.16b, v25.16b, v2.16b
    and v25.16b, v25.16b, v24.16b
    eor v26.16b, v13.16b, v24.16b
    and v26.16b, v26.16b, v16.16b
    eor3 v25.16b, v25.16b, v26.16b, v5.16b
    and v26.16b, v5.16b, v24.16b
    and v26.16b, v26.16b, v16.16b
    and v27.16b, v13.16b, v5.16b
    eor3 v26.16b, v26.16b, v27.16b, v2.16b
    and v27.16b, v5.16b, v2.16b
    eor v27.16b, v27.16b, v24.16b
    and v28.16b, v2.16b, v24.16b
    eor v28.16b, v28.16b, v16.16b
    and v29.16b, v24.16b, v16.16b
    eor v29.16b, v29.16b, v13.16b
    mov v13.16b, v25.16b
    mov v5.16b, v26.16b
    mov v2.16b, v27.16b
    mov v24.16b, v28.16b
    mov v16.16b, v29.16b
    eor3 v25.16b, v0.16b, v17.16b, v9.16b
    eor3 v25.16b, v25.16b, v21.16b, v13.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v17.2d, v31.2d, #63
    xar v28.2d, v9.2d, v31.2d, #60
    xar v29.2d, v21.2d, v31.2d, #43
    xar v30.2d, v13.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    eor3 v25.16b, v22.16b, v14.16b, v1.16b
    eor3 v25.16b, v25.16b, v18.16b, v5.16b
    xar v26.2d, v22.2d, v31.2d, #45
    xar v27.2d, v14.2d, v31.2d, #52
    xar v28.2d, v1.2d, v31.2d, #49
    xar v29.2d, v18.2d, v31.2d, #30
    xar v30.2d, v5.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    eor3 v25.16b, v19.16b, v6.16b, v23.16b
    eor3 v25.16b, v25.16b, v10.16b, v2.16b
    xar v26.2d, v19.2d, v31.2d, #36
    xar v27.2d, v6.2d, v31.2d, #29
    xar v28.2d, v23.2d, v31.2d, #6
    xar v29.2d, v10.2d, v31.2d, #55
    xar v30.2d, v2.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    eor3 v25.16b, v11.16b, v3.16b, v15.16b
    eor3 v25.16b, v25.16b, v7.16b, v24.16b
    xar v26.2d, v11.2d, v31.2d, #9
    xar v27.2d, v3.2d, v31.2d, #46
    xar v28.2d, v15.2d, v31.2d, #59
    xar v29.2d, v7.2d, v31.2d, #37
    xar v30.2d, v24.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    eor3 v25.16b, v8.16b, v20.16b, v12.16b
    eor3 v25.16b, v25.16b, v4.16b, v16.16b
    xar v26.2d, v8.2d, v31.2d, #50
    xar v27.2d, v20.2d, v31.2d, #21
    xar v28.2d, v12.2d, v31.2d, #11
    xar v29.2d, v4.2d, v31.2d, #44
    xar v30.2d, v16.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v12.16b
    and v25.16b, v25.16b, v6.16b
    and v25.16b, v25.16b, v24.16b
    eor v26.16b, v0.16b, v24.16b
    and v26.16b, v26.16b, v12.16b
    eor3 v25.16b, v25.16b, v26.16b, v18.16b
    and v26.16b, v18.16b, v24.16b
    and v26.16b, v26.16b, v12.16b
    and v27.16b, v0.16b, v18.16b
    eor3 v26.16b, v26.16b, v27.16b, v6.16b
    and v27.16b, v18.16b, v6.16b
    eor v27.16b, v27.16b, v24.16b
    and v28.16b, v6.16b, v24.16b
    eor v28.16b, v28.16b, v12.16b
    and v29.16b, v24.16b, v12.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v18.16b, v26.16b
    mov v6.16b, v27.16b
    mov v24.16b, v28.16b
    mov v12.16b, v29.16b
    eor v25.16b, v10.16b, v22.16b
    and v25.16b, v25.16b, v16.16b
    and v25.16b, v25.16b, v9.16b
    eor v26.16b, v10.16b, v9.16b
    and v26.16b, v26.16b, v22.16b
    eor3 v25.16b, v25.16b, v26.16b, v3.16b
    and v26.16b, v3.16b, v9.16b
    and v26.16b, v26.16b, v22.16b
    and v27.16b, v10.16b, v3.16b
    eor3 v26.16b, v26.16b, v27.16b, v16.16b
    and v27.16b, v3.16b, v16.16b
    eor v27.16b, v27.16b, v9.16b
    and v28.16b, v16.16b, v9.16b
    eor v28.16b, v28.16b, v22.16b
    and v29.16b, v9.16b, v22.16b
    eor v29.16b, v29.16b, v10.16b
    mov v10.16b, v25.16b
    mov v3.16b, v26.16b
    mov v16.16b, v27.16b
    mov v9.16b, v28.16b
    mov v22.16b, v29.16b
    eor v25.16b, v20.16b, v7.16b
    and v25.16b, v25.16b, v1.16b
    and v25.16b, v25.16b, v19.16b
    eor v26.16b, v20.16b, v19.16b
    and v26.16b, v26.16b, v7.16b
    eor3 v25.16b, v25.16b, v26.16b, v13.16b
    and v26.16b, v13.16b, v19.16b
    and v26.16b, v26.16b, v7.16b
    and v27.16b, v20.16b, v13.16b
    eor3 v26.16b, v26.16b, v27.16b, v1.16b
    and v27.16b, v13.16b, v1.16b
    eor v27.16b, v27.16b, v19.16b
    and v28.16b, v1.16b, v19.16b
    eor v28.16b, v28.16b, v7.16b
    and v29.16b, v19.16b, v7.16b
    eor v29.16b, v29.16b, v20.16b
    mov v20.16b, v25.16b
    mov v13.16b, v26.16b
    mov v1.16b, v27.16b
    mov v19.16b, v28.16b
    mov v7.16b, v29.16b
    eor v25.16b, v5.16b, v17.16b
    and v25.16b, v25.16b, v11.16b
    and v25.16b, v25.16b, v4.16b
    eor v26.16b, v5.16b, v4.16b
    and v26.16b, v26.16b, v17.16b
    eor3 v25.16b, v25.16b, v26.16b, v23.16b
    and v26.16b, v23.16b, v4.16b
    and v26.16b, v26.16b, v17.16b
    and v27.16b, v5.16b, v23.16b
    eor3 v26.16b, v26.16b, v27.16b, v11.16b
    and v27.16b, v23.16b, v11.16b
    eor v27.16b, v27.16b, v4.16b
    and v28.16b, v11.16b, v4.16b
    eor v28.16b, v28.16b, v17.16b
    and v29.16b, v4.16b, v17.16b
    eor v29.16b, v29.16b, v5.16b
    mov v5.16b, v25.16b
    mov v23.16b, v26.16b
    mov v11.16b, v27.16b
    mov v4.16b, v28.16b
    mov v17.16b, v29.16b
    eor v25.16b, v15.16b, v2.16b
    and v25.16b, v25.16b, v21.16b
    and v25.16b, v25.16b, v14.16b
    eor v26.16b, v15.16b, v14.16b
    and v26.16b, v26.16b, v2.16b
    eor3 v25.16b, v25.16b, v26.16b, v8.16b
    and v26.16b, v8.16b, v14.16b
    and v26.16b, v26.16b, v2.16b
    and v27.16b, v15.16b, v8.16b
    eor3 v26.16b, v26.16b, v27.16b, v21.16b
    and v27.16b, v8.16b, v21.16b
    eor v27.16b, v27.16b, v14.16b
    and v28.16b, v21.16b, v14.16b
    eor v28.16b, v28.16b, v2.16b
    and v29.16b, v14.16b, v2.16b
    eor v29.16b, v29.16b, v15.16b
    mov v15.16b, v25.16b
    mov v8.16b, v26.16b
    mov v21.16b, v27.16b
    mov v14.16b, v28.16b
    mov v2.16b, v29.16b
    eor3 v25.16b, v0.16b, v10.16b, v20.16b
    eor3 v25.16b, v25.16b, v5.16b, v15.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v10.2d, v31.2d, #63
    xar v28.2d, v20.2d, v31.2d, #60
    xar v29.2d, v5.2d, v31.2d, #43
    xar v30.2d, v15.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    eor3 v25.16b, v18.16b, v3.16b, v13.16b
    eor3 v25.16b, v25.16b, v23.16b, v8.16b
    xar v26.2d, v18.2d, v31.2d, #45
    xar v27.2d, v3.2d, v31.2d, #52
    xar v28.2d, v13.2d, v31.2d, #49
    xar v29.2d, v23.2d, v31.2d, #30
    xar v30.2d, v8.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    eor3 v25.16b, v6.16b, v16.16b, v1.16b
    eor3 v25.16b, v25.16b, v11.16b, v21.16b
    xar v26.2d, v6.2d, v31.2d, #36
    xar v27.2d, v16.2d, v31.2d, #29
    xar v28.2d, v1.2d, v31.2d, #6
    xar v29.2d, v11.2d, v31.2d, #55
    xar v30.2d, v21.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    eor3 v25.16b, v24.16b, v9.16b, v19.16b
    eor3 v25.16b, v25.16b, v4.16b, v14.16b
    xar v26.2d, v24.2d, v31.2d, #9
    xar v27.2d, v9.2d, v31.2d, #46
    xar v28.2d, v19.2d, v31.2d, #59
    xar v29.2d, v4.2d, v31.2d, #37
    xar v30.2d, v14.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    eor3 v25.16b, v12.16b, v22.16b, v7.16b
    eor3 v25.16b, v25.16b, v17.16b, v2.16b
    xar v26.2d, v12.2d, v31.2d, #50
    xar v27.2d, v22.2d, v31.2d, #21
    xar v28.2d, v7.2d, v31.2d, #11
    xar v29.2d, v17.2d, v31.2d, #44
    xar v30.2d, v2.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    eor v25.16b, v0.16b, v7.16b
    and v25.16b, v25.16b, v16.16b
    and v25.16b, v25.16b, v14.16b
    eor v26.16b, v0.16b, v14.16b
    and v26.16b, v26.16b, v7.16b
    eor3 v25.16b, v25.16b, v26.16b, v23.16b
    and v26.16b, v23.16b, v14.16b
    and v26.16b, v26.16b, v7.16b
    and v27.16b, v0.16b, v23.16b
    eor3 v26.16b, v26.16b, v27.16b, v16.16b
    and v27.16b, v23.16b, v16.16b
    eor v27.16b, v27.16b, v14.16b
    and v28.16b, v16.16b, v14.16b
    eor v28.16b, v28.16b, v7.16b
    and v29.16b, v14.16b, v7.16b
    eor v29.16b, v29.16b, v0.16b
    mov v0.16b, v25.16b
    mov v23.16b, v26.16b
    mov v16.16b, v27.16b
    mov v14.16b, v28.16b
    mov v7.16b, v29.16b
    eor v25.16b, v11.16b, v18.16b
    and v25.16b, v25.16b, v2.16b
    and v25.16b, v25.16b, v20.16b
    eor v26.16b, v11.16b, v20.16b
    and v26.16b, v26.16b, v18.16b
    eor3 v25.16b, v25.16b, v26.16b, v9.16b
    and v26.16b, v9.16b, v20.16b
    and v26.16b, v26.16b, v18.16b
    and v27.16b, v11.16b, v9.16b
    eor3 v26.16b, v26.16b, v27.16b, v2.16b
    and v27.16b, v9.16b, v2.16b
    eor v27.16b, v27.16b, v20.16b
    and v28.16b, v2.16b, v20.16b
    eor v28.16b, v28.16b, v18.16b
    and v29.16b, v20.16b, v18.16b
    eor v29.16b, v29.16b, v11.16b
    mov v11.16b, v25.16b
    mov v9.16b, v26.16b
    mov v2.16b, v27.16b
    mov v20.16b, v28.16b
    mov v18.16b, v29.16b
    eor v25.16b, v22.16b, v4.16b
    and v25.16b, v25.16b, v13.16b
    and v25.16b, v25.16b, v6.16b
    eor v26.16b, v22.16b, v6.16b
    and v26.16b, v26.16b, v4.16b
    eor3 v25.16b, v25.16b, v26.16b, v15.16b
    and v26.16b, v15.16b, v6.16b
    and v26.16b, v26.16b, v4.16b
    and v27.16b, v22.16b, v15.16b
    eor3 v26.16b, v26.16b, v27.16b, v13.16b
    and v27.16b, v15.16b, v13.16b
    eor v27.16b, v27.16b, v6.16b
    and v28.16b, v13.16b, v6.16b
    eor v28.16b, v28.16b, v4.16b
    and v29.16b, v6.16b, v4.16b
    eor v29.16b, v29.16b, v22.16b
    mov v22.16b, v25.16b
    mov v15.16b, v26.16b
    mov v13.16b, v27.16b
    mov v6.16b, v28.16b
    mov v4.16b, v29.16b
    eor v25.16b, v8.16b, v10.16b
    and v25.16b, v25.16b, v24.16b
    and v25.16b, v25.16b, v17.16b
    eor v26.16b, v8.16b, v17.16b
    and v26.16b, v26.16b, v10.16b
    eor3 v25.16b, v25.16b, v26.16b, v1.16b
    and v26.16b, v1.16b, v17.16b
    and v26.16b, v26.16b, v10.16b
    and v27.16b, v8.16b, v1.16b
    eor3 v26.16b, v26.16b, v27.16b, v24.16b
    and v27.16b, v1.16b, v24.16b
    eor v27.16b, v27.16b, v17.16b
    and v28.16b, v24.16b, v17.16b
    eor v28.16b, v28.16b, v10.16b
    and v29.16b, v17.16b, v10.16b
    eor v29.16b, v29.16b, v8.16b
    mov v8.16b, v25.16b
    mov v1.16b, v26.16b
    mov v24.16b, v27.16b
    mov v17.16b, v28.16b
    mov v10.16b, v29.16b
    eor v25.16b, v19.16b, v21.16b
    and v25.16b, v25.16b, v5.16b
    and v25.16b, v25.16b, v3.16b
    eor v26.16b, v19.16b, v3.16b
    and v26.16b, v26.16b, v21.16b
    eor3 v25.16b, v25.16b, v26.16b, v12.16b
    and v26.16b, v12.16b, v3.16b
    and v26.16b, v26.16b, v21.16b
    and v27.16b, v19.16b, v12.16b
    eor3 v26.16b, v26.16b, v27.16b, v5.16b
    and v27.16b, v12.16b, v5.16b
    eor v27.16b, v27.16b, v3.16b
    and v28.16b, v5.16b, v3.16b
    eor v28.16b, v28.16b, v21.16b
    and v29.16b, v3.16b, v21.16b
    eor v29.16b, v29.16b, v19.16b
    mov v19.16b, v25.16b
    mov v12.16b, v26.16b
    mov v5.16b, v27.16b
    mov v3.16b, v28.16b
    mov v21.16b, v29.16b
    eor3 v25.16b, v0.16b, v11.16b, v22.16b
    eor3 v25.16b, v25.16b, v8.16b, v19.16b
    xar v26.2d, v0.2d, v31.2d, #33
    xar v27.2d, v11.2d, v31.2d, #63
    xar v28.2d, v22.2d, v31.2d, #60
    xar v29.2d, v8.2d, v31.2d, #43
    xar v30.2d, v19.2d, v31.2d, #42
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #31
    eor3 v0.16b, v0.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #1
    eor3 v11.16b, v11.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #4
    eor3 v22.16b, v22.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #21
    eor3 v8.16b, v8.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #22
    eor3 v19.16b, v19.16b, v27.16b, v26.16b
    eor3 v25.16b, v23.16b, v9.16b, v15.16b
    eor3 v25.16b, v25.16b, v1.16b, v12.16b
    xar v26.2d, v23.2d, v31.2d, #45
    xar v27.2d, v9.2d, v31.2d, #52
    xar v28.2d, v15.2d, v31.2d, #49
    xar v29.2d, v1.2d, v31.2d, #30
    xar v30.2d, v12.2d, v31.2d, #51
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #19
    eor3 v23.16b, v23.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #12
    eor3 v9.16b, v9.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #15
    eor3 v15.16b, v15.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #34
    eor3 v1.16b, v1.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #13
    eor3 v12.16b, v12.16b, v27.16b, v26.16b
    eor3 v25.16b, v16.16b, v2.16b, v13.16b
    eor3 v25.16b, v25.16b, v24.16b, v5.16b
    xar v26.2d, v16.2d, v31.2d, #36
    xar v27.2d, v2.2d, v31.2d, #29
    xar v28.2d, v13.2d, v31.2d, #6
    xar v29.2d, v24.2d, v31.2d, #55
    xar v30.2d, v5.2d, v31.2d, #41
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #28
    eor3 v16.16b, v16.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #35
    eor3 v2.16b, v2.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #58
    eor3 v13.16b, v13.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #9
    eor3 v24.16b, v24.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #23
    eor3 v5.16b, v5.16b, v27.16b, v26.16b
    eor3 v25.16b, v14.16b, v20.16b, v6.16b
    eor3 v25.16b, v25.16b, v17.16b, v3.16b
    xar v26.2d, v14.2d, v31.2d, #9
    xar v27.2d, v20.2d, v31.2d, #46
    xar v28.2d, v6.2d, v31.2d, #59
    xar v29.2d, v17.2d, v31.2d, #37
    xar v30.2d, v3.2d, v31.2d, #20
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #55
    eor3 v14.16b, v14.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #18
    eor3 v20.16b, v20.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #5
    eor3 v6.16b, v6.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #27
    eor3 v17.16b, v17.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #44
    eor3 v3.16b, v3.16b, v27.16b, v26.16b
    eor3 v25.16b, v7.16b, v18.16b, v4.16b
    eor3 v25.16b, v25.16b, v10.16b, v21.16b
    xar v26.2d, v7.2d, v31.2d, #50
    xar v27.2d, v18.2d, v31.2d, #21
    xar v28.2d, v4.2d, v31.2d, #11
    xar v29.2d, v10.2d, v31.2d, #44
    xar v30.2d, v21.2d, v31.2d, #39
    eor3 v26.16b, v26.16b, v27.16b, v28.16b
    eor3 v26.16b, v26.16b, v29.16b, v30.16b
    xar v27.2d, v25.2d, v31.2d, #14
    eor3 v7.16b, v7.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #43
    eor3 v18.16b, v18.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #53
    eor3 v4.16b, v4.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #20
    eor3 v10.16b, v10.16b, v27.16b, v26.16b
    xar v27.2d, v25.2d, v31.2d, #25
    eor3 v21.16b, v21.16b, v27.16b, v26.16b
    str d0, [x0, #0]
    str d24, [x0, #8]
    str d18, [x0, #16]
    str d12, [x0, #24]
    str d6, [x0, #32]
    str d1, [x0, #40]
    str d20, [x0, #48]
    str d19, [x0, #56]
    str d13, [x0, #64]
    str d7, [x0, #72]
    str d2, [x0, #80]
    str d21, [x0, #88]
    str d15, [x0, #96]
    str d14, [x0, #104]
    str d8, [x0, #112]
    str d3, [x0, #120]
    str d22, [x0, #128]
    str d16, [x0, #136]
    str d10, [x0, #144]
    str d9, [x0, #152]
    str d4, [x0, #160]
    str d23, [x0, #168]
    str d17, [x0, #176]
    str d11, [x0, #184]
    str d5, [x0, #192]
    ldp d8, d9, [sp, #0]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret
.p2align 3
L_f1600_rc:
    .quad 0xb7e151628aed2a6a
    .quad 0xaf82a3cd15dad4d7
    .quad 0x9f4546922bb529ad
    .quad 0xfeca8c2c576ad359
    .quad 0x3dd51950aed526b1
    .quad 0x7baa32a15daa4d62
    .quad 0xf7546542bb549ac4
    .quad 0x2ee8cb8d76a9b58b
    .quad 0x5dd1971aed536b16
    .quad 0xbba32e35daa6d62c
    .quad 0xb7065d63b54d2c5b
    .quad 0xae4cbbcf6a9ad8b5
    .quad 0x9cd97696d5353169
    .quad 0xf9f2ec25aa6ae2d1
    .quad 0x33a5d94354d545a1
    .quad 0x674bb286a9aa8b42
