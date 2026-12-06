/* Fused SHA3 rounds, exact single/dual and streaming state API. */
#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
.arch armv8.4-a+sha3
#endif
.text
.p2align 4
.globl SYM(pqf_scloud_fused_keccak)
SYM(pqf_scloud_fused_keccak):
    sub sp, sp, #64
    stp d8, d9, [sp, #0]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp d0, d1, [x0, #0]
    ldp d2, d3, [x0, #16]
    ldp d4, d5, [x0, #32]
    ldp d6, d7, [x0, #48]
    ldp d8, d9, [x0, #64]
    ldp d10, d11, [x0, #80]
    ldp d12, d13, [x0, #96]
    ldp d14, d15, [x0, #112]
    ldp d16, d17, [x0, #128]
    ldp d18, d19, [x0, #144]
    ldp d20, d21, [x0, #160]
    ldp d22, d23, [x0, #176]
    ldr d24, [x0, #192]
    mov w6, #0
    b Lfused_start
.p2align 4
.globl SYM(pqf_scloud_fused_keccak2)
SYM(pqf_scloud_fused_keccak2):
    sub sp, sp, #64
    stp d8, d9, [sp, #0]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp q0, q1, [x0, #0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q8, q9, [x0, #128]
    ldp q10, q11, [x0, #160]
    ldp q12, q13, [x0, #192]
    ldp q14, q15, [x0, #224]
    ldp q16, q17, [x0, #256]
    ldp q18, q19, [x0, #288]
    ldp q20, q21, [x0, #320]
    ldp q22, q23, [x0, #352]
    ldr q24, [x0, #384]
    mov w6, #1
    b Lfused_start
.p2align 4
.globl SYM(pqf_scloud_fused_keccak2_squeeze)
SYM(pqf_scloud_fused_keccak2_squeeze):
    cbz x3, Lfused_return
    sub sp, sp, #64
    stp d8, d9, [sp, #0]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp q0, q1, [x0, #0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q8, q9, [x0, #128]
    ldp q10, q11, [x0, #160]
    ldp q12, q13, [x0, #192]
    ldp q14, q15, [x0, #224]
    ldp q16, q17, [x0, #256]
    ldp q18, q19, [x0, #288]
    ldp q20, q21, [x0, #320]
    ldp q22, q23, [x0, #352]
    ldr q24, [x0, #384]
    mov w6, #2
    mov x9, x1
    mov x10, x2
    mov x11, x3
Lfused_start:
    movi v31.16b, #0
Lfused_block:
#if defined(__APPLE__)
    adrp x4, Lfused_rc@PAGE
    add x4, x4, Lfused_rc@PAGEOFF
#else
    adrp x4, Lfused_rc
    add x4, x4, :lo12:Lfused_rc
#endif
    eor3 v25.16b, v0.16b, v5.16b, v10.16b
    eor3 v25.16b, v25.16b, v15.16b, v20.16b
    eor3 v26.16b, v1.16b, v6.16b, v11.16b
    eor3 v26.16b, v26.16b, v16.16b, v21.16b
    eor3 v27.16b, v2.16b, v7.16b, v12.16b
    eor3 v27.16b, v27.16b, v17.16b, v22.16b
    eor3 v28.16b, v3.16b, v8.16b, v13.16b
    eor3 v28.16b, v28.16b, v18.16b, v23.16b
    eor3 v29.16b, v4.16b, v9.16b, v14.16b
    eor3 v29.16b, v29.16b, v19.16b, v24.16b
    rax1 v30.2d, v29.2d, v26.2d
    eor v0.16b, v0.16b, v30.16b
    xar v5.2d, v5.2d, v30.2d, #28
    xar v10.2d, v10.2d, v30.2d, #61
    xar v15.2d, v15.2d, v30.2d, #23
    xar v20.2d, v20.2d, v30.2d, #46
    rax1 v30.2d, v25.2d, v27.2d
    xar v1.2d, v1.2d, v30.2d, #63
    xar v6.2d, v6.2d, v30.2d, #20
    xar v11.2d, v11.2d, v30.2d, #54
    xar v16.2d, v16.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v26.2d, v28.2d
    xar v2.2d, v2.2d, v30.2d, #2
    xar v7.2d, v7.2d, v30.2d, #58
    xar v12.2d, v12.2d, v30.2d, #21
    xar v17.2d, v17.2d, v30.2d, #49
    xar v22.2d, v22.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v3.2d, v3.2d, v30.2d, #36
    xar v8.2d, v8.2d, v30.2d, #9
    xar v13.2d, v13.2d, v30.2d, #39
    xar v18.2d, v18.2d, v30.2d, #43
    xar v23.2d, v23.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v25.2d
    xar v4.2d, v4.2d, v30.2d, #37
    xar v9.2d, v9.2d, v30.2d, #44
    xar v14.2d, v14.2d, v30.2d, #25
    xar v19.2d, v19.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v25.16b, v0.16b, v12.16b, v6.16b
    bcax v26.16b, v6.16b, v18.16b, v12.16b
    bcax v12.16b, v12.16b, v24.16b, v18.16b
    bcax v18.16b, v18.16b, v0.16b, v24.16b
    bcax v24.16b, v24.16b, v6.16b, v0.16b
    bcax v0.16b, v3.16b, v10.16b, v9.16b
    bcax v6.16b, v9.16b, v16.16b, v10.16b
    bcax v10.16b, v10.16b, v22.16b, v16.16b
    bcax v16.16b, v16.16b, v3.16b, v22.16b
    bcax v22.16b, v22.16b, v9.16b, v3.16b
    bcax v3.16b, v1.16b, v13.16b, v7.16b
    bcax v9.16b, v7.16b, v19.16b, v13.16b
    bcax v13.16b, v13.16b, v20.16b, v19.16b
    bcax v19.16b, v19.16b, v1.16b, v20.16b
    bcax v20.16b, v20.16b, v7.16b, v1.16b
    bcax v1.16b, v4.16b, v11.16b, v5.16b
    bcax v7.16b, v5.16b, v17.16b, v11.16b
    bcax v11.16b, v11.16b, v23.16b, v17.16b
    bcax v17.16b, v17.16b, v4.16b, v23.16b
    bcax v23.16b, v23.16b, v5.16b, v4.16b
    bcax v4.16b, v2.16b, v14.16b, v8.16b
    bcax v5.16b, v8.16b, v15.16b, v14.16b
    bcax v14.16b, v14.16b, v21.16b, v15.16b
    bcax v15.16b, v15.16b, v2.16b, v21.16b
    bcax v21.16b, v21.16b, v8.16b, v2.16b
    ld1r {v2.2d}, [x4], #8
    eor v25.16b, v25.16b, v2.16b
    eor3 v2.16b, v25.16b, v0.16b, v3.16b
    eor3 v2.16b, v2.16b, v1.16b, v4.16b
    eor3 v8.16b, v26.16b, v6.16b, v9.16b
    eor3 v8.16b, v8.16b, v7.16b, v5.16b
    eor3 v27.16b, v12.16b, v10.16b, v13.16b
    eor3 v27.16b, v27.16b, v11.16b, v14.16b
    eor3 v28.16b, v18.16b, v16.16b, v19.16b
    eor3 v28.16b, v28.16b, v17.16b, v15.16b
    eor3 v29.16b, v24.16b, v22.16b, v20.16b
    eor3 v29.16b, v29.16b, v23.16b, v21.16b
    rax1 v30.2d, v29.2d, v8.2d
    eor v25.16b, v25.16b, v30.16b
    xar v0.2d, v0.2d, v30.2d, #28
    xar v3.2d, v3.2d, v30.2d, #61
    xar v1.2d, v1.2d, v30.2d, #23
    xar v4.2d, v4.2d, v30.2d, #46
    rax1 v30.2d, v2.2d, v27.2d
    xar v26.2d, v26.2d, v30.2d, #63
    xar v6.2d, v6.2d, v30.2d, #20
    xar v9.2d, v9.2d, v30.2d, #54
    xar v7.2d, v7.2d, v30.2d, #19
    xar v5.2d, v5.2d, v30.2d, #62
    rax1 v30.2d, v8.2d, v28.2d
    xar v12.2d, v12.2d, v30.2d, #2
    xar v10.2d, v10.2d, v30.2d, #58
    xar v13.2d, v13.2d, v30.2d, #21
    xar v11.2d, v11.2d, v30.2d, #49
    xar v14.2d, v14.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v18.2d, v18.2d, v30.2d, #36
    xar v16.2d, v16.2d, v30.2d, #9
    xar v19.2d, v19.2d, v30.2d, #39
    xar v17.2d, v17.2d, v30.2d, #43
    xar v15.2d, v15.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v2.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v22.2d, v22.2d, v30.2d, #44
    xar v20.2d, v20.2d, v30.2d, #25
    xar v23.2d, v23.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v2.16b, v25.16b, v13.16b, v6.16b
    bcax v8.16b, v6.16b, v17.16b, v13.16b
    bcax v13.16b, v13.16b, v21.16b, v17.16b
    bcax v17.16b, v17.16b, v25.16b, v21.16b
    bcax v21.16b, v21.16b, v6.16b, v25.16b
    bcax v6.16b, v18.16b, v3.16b, v22.16b
    bcax v25.16b, v22.16b, v7.16b, v3.16b
    bcax v3.16b, v3.16b, v14.16b, v7.16b
    bcax v7.16b, v7.16b, v18.16b, v14.16b
    bcax v14.16b, v14.16b, v22.16b, v18.16b
    bcax v18.16b, v26.16b, v19.16b, v10.16b
    bcax v22.16b, v10.16b, v23.16b, v19.16b
    bcax v19.16b, v19.16b, v4.16b, v23.16b
    bcax v23.16b, v23.16b, v26.16b, v4.16b
    bcax v4.16b, v4.16b, v10.16b, v26.16b
    bcax v10.16b, v24.16b, v9.16b, v0.16b
    bcax v26.16b, v0.16b, v11.16b, v9.16b
    bcax v9.16b, v9.16b, v15.16b, v11.16b
    bcax v11.16b, v11.16b, v24.16b, v15.16b
    bcax v15.16b, v15.16b, v0.16b, v24.16b
    bcax v0.16b, v12.16b, v20.16b, v16.16b
    bcax v24.16b, v16.16b, v1.16b, v20.16b
    bcax v20.16b, v20.16b, v5.16b, v1.16b
    bcax v1.16b, v1.16b, v12.16b, v5.16b
    bcax v5.16b, v5.16b, v16.16b, v12.16b
    ld1r {v12.2d}, [x4], #8
    eor v2.16b, v2.16b, v12.16b
    eor3 v12.16b, v2.16b, v6.16b, v18.16b
    eor3 v12.16b, v12.16b, v10.16b, v0.16b
    eor3 v16.16b, v8.16b, v25.16b, v22.16b
    eor3 v16.16b, v16.16b, v26.16b, v24.16b
    eor3 v27.16b, v13.16b, v3.16b, v19.16b
    eor3 v27.16b, v27.16b, v9.16b, v20.16b
    eor3 v28.16b, v17.16b, v7.16b, v23.16b
    eor3 v28.16b, v28.16b, v11.16b, v1.16b
    eor3 v29.16b, v21.16b, v14.16b, v4.16b
    eor3 v29.16b, v29.16b, v15.16b, v5.16b
    rax1 v30.2d, v29.2d, v16.2d
    eor v2.16b, v2.16b, v30.16b
    xar v6.2d, v6.2d, v30.2d, #28
    xar v18.2d, v18.2d, v30.2d, #61
    xar v10.2d, v10.2d, v30.2d, #23
    xar v0.2d, v0.2d, v30.2d, #46
    rax1 v30.2d, v12.2d, v27.2d
    xar v8.2d, v8.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v22.2d, v22.2d, v30.2d, #54
    xar v26.2d, v26.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v16.2d, v28.2d
    xar v13.2d, v13.2d, v30.2d, #2
    xar v3.2d, v3.2d, v30.2d, #58
    xar v19.2d, v19.2d, v30.2d, #21
    xar v9.2d, v9.2d, v30.2d, #49
    xar v20.2d, v20.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v17.2d, v17.2d, v30.2d, #36
    xar v7.2d, v7.2d, v30.2d, #9
    xar v23.2d, v23.2d, v30.2d, #39
    xar v11.2d, v11.2d, v30.2d, #43
    xar v1.2d, v1.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v12.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v14.2d, v14.2d, v30.2d, #44
    xar v4.2d, v4.2d, v30.2d, #25
    xar v15.2d, v15.2d, v30.2d, #56
    xar v5.2d, v5.2d, v30.2d, #50
    bcax v12.16b, v2.16b, v19.16b, v25.16b
    bcax v16.16b, v25.16b, v11.16b, v19.16b
    bcax v19.16b, v19.16b, v5.16b, v11.16b
    bcax v11.16b, v11.16b, v2.16b, v5.16b
    bcax v5.16b, v5.16b, v25.16b, v2.16b
    bcax v2.16b, v17.16b, v18.16b, v14.16b
    bcax v25.16b, v14.16b, v26.16b, v18.16b
    bcax v18.16b, v18.16b, v20.16b, v26.16b
    bcax v26.16b, v26.16b, v17.16b, v20.16b
    bcax v20.16b, v20.16b, v14.16b, v17.16b
    bcax v14.16b, v8.16b, v23.16b, v3.16b
    bcax v17.16b, v3.16b, v15.16b, v23.16b
    bcax v23.16b, v23.16b, v0.16b, v15.16b
    bcax v15.16b, v15.16b, v8.16b, v0.16b
    bcax v0.16b, v0.16b, v3.16b, v8.16b
    bcax v3.16b, v21.16b, v22.16b, v6.16b
    bcax v8.16b, v6.16b, v9.16b, v22.16b
    bcax v22.16b, v22.16b, v1.16b, v9.16b
    bcax v9.16b, v9.16b, v21.16b, v1.16b
    bcax v1.16b, v1.16b, v6.16b, v21.16b
    bcax v6.16b, v13.16b, v4.16b, v7.16b
    bcax v21.16b, v7.16b, v10.16b, v4.16b
    bcax v4.16b, v4.16b, v24.16b, v10.16b
    bcax v10.16b, v10.16b, v13.16b, v24.16b
    bcax v24.16b, v24.16b, v7.16b, v13.16b
    ld1r {v7.2d}, [x4], #8
    eor v12.16b, v12.16b, v7.16b
    eor3 v7.16b, v12.16b, v2.16b, v14.16b
    eor3 v7.16b, v7.16b, v3.16b, v6.16b
    eor3 v13.16b, v16.16b, v25.16b, v17.16b
    eor3 v13.16b, v13.16b, v8.16b, v21.16b
    eor3 v27.16b, v19.16b, v18.16b, v23.16b
    eor3 v27.16b, v27.16b, v22.16b, v4.16b
    eor3 v28.16b, v11.16b, v26.16b, v15.16b
    eor3 v28.16b, v28.16b, v9.16b, v10.16b
    eor3 v29.16b, v5.16b, v20.16b, v0.16b
    eor3 v29.16b, v29.16b, v1.16b, v24.16b
    rax1 v30.2d, v29.2d, v13.2d
    eor v12.16b, v12.16b, v30.16b
    xar v2.2d, v2.2d, v30.2d, #28
    xar v14.2d, v14.2d, v30.2d, #61
    xar v3.2d, v3.2d, v30.2d, #23
    xar v6.2d, v6.2d, v30.2d, #46
    rax1 v30.2d, v7.2d, v27.2d
    xar v16.2d, v16.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v17.2d, v17.2d, v30.2d, #54
    xar v8.2d, v8.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v13.2d, v28.2d
    xar v19.2d, v19.2d, v30.2d, #2
    xar v18.2d, v18.2d, v30.2d, #58
    xar v23.2d, v23.2d, v30.2d, #21
    xar v22.2d, v22.2d, v30.2d, #49
    xar v4.2d, v4.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v11.2d, v11.2d, v30.2d, #36
    xar v26.2d, v26.2d, v30.2d, #9
    xar v15.2d, v15.2d, v30.2d, #39
    xar v9.2d, v9.2d, v30.2d, #43
    xar v10.2d, v10.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v7.2d
    xar v5.2d, v5.2d, v30.2d, #37
    xar v20.2d, v20.2d, v30.2d, #44
    xar v0.2d, v0.2d, v30.2d, #25
    xar v1.2d, v1.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v7.16b, v12.16b, v23.16b, v25.16b
    bcax v13.16b, v25.16b, v9.16b, v23.16b
    bcax v23.16b, v23.16b, v24.16b, v9.16b
    bcax v9.16b, v9.16b, v12.16b, v24.16b
    bcax v24.16b, v24.16b, v25.16b, v12.16b
    bcax v12.16b, v11.16b, v14.16b, v20.16b
    bcax v25.16b, v20.16b, v8.16b, v14.16b
    bcax v14.16b, v14.16b, v4.16b, v8.16b
    bcax v8.16b, v8.16b, v11.16b, v4.16b
    bcax v4.16b, v4.16b, v20.16b, v11.16b
    bcax v11.16b, v16.16b, v15.16b, v18.16b
    bcax v20.16b, v18.16b, v1.16b, v15.16b
    bcax v15.16b, v15.16b, v6.16b, v1.16b
    bcax v1.16b, v1.16b, v16.16b, v6.16b
    bcax v6.16b, v6.16b, v18.16b, v16.16b
    bcax v16.16b, v5.16b, v17.16b, v2.16b
    bcax v18.16b, v2.16b, v22.16b, v17.16b
    bcax v17.16b, v17.16b, v10.16b, v22.16b
    bcax v22.16b, v22.16b, v5.16b, v10.16b
    bcax v10.16b, v10.16b, v2.16b, v5.16b
    bcax v2.16b, v19.16b, v0.16b, v26.16b
    bcax v5.16b, v26.16b, v3.16b, v0.16b
    bcax v0.16b, v0.16b, v21.16b, v3.16b
    bcax v3.16b, v3.16b, v19.16b, v21.16b
    bcax v21.16b, v21.16b, v26.16b, v19.16b
    ld1r {v19.2d}, [x4], #8
    eor v7.16b, v7.16b, v19.16b
    eor3 v19.16b, v7.16b, v12.16b, v11.16b
    eor3 v19.16b, v19.16b, v16.16b, v2.16b
    eor3 v26.16b, v13.16b, v25.16b, v20.16b
    eor3 v26.16b, v26.16b, v18.16b, v5.16b
    eor3 v27.16b, v23.16b, v14.16b, v15.16b
    eor3 v27.16b, v27.16b, v17.16b, v0.16b
    eor3 v28.16b, v9.16b, v8.16b, v1.16b
    eor3 v28.16b, v28.16b, v22.16b, v3.16b
    eor3 v29.16b, v24.16b, v4.16b, v6.16b
    eor3 v29.16b, v29.16b, v10.16b, v21.16b
    rax1 v30.2d, v29.2d, v26.2d
    eor v7.16b, v7.16b, v30.16b
    xar v12.2d, v12.2d, v30.2d, #28
    xar v11.2d, v11.2d, v30.2d, #61
    xar v16.2d, v16.2d, v30.2d, #23
    xar v2.2d, v2.2d, v30.2d, #46
    rax1 v30.2d, v19.2d, v27.2d
    xar v13.2d, v13.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v20.2d, v20.2d, v30.2d, #54
    xar v18.2d, v18.2d, v30.2d, #19
    xar v5.2d, v5.2d, v30.2d, #62
    rax1 v30.2d, v26.2d, v28.2d
    xar v23.2d, v23.2d, v30.2d, #2
    xar v14.2d, v14.2d, v30.2d, #58
    xar v15.2d, v15.2d, v30.2d, #21
    xar v17.2d, v17.2d, v30.2d, #49
    xar v0.2d, v0.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v9.2d, v9.2d, v30.2d, #36
    xar v8.2d, v8.2d, v30.2d, #9
    xar v1.2d, v1.2d, v30.2d, #39
    xar v22.2d, v22.2d, v30.2d, #43
    xar v3.2d, v3.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v19.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v4.2d, v4.2d, v30.2d, #44
    xar v6.2d, v6.2d, v30.2d, #25
    xar v10.2d, v10.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v19.16b, v7.16b, v15.16b, v25.16b
    bcax v26.16b, v25.16b, v22.16b, v15.16b
    bcax v15.16b, v15.16b, v21.16b, v22.16b
    bcax v22.16b, v22.16b, v7.16b, v21.16b
    bcax v21.16b, v21.16b, v25.16b, v7.16b
    bcax v7.16b, v9.16b, v11.16b, v4.16b
    bcax v25.16b, v4.16b, v18.16b, v11.16b
    bcax v11.16b, v11.16b, v0.16b, v18.16b
    bcax v18.16b, v18.16b, v9.16b, v0.16b
    bcax v0.16b, v0.16b, v4.16b, v9.16b
    bcax v4.16b, v13.16b, v1.16b, v14.16b
    bcax v9.16b, v14.16b, v10.16b, v1.16b
    bcax v1.16b, v1.16b, v2.16b, v10.16b
    bcax v10.16b, v10.16b, v13.16b, v2.16b
    bcax v2.16b, v2.16b, v14.16b, v13.16b
    bcax v13.16b, v24.16b, v20.16b, v12.16b
    bcax v14.16b, v12.16b, v17.16b, v20.16b
    bcax v20.16b, v20.16b, v3.16b, v17.16b
    bcax v17.16b, v17.16b, v24.16b, v3.16b
    bcax v3.16b, v3.16b, v12.16b, v24.16b
    bcax v12.16b, v23.16b, v6.16b, v8.16b
    bcax v24.16b, v8.16b, v16.16b, v6.16b
    bcax v6.16b, v6.16b, v5.16b, v16.16b
    bcax v16.16b, v16.16b, v23.16b, v5.16b
    bcax v5.16b, v5.16b, v8.16b, v23.16b
    ld1r {v8.2d}, [x4], #8
    eor v19.16b, v19.16b, v8.16b
    eor3 v8.16b, v19.16b, v7.16b, v4.16b
    eor3 v8.16b, v8.16b, v13.16b, v12.16b
    eor3 v23.16b, v26.16b, v25.16b, v9.16b
    eor3 v23.16b, v23.16b, v14.16b, v24.16b
    eor3 v27.16b, v15.16b, v11.16b, v1.16b
    eor3 v27.16b, v27.16b, v20.16b, v6.16b
    eor3 v28.16b, v22.16b, v18.16b, v10.16b
    eor3 v28.16b, v28.16b, v17.16b, v16.16b
    eor3 v29.16b, v21.16b, v0.16b, v2.16b
    eor3 v29.16b, v29.16b, v3.16b, v5.16b
    rax1 v30.2d, v29.2d, v23.2d
    eor v19.16b, v19.16b, v30.16b
    xar v7.2d, v7.2d, v30.2d, #28
    xar v4.2d, v4.2d, v30.2d, #61
    xar v13.2d, v13.2d, v30.2d, #23
    xar v12.2d, v12.2d, v30.2d, #46
    rax1 v30.2d, v8.2d, v27.2d
    xar v26.2d, v26.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v9.2d, v9.2d, v30.2d, #54
    xar v14.2d, v14.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v23.2d, v28.2d
    xar v15.2d, v15.2d, v30.2d, #2
    xar v11.2d, v11.2d, v30.2d, #58
    xar v1.2d, v1.2d, v30.2d, #21
    xar v20.2d, v20.2d, v30.2d, #49
    xar v6.2d, v6.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v22.2d, v22.2d, v30.2d, #36
    xar v18.2d, v18.2d, v30.2d, #9
    xar v10.2d, v10.2d, v30.2d, #39
    xar v17.2d, v17.2d, v30.2d, #43
    xar v16.2d, v16.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v8.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v0.2d, v0.2d, v30.2d, #44
    xar v2.2d, v2.2d, v30.2d, #25
    xar v3.2d, v3.2d, v30.2d, #56
    xar v5.2d, v5.2d, v30.2d, #50
    bcax v8.16b, v19.16b, v1.16b, v25.16b
    bcax v23.16b, v25.16b, v17.16b, v1.16b
    bcax v1.16b, v1.16b, v5.16b, v17.16b
    bcax v17.16b, v17.16b, v19.16b, v5.16b
    bcax v5.16b, v5.16b, v25.16b, v19.16b
    bcax v19.16b, v22.16b, v4.16b, v0.16b
    bcax v25.16b, v0.16b, v14.16b, v4.16b
    bcax v4.16b, v4.16b, v6.16b, v14.16b
    bcax v14.16b, v14.16b, v22.16b, v6.16b
    bcax v6.16b, v6.16b, v0.16b, v22.16b
    bcax v0.16b, v26.16b, v10.16b, v11.16b
    bcax v22.16b, v11.16b, v3.16b, v10.16b
    bcax v10.16b, v10.16b, v12.16b, v3.16b
    bcax v3.16b, v3.16b, v26.16b, v12.16b
    bcax v12.16b, v12.16b, v11.16b, v26.16b
    bcax v11.16b, v21.16b, v9.16b, v7.16b
    bcax v26.16b, v7.16b, v20.16b, v9.16b
    bcax v9.16b, v9.16b, v16.16b, v20.16b
    bcax v20.16b, v20.16b, v21.16b, v16.16b
    bcax v16.16b, v16.16b, v7.16b, v21.16b
    bcax v7.16b, v15.16b, v2.16b, v18.16b
    bcax v21.16b, v18.16b, v13.16b, v2.16b
    bcax v2.16b, v2.16b, v24.16b, v13.16b
    bcax v13.16b, v13.16b, v15.16b, v24.16b
    bcax v24.16b, v24.16b, v18.16b, v15.16b
    ld1r {v15.2d}, [x4], #8
    eor v8.16b, v8.16b, v15.16b
    eor3 v15.16b, v8.16b, v19.16b, v0.16b
    eor3 v15.16b, v15.16b, v11.16b, v7.16b
    eor3 v18.16b, v23.16b, v25.16b, v22.16b
    eor3 v18.16b, v18.16b, v26.16b, v21.16b
    eor3 v27.16b, v1.16b, v4.16b, v10.16b
    eor3 v27.16b, v27.16b, v9.16b, v2.16b
    eor3 v28.16b, v17.16b, v14.16b, v3.16b
    eor3 v28.16b, v28.16b, v20.16b, v13.16b
    eor3 v29.16b, v5.16b, v6.16b, v12.16b
    eor3 v29.16b, v29.16b, v16.16b, v24.16b
    rax1 v30.2d, v29.2d, v18.2d
    eor v8.16b, v8.16b, v30.16b
    xar v19.2d, v19.2d, v30.2d, #28
    xar v0.2d, v0.2d, v30.2d, #61
    xar v11.2d, v11.2d, v30.2d, #23
    xar v7.2d, v7.2d, v30.2d, #46
    rax1 v30.2d, v15.2d, v27.2d
    xar v23.2d, v23.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v22.2d, v22.2d, v30.2d, #54
    xar v26.2d, v26.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v18.2d, v28.2d
    xar v1.2d, v1.2d, v30.2d, #2
    xar v4.2d, v4.2d, v30.2d, #58
    xar v10.2d, v10.2d, v30.2d, #21
    xar v9.2d, v9.2d, v30.2d, #49
    xar v2.2d, v2.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v17.2d, v17.2d, v30.2d, #36
    xar v14.2d, v14.2d, v30.2d, #9
    xar v3.2d, v3.2d, v30.2d, #39
    xar v20.2d, v20.2d, v30.2d, #43
    xar v13.2d, v13.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v15.2d
    xar v5.2d, v5.2d, v30.2d, #37
    xar v6.2d, v6.2d, v30.2d, #44
    xar v12.2d, v12.2d, v30.2d, #25
    xar v16.2d, v16.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v15.16b, v8.16b, v10.16b, v25.16b
    bcax v18.16b, v25.16b, v20.16b, v10.16b
    bcax v10.16b, v10.16b, v24.16b, v20.16b
    bcax v20.16b, v20.16b, v8.16b, v24.16b
    bcax v24.16b, v24.16b, v25.16b, v8.16b
    bcax v8.16b, v17.16b, v0.16b, v6.16b
    bcax v25.16b, v6.16b, v26.16b, v0.16b
    bcax v0.16b, v0.16b, v2.16b, v26.16b
    bcax v26.16b, v26.16b, v17.16b, v2.16b
    bcax v2.16b, v2.16b, v6.16b, v17.16b
    bcax v6.16b, v23.16b, v3.16b, v4.16b
    bcax v17.16b, v4.16b, v16.16b, v3.16b
    bcax v3.16b, v3.16b, v7.16b, v16.16b
    bcax v16.16b, v16.16b, v23.16b, v7.16b
    bcax v7.16b, v7.16b, v4.16b, v23.16b
    bcax v4.16b, v5.16b, v22.16b, v19.16b
    bcax v23.16b, v19.16b, v9.16b, v22.16b
    bcax v22.16b, v22.16b, v13.16b, v9.16b
    bcax v9.16b, v9.16b, v5.16b, v13.16b
    bcax v13.16b, v13.16b, v19.16b, v5.16b
    bcax v5.16b, v1.16b, v12.16b, v14.16b
    bcax v19.16b, v14.16b, v11.16b, v12.16b
    bcax v12.16b, v12.16b, v21.16b, v11.16b
    bcax v11.16b, v11.16b, v1.16b, v21.16b
    bcax v21.16b, v21.16b, v14.16b, v1.16b
    ld1r {v1.2d}, [x4], #8
    eor v15.16b, v15.16b, v1.16b
    eor3 v1.16b, v15.16b, v8.16b, v6.16b
    eor3 v1.16b, v1.16b, v4.16b, v5.16b
    eor3 v14.16b, v18.16b, v25.16b, v17.16b
    eor3 v14.16b, v14.16b, v23.16b, v19.16b
    eor3 v27.16b, v10.16b, v0.16b, v3.16b
    eor3 v27.16b, v27.16b, v22.16b, v12.16b
    eor3 v28.16b, v20.16b, v26.16b, v16.16b
    eor3 v28.16b, v28.16b, v9.16b, v11.16b
    eor3 v29.16b, v24.16b, v2.16b, v7.16b
    eor3 v29.16b, v29.16b, v13.16b, v21.16b
    rax1 v30.2d, v29.2d, v14.2d
    eor v15.16b, v15.16b, v30.16b
    xar v8.2d, v8.2d, v30.2d, #28
    xar v6.2d, v6.2d, v30.2d, #61
    xar v4.2d, v4.2d, v30.2d, #23
    xar v5.2d, v5.2d, v30.2d, #46
    rax1 v30.2d, v1.2d, v27.2d
    xar v18.2d, v18.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v17.2d, v17.2d, v30.2d, #54
    xar v23.2d, v23.2d, v30.2d, #19
    xar v19.2d, v19.2d, v30.2d, #62
    rax1 v30.2d, v14.2d, v28.2d
    xar v10.2d, v10.2d, v30.2d, #2
    xar v0.2d, v0.2d, v30.2d, #58
    xar v3.2d, v3.2d, v30.2d, #21
    xar v22.2d, v22.2d, v30.2d, #49
    xar v12.2d, v12.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v20.2d, v20.2d, v30.2d, #36
    xar v26.2d, v26.2d, v30.2d, #9
    xar v16.2d, v16.2d, v30.2d, #39
    xar v9.2d, v9.2d, v30.2d, #43
    xar v11.2d, v11.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v1.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v2.2d, v2.2d, v30.2d, #44
    xar v7.2d, v7.2d, v30.2d, #25
    xar v13.2d, v13.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v1.16b, v15.16b, v3.16b, v25.16b
    bcax v14.16b, v25.16b, v9.16b, v3.16b
    bcax v3.16b, v3.16b, v21.16b, v9.16b
    bcax v9.16b, v9.16b, v15.16b, v21.16b
    bcax v21.16b, v21.16b, v25.16b, v15.16b
    bcax v15.16b, v20.16b, v6.16b, v2.16b
    bcax v25.16b, v2.16b, v23.16b, v6.16b
    bcax v6.16b, v6.16b, v12.16b, v23.16b
    bcax v23.16b, v23.16b, v20.16b, v12.16b
    bcax v12.16b, v12.16b, v2.16b, v20.16b
    bcax v2.16b, v18.16b, v16.16b, v0.16b
    bcax v20.16b, v0.16b, v13.16b, v16.16b
    bcax v16.16b, v16.16b, v5.16b, v13.16b
    bcax v13.16b, v13.16b, v18.16b, v5.16b
    bcax v5.16b, v5.16b, v0.16b, v18.16b
    bcax v0.16b, v24.16b, v17.16b, v8.16b
    bcax v18.16b, v8.16b, v22.16b, v17.16b
    bcax v17.16b, v17.16b, v11.16b, v22.16b
    bcax v22.16b, v22.16b, v24.16b, v11.16b
    bcax v11.16b, v11.16b, v8.16b, v24.16b
    bcax v8.16b, v10.16b, v7.16b, v26.16b
    bcax v24.16b, v26.16b, v4.16b, v7.16b
    bcax v7.16b, v7.16b, v19.16b, v4.16b
    bcax v4.16b, v4.16b, v10.16b, v19.16b
    bcax v19.16b, v19.16b, v26.16b, v10.16b
    ld1r {v10.2d}, [x4], #8
    eor v1.16b, v1.16b, v10.16b
    eor3 v10.16b, v1.16b, v15.16b, v2.16b
    eor3 v10.16b, v10.16b, v0.16b, v8.16b
    eor3 v26.16b, v14.16b, v25.16b, v20.16b
    eor3 v26.16b, v26.16b, v18.16b, v24.16b
    eor3 v27.16b, v3.16b, v6.16b, v16.16b
    eor3 v27.16b, v27.16b, v17.16b, v7.16b
    eor3 v28.16b, v9.16b, v23.16b, v13.16b
    eor3 v28.16b, v28.16b, v22.16b, v4.16b
    eor3 v29.16b, v21.16b, v12.16b, v5.16b
    eor3 v29.16b, v29.16b, v11.16b, v19.16b
    rax1 v30.2d, v29.2d, v26.2d
    eor v1.16b, v1.16b, v30.16b
    xar v15.2d, v15.2d, v30.2d, #28
    xar v2.2d, v2.2d, v30.2d, #61
    xar v0.2d, v0.2d, v30.2d, #23
    xar v8.2d, v8.2d, v30.2d, #46
    rax1 v30.2d, v10.2d, v27.2d
    xar v14.2d, v14.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v20.2d, v20.2d, v30.2d, #54
    xar v18.2d, v18.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v26.2d, v28.2d
    xar v3.2d, v3.2d, v30.2d, #2
    xar v6.2d, v6.2d, v30.2d, #58
    xar v16.2d, v16.2d, v30.2d, #21
    xar v17.2d, v17.2d, v30.2d, #49
    xar v7.2d, v7.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v9.2d, v9.2d, v30.2d, #36
    xar v23.2d, v23.2d, v30.2d, #9
    xar v13.2d, v13.2d, v30.2d, #39
    xar v22.2d, v22.2d, v30.2d, #43
    xar v4.2d, v4.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v10.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v12.2d, v12.2d, v30.2d, #44
    xar v5.2d, v5.2d, v30.2d, #25
    xar v11.2d, v11.2d, v30.2d, #56
    xar v19.2d, v19.2d, v30.2d, #50
    bcax v10.16b, v1.16b, v16.16b, v25.16b
    bcax v26.16b, v25.16b, v22.16b, v16.16b
    bcax v16.16b, v16.16b, v19.16b, v22.16b
    bcax v22.16b, v22.16b, v1.16b, v19.16b
    bcax v19.16b, v19.16b, v25.16b, v1.16b
    bcax v1.16b, v9.16b, v2.16b, v12.16b
    bcax v25.16b, v12.16b, v18.16b, v2.16b
    bcax v2.16b, v2.16b, v7.16b, v18.16b
    bcax v18.16b, v18.16b, v9.16b, v7.16b
    bcax v7.16b, v7.16b, v12.16b, v9.16b
    bcax v9.16b, v14.16b, v13.16b, v6.16b
    bcax v12.16b, v6.16b, v11.16b, v13.16b
    bcax v13.16b, v13.16b, v8.16b, v11.16b
    bcax v11.16b, v11.16b, v14.16b, v8.16b
    bcax v8.16b, v8.16b, v6.16b, v14.16b
    bcax v6.16b, v21.16b, v20.16b, v15.16b
    bcax v14.16b, v15.16b, v17.16b, v20.16b
    bcax v20.16b, v20.16b, v4.16b, v17.16b
    bcax v17.16b, v17.16b, v21.16b, v4.16b
    bcax v4.16b, v4.16b, v15.16b, v21.16b
    bcax v15.16b, v3.16b, v5.16b, v23.16b
    bcax v21.16b, v23.16b, v0.16b, v5.16b
    bcax v5.16b, v5.16b, v24.16b, v0.16b
    bcax v0.16b, v0.16b, v3.16b, v24.16b
    bcax v24.16b, v24.16b, v23.16b, v3.16b
    ld1r {v3.2d}, [x4], #8
    eor v10.16b, v10.16b, v3.16b
    eor3 v3.16b, v10.16b, v1.16b, v9.16b
    eor3 v3.16b, v3.16b, v6.16b, v15.16b
    eor3 v23.16b, v26.16b, v25.16b, v12.16b
    eor3 v23.16b, v23.16b, v14.16b, v21.16b
    eor3 v27.16b, v16.16b, v2.16b, v13.16b
    eor3 v27.16b, v27.16b, v20.16b, v5.16b
    eor3 v28.16b, v22.16b, v18.16b, v11.16b
    eor3 v28.16b, v28.16b, v17.16b, v0.16b
    eor3 v29.16b, v19.16b, v7.16b, v8.16b
    eor3 v29.16b, v29.16b, v4.16b, v24.16b
    rax1 v30.2d, v29.2d, v23.2d
    eor v10.16b, v10.16b, v30.16b
    xar v1.2d, v1.2d, v30.2d, #28
    xar v9.2d, v9.2d, v30.2d, #61
    xar v6.2d, v6.2d, v30.2d, #23
    xar v15.2d, v15.2d, v30.2d, #46
    rax1 v30.2d, v3.2d, v27.2d
    xar v26.2d, v26.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v12.2d, v12.2d, v30.2d, #54
    xar v14.2d, v14.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v23.2d, v28.2d
    xar v16.2d, v16.2d, v30.2d, #2
    xar v2.2d, v2.2d, v30.2d, #58
    xar v13.2d, v13.2d, v30.2d, #21
    xar v20.2d, v20.2d, v30.2d, #49
    xar v5.2d, v5.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v22.2d, v22.2d, v30.2d, #36
    xar v18.2d, v18.2d, v30.2d, #9
    xar v11.2d, v11.2d, v30.2d, #39
    xar v17.2d, v17.2d, v30.2d, #43
    xar v0.2d, v0.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v3.2d
    xar v19.2d, v19.2d, v30.2d, #37
    xar v7.2d, v7.2d, v30.2d, #44
    xar v8.2d, v8.2d, v30.2d, #25
    xar v4.2d, v4.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v3.16b, v10.16b, v13.16b, v25.16b
    bcax v23.16b, v25.16b, v17.16b, v13.16b
    bcax v13.16b, v13.16b, v24.16b, v17.16b
    bcax v17.16b, v17.16b, v10.16b, v24.16b
    bcax v24.16b, v24.16b, v25.16b, v10.16b
    bcax v10.16b, v22.16b, v9.16b, v7.16b
    bcax v25.16b, v7.16b, v14.16b, v9.16b
    bcax v9.16b, v9.16b, v5.16b, v14.16b
    bcax v14.16b, v14.16b, v22.16b, v5.16b
    bcax v5.16b, v5.16b, v7.16b, v22.16b
    bcax v7.16b, v26.16b, v11.16b, v2.16b
    bcax v22.16b, v2.16b, v4.16b, v11.16b
    bcax v11.16b, v11.16b, v15.16b, v4.16b
    bcax v4.16b, v4.16b, v26.16b, v15.16b
    bcax v15.16b, v15.16b, v2.16b, v26.16b
    bcax v2.16b, v19.16b, v12.16b, v1.16b
    bcax v26.16b, v1.16b, v20.16b, v12.16b
    bcax v12.16b, v12.16b, v0.16b, v20.16b
    bcax v20.16b, v20.16b, v19.16b, v0.16b
    bcax v0.16b, v0.16b, v1.16b, v19.16b
    bcax v1.16b, v16.16b, v8.16b, v18.16b
    bcax v19.16b, v18.16b, v6.16b, v8.16b
    bcax v8.16b, v8.16b, v21.16b, v6.16b
    bcax v6.16b, v6.16b, v16.16b, v21.16b
    bcax v21.16b, v21.16b, v18.16b, v16.16b
    ld1r {v16.2d}, [x4], #8
    eor v3.16b, v3.16b, v16.16b
    eor3 v16.16b, v3.16b, v10.16b, v7.16b
    eor3 v16.16b, v16.16b, v2.16b, v1.16b
    eor3 v18.16b, v23.16b, v25.16b, v22.16b
    eor3 v18.16b, v18.16b, v26.16b, v19.16b
    eor3 v27.16b, v13.16b, v9.16b, v11.16b
    eor3 v27.16b, v27.16b, v12.16b, v8.16b
    eor3 v28.16b, v17.16b, v14.16b, v4.16b
    eor3 v28.16b, v28.16b, v20.16b, v6.16b
    eor3 v29.16b, v24.16b, v5.16b, v15.16b
    eor3 v29.16b, v29.16b, v0.16b, v21.16b
    rax1 v30.2d, v29.2d, v18.2d
    eor v3.16b, v3.16b, v30.16b
    xar v10.2d, v10.2d, v30.2d, #28
    xar v7.2d, v7.2d, v30.2d, #61
    xar v2.2d, v2.2d, v30.2d, #23
    xar v1.2d, v1.2d, v30.2d, #46
    rax1 v30.2d, v16.2d, v27.2d
    xar v23.2d, v23.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v22.2d, v22.2d, v30.2d, #54
    xar v26.2d, v26.2d, v30.2d, #19
    xar v19.2d, v19.2d, v30.2d, #62
    rax1 v30.2d, v18.2d, v28.2d
    xar v13.2d, v13.2d, v30.2d, #2
    xar v9.2d, v9.2d, v30.2d, #58
    xar v11.2d, v11.2d, v30.2d, #21
    xar v12.2d, v12.2d, v30.2d, #49
    xar v8.2d, v8.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v17.2d, v17.2d, v30.2d, #36
    xar v14.2d, v14.2d, v30.2d, #9
    xar v4.2d, v4.2d, v30.2d, #39
    xar v20.2d, v20.2d, v30.2d, #43
    xar v6.2d, v6.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v16.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v5.2d, v5.2d, v30.2d, #44
    xar v15.2d, v15.2d, v30.2d, #25
    xar v0.2d, v0.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v16.16b, v3.16b, v11.16b, v25.16b
    bcax v18.16b, v25.16b, v20.16b, v11.16b
    bcax v11.16b, v11.16b, v21.16b, v20.16b
    bcax v20.16b, v20.16b, v3.16b, v21.16b
    bcax v21.16b, v21.16b, v25.16b, v3.16b
    bcax v3.16b, v17.16b, v7.16b, v5.16b
    bcax v25.16b, v5.16b, v26.16b, v7.16b
    bcax v7.16b, v7.16b, v8.16b, v26.16b
    bcax v26.16b, v26.16b, v17.16b, v8.16b
    bcax v8.16b, v8.16b, v5.16b, v17.16b
    bcax v5.16b, v23.16b, v4.16b, v9.16b
    bcax v17.16b, v9.16b, v0.16b, v4.16b
    bcax v4.16b, v4.16b, v1.16b, v0.16b
    bcax v0.16b, v0.16b, v23.16b, v1.16b
    bcax v1.16b, v1.16b, v9.16b, v23.16b
    bcax v9.16b, v24.16b, v22.16b, v10.16b
    bcax v23.16b, v10.16b, v12.16b, v22.16b
    bcax v22.16b, v22.16b, v6.16b, v12.16b
    bcax v12.16b, v12.16b, v24.16b, v6.16b
    bcax v6.16b, v6.16b, v10.16b, v24.16b
    bcax v10.16b, v13.16b, v15.16b, v14.16b
    bcax v24.16b, v14.16b, v2.16b, v15.16b
    bcax v15.16b, v15.16b, v19.16b, v2.16b
    bcax v2.16b, v2.16b, v13.16b, v19.16b
    bcax v19.16b, v19.16b, v14.16b, v13.16b
    ld1r {v13.2d}, [x4], #8
    eor v16.16b, v16.16b, v13.16b
    eor3 v13.16b, v16.16b, v3.16b, v5.16b
    eor3 v13.16b, v13.16b, v9.16b, v10.16b
    eor3 v14.16b, v18.16b, v25.16b, v17.16b
    eor3 v14.16b, v14.16b, v23.16b, v24.16b
    eor3 v27.16b, v11.16b, v7.16b, v4.16b
    eor3 v27.16b, v27.16b, v22.16b, v15.16b
    eor3 v28.16b, v20.16b, v26.16b, v0.16b
    eor3 v28.16b, v28.16b, v12.16b, v2.16b
    eor3 v29.16b, v21.16b, v8.16b, v1.16b
    eor3 v29.16b, v29.16b, v6.16b, v19.16b
    rax1 v30.2d, v29.2d, v14.2d
    eor v16.16b, v16.16b, v30.16b
    xar v3.2d, v3.2d, v30.2d, #28
    xar v5.2d, v5.2d, v30.2d, #61
    xar v9.2d, v9.2d, v30.2d, #23
    xar v10.2d, v10.2d, v30.2d, #46
    rax1 v30.2d, v13.2d, v27.2d
    xar v18.2d, v18.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v17.2d, v17.2d, v30.2d, #54
    xar v23.2d, v23.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v14.2d, v28.2d
    xar v11.2d, v11.2d, v30.2d, #2
    xar v7.2d, v7.2d, v30.2d, #58
    xar v4.2d, v4.2d, v30.2d, #21
    xar v22.2d, v22.2d, v30.2d, #49
    xar v15.2d, v15.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v20.2d, v20.2d, v30.2d, #36
    xar v26.2d, v26.2d, v30.2d, #9
    xar v0.2d, v0.2d, v30.2d, #39
    xar v12.2d, v12.2d, v30.2d, #43
    xar v2.2d, v2.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v13.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v8.2d, v8.2d, v30.2d, #44
    xar v1.2d, v1.2d, v30.2d, #25
    xar v6.2d, v6.2d, v30.2d, #56
    xar v19.2d, v19.2d, v30.2d, #50
    bcax v13.16b, v16.16b, v4.16b, v25.16b
    bcax v14.16b, v25.16b, v12.16b, v4.16b
    bcax v4.16b, v4.16b, v19.16b, v12.16b
    bcax v12.16b, v12.16b, v16.16b, v19.16b
    bcax v19.16b, v19.16b, v25.16b, v16.16b
    bcax v16.16b, v20.16b, v5.16b, v8.16b
    bcax v25.16b, v8.16b, v23.16b, v5.16b
    bcax v5.16b, v5.16b, v15.16b, v23.16b
    bcax v23.16b, v23.16b, v20.16b, v15.16b
    bcax v15.16b, v15.16b, v8.16b, v20.16b
    bcax v8.16b, v18.16b, v0.16b, v7.16b
    bcax v20.16b, v7.16b, v6.16b, v0.16b
    bcax v0.16b, v0.16b, v10.16b, v6.16b
    bcax v6.16b, v6.16b, v18.16b, v10.16b
    bcax v10.16b, v10.16b, v7.16b, v18.16b
    bcax v7.16b, v21.16b, v17.16b, v3.16b
    bcax v18.16b, v3.16b, v22.16b, v17.16b
    bcax v17.16b, v17.16b, v2.16b, v22.16b
    bcax v22.16b, v22.16b, v21.16b, v2.16b
    bcax v2.16b, v2.16b, v3.16b, v21.16b
    bcax v3.16b, v11.16b, v1.16b, v26.16b
    bcax v21.16b, v26.16b, v9.16b, v1.16b
    bcax v1.16b, v1.16b, v24.16b, v9.16b
    bcax v9.16b, v9.16b, v11.16b, v24.16b
    bcax v24.16b, v24.16b, v26.16b, v11.16b
    ld1r {v11.2d}, [x4], #8
    eor v13.16b, v13.16b, v11.16b
    eor3 v11.16b, v13.16b, v16.16b, v8.16b
    eor3 v11.16b, v11.16b, v7.16b, v3.16b
    eor3 v26.16b, v14.16b, v25.16b, v20.16b
    eor3 v26.16b, v26.16b, v18.16b, v21.16b
    eor3 v27.16b, v4.16b, v5.16b, v0.16b
    eor3 v27.16b, v27.16b, v17.16b, v1.16b
    eor3 v28.16b, v12.16b, v23.16b, v6.16b
    eor3 v28.16b, v28.16b, v22.16b, v9.16b
    eor3 v29.16b, v19.16b, v15.16b, v10.16b
    eor3 v29.16b, v29.16b, v2.16b, v24.16b
    rax1 v30.2d, v29.2d, v26.2d
    eor v13.16b, v13.16b, v30.16b
    xar v16.2d, v16.2d, v30.2d, #28
    xar v8.2d, v8.2d, v30.2d, #61
    xar v7.2d, v7.2d, v30.2d, #23
    xar v3.2d, v3.2d, v30.2d, #46
    rax1 v30.2d, v11.2d, v27.2d
    xar v14.2d, v14.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v20.2d, v20.2d, v30.2d, #54
    xar v18.2d, v18.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v26.2d, v28.2d
    xar v4.2d, v4.2d, v30.2d, #2
    xar v5.2d, v5.2d, v30.2d, #58
    xar v0.2d, v0.2d, v30.2d, #21
    xar v17.2d, v17.2d, v30.2d, #49
    xar v1.2d, v1.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v12.2d, v12.2d, v30.2d, #36
    xar v23.2d, v23.2d, v30.2d, #9
    xar v6.2d, v6.2d, v30.2d, #39
    xar v22.2d, v22.2d, v30.2d, #43
    xar v9.2d, v9.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v11.2d
    xar v19.2d, v19.2d, v30.2d, #37
    xar v15.2d, v15.2d, v30.2d, #44
    xar v10.2d, v10.2d, v30.2d, #25
    xar v2.2d, v2.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v11.16b, v13.16b, v0.16b, v25.16b
    bcax v26.16b, v25.16b, v22.16b, v0.16b
    bcax v0.16b, v0.16b, v24.16b, v22.16b
    bcax v22.16b, v22.16b, v13.16b, v24.16b
    bcax v24.16b, v24.16b, v25.16b, v13.16b
    bcax v13.16b, v12.16b, v8.16b, v15.16b
    bcax v25.16b, v15.16b, v18.16b, v8.16b
    bcax v8.16b, v8.16b, v1.16b, v18.16b
    bcax v18.16b, v18.16b, v12.16b, v1.16b
    bcax v1.16b, v1.16b, v15.16b, v12.16b
    bcax v12.16b, v14.16b, v6.16b, v5.16b
    bcax v15.16b, v5.16b, v2.16b, v6.16b
    bcax v6.16b, v6.16b, v3.16b, v2.16b
    bcax v2.16b, v2.16b, v14.16b, v3.16b
    bcax v3.16b, v3.16b, v5.16b, v14.16b
    bcax v5.16b, v19.16b, v20.16b, v16.16b
    bcax v14.16b, v16.16b, v17.16b, v20.16b
    bcax v20.16b, v20.16b, v9.16b, v17.16b
    bcax v17.16b, v17.16b, v19.16b, v9.16b
    bcax v9.16b, v9.16b, v16.16b, v19.16b
    bcax v16.16b, v4.16b, v10.16b, v23.16b
    bcax v19.16b, v23.16b, v7.16b, v10.16b
    bcax v10.16b, v10.16b, v21.16b, v7.16b
    bcax v7.16b, v7.16b, v4.16b, v21.16b
    bcax v21.16b, v21.16b, v23.16b, v4.16b
    ld1r {v4.2d}, [x4], #8
    eor v11.16b, v11.16b, v4.16b
    eor3 v4.16b, v11.16b, v13.16b, v12.16b
    eor3 v4.16b, v4.16b, v5.16b, v16.16b
    eor3 v23.16b, v26.16b, v25.16b, v15.16b
    eor3 v23.16b, v23.16b, v14.16b, v19.16b
    eor3 v27.16b, v0.16b, v8.16b, v6.16b
    eor3 v27.16b, v27.16b, v20.16b, v10.16b
    eor3 v28.16b, v22.16b, v18.16b, v2.16b
    eor3 v28.16b, v28.16b, v17.16b, v7.16b
    eor3 v29.16b, v24.16b, v1.16b, v3.16b
    eor3 v29.16b, v29.16b, v9.16b, v21.16b
    rax1 v30.2d, v29.2d, v23.2d
    eor v11.16b, v11.16b, v30.16b
    xar v13.2d, v13.2d, v30.2d, #28
    xar v12.2d, v12.2d, v30.2d, #61
    xar v5.2d, v5.2d, v30.2d, #23
    xar v16.2d, v16.2d, v30.2d, #46
    rax1 v30.2d, v4.2d, v27.2d
    xar v26.2d, v26.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v15.2d, v15.2d, v30.2d, #54
    xar v14.2d, v14.2d, v30.2d, #19
    xar v19.2d, v19.2d, v30.2d, #62
    rax1 v30.2d, v23.2d, v28.2d
    xar v0.2d, v0.2d, v30.2d, #2
    xar v8.2d, v8.2d, v30.2d, #58
    xar v6.2d, v6.2d, v30.2d, #21
    xar v20.2d, v20.2d, v30.2d, #49
    xar v10.2d, v10.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v22.2d, v22.2d, v30.2d, #36
    xar v18.2d, v18.2d, v30.2d, #9
    xar v2.2d, v2.2d, v30.2d, #39
    xar v17.2d, v17.2d, v30.2d, #43
    xar v7.2d, v7.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v4.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v1.2d, v1.2d, v30.2d, #44
    xar v3.2d, v3.2d, v30.2d, #25
    xar v9.2d, v9.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v4.16b, v11.16b, v6.16b, v25.16b
    bcax v23.16b, v25.16b, v17.16b, v6.16b
    bcax v6.16b, v6.16b, v21.16b, v17.16b
    bcax v17.16b, v17.16b, v11.16b, v21.16b
    bcax v21.16b, v21.16b, v25.16b, v11.16b
    bcax v11.16b, v22.16b, v12.16b, v1.16b
    bcax v25.16b, v1.16b, v14.16b, v12.16b
    bcax v12.16b, v12.16b, v10.16b, v14.16b
    bcax v14.16b, v14.16b, v22.16b, v10.16b
    bcax v10.16b, v10.16b, v1.16b, v22.16b
    bcax v1.16b, v26.16b, v2.16b, v8.16b
    bcax v22.16b, v8.16b, v9.16b, v2.16b
    bcax v2.16b, v2.16b, v16.16b, v9.16b
    bcax v9.16b, v9.16b, v26.16b, v16.16b
    bcax v16.16b, v16.16b, v8.16b, v26.16b
    bcax v8.16b, v24.16b, v15.16b, v13.16b
    bcax v26.16b, v13.16b, v20.16b, v15.16b
    bcax v15.16b, v15.16b, v7.16b, v20.16b
    bcax v20.16b, v20.16b, v24.16b, v7.16b
    bcax v7.16b, v7.16b, v13.16b, v24.16b
    bcax v13.16b, v0.16b, v3.16b, v18.16b
    bcax v24.16b, v18.16b, v5.16b, v3.16b
    bcax v3.16b, v3.16b, v19.16b, v5.16b
    bcax v5.16b, v5.16b, v0.16b, v19.16b
    bcax v19.16b, v19.16b, v18.16b, v0.16b
    ld1r {v0.2d}, [x4], #8
    eor v4.16b, v4.16b, v0.16b
    eor3 v0.16b, v4.16b, v11.16b, v1.16b
    eor3 v0.16b, v0.16b, v8.16b, v13.16b
    eor3 v18.16b, v23.16b, v25.16b, v22.16b
    eor3 v18.16b, v18.16b, v26.16b, v24.16b
    eor3 v27.16b, v6.16b, v12.16b, v2.16b
    eor3 v27.16b, v27.16b, v15.16b, v3.16b
    eor3 v28.16b, v17.16b, v14.16b, v9.16b
    eor3 v28.16b, v28.16b, v20.16b, v5.16b
    eor3 v29.16b, v21.16b, v10.16b, v16.16b
    eor3 v29.16b, v29.16b, v7.16b, v19.16b
    rax1 v30.2d, v29.2d, v18.2d
    eor v4.16b, v4.16b, v30.16b
    xar v11.2d, v11.2d, v30.2d, #28
    xar v1.2d, v1.2d, v30.2d, #61
    xar v8.2d, v8.2d, v30.2d, #23
    xar v13.2d, v13.2d, v30.2d, #46
    rax1 v30.2d, v0.2d, v27.2d
    xar v23.2d, v23.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v22.2d, v22.2d, v30.2d, #54
    xar v26.2d, v26.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v18.2d, v28.2d
    xar v6.2d, v6.2d, v30.2d, #2
    xar v12.2d, v12.2d, v30.2d, #58
    xar v2.2d, v2.2d, v30.2d, #21
    xar v15.2d, v15.2d, v30.2d, #49
    xar v3.2d, v3.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v17.2d, v17.2d, v30.2d, #36
    xar v14.2d, v14.2d, v30.2d, #9
    xar v9.2d, v9.2d, v30.2d, #39
    xar v20.2d, v20.2d, v30.2d, #43
    xar v5.2d, v5.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v0.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v10.2d, v10.2d, v30.2d, #44
    xar v16.2d, v16.2d, v30.2d, #25
    xar v7.2d, v7.2d, v30.2d, #56
    xar v19.2d, v19.2d, v30.2d, #50
    bcax v0.16b, v4.16b, v2.16b, v25.16b
    bcax v18.16b, v25.16b, v20.16b, v2.16b
    bcax v2.16b, v2.16b, v19.16b, v20.16b
    bcax v20.16b, v20.16b, v4.16b, v19.16b
    bcax v19.16b, v19.16b, v25.16b, v4.16b
    bcax v4.16b, v17.16b, v1.16b, v10.16b
    bcax v25.16b, v10.16b, v26.16b, v1.16b
    bcax v1.16b, v1.16b, v3.16b, v26.16b
    bcax v26.16b, v26.16b, v17.16b, v3.16b
    bcax v3.16b, v3.16b, v10.16b, v17.16b
    bcax v10.16b, v23.16b, v9.16b, v12.16b
    bcax v17.16b, v12.16b, v7.16b, v9.16b
    bcax v9.16b, v9.16b, v13.16b, v7.16b
    bcax v7.16b, v7.16b, v23.16b, v13.16b
    bcax v13.16b, v13.16b, v12.16b, v23.16b
    bcax v12.16b, v21.16b, v22.16b, v11.16b
    bcax v23.16b, v11.16b, v15.16b, v22.16b
    bcax v22.16b, v22.16b, v5.16b, v15.16b
    bcax v15.16b, v15.16b, v21.16b, v5.16b
    bcax v5.16b, v5.16b, v11.16b, v21.16b
    bcax v11.16b, v6.16b, v16.16b, v14.16b
    bcax v21.16b, v14.16b, v8.16b, v16.16b
    bcax v16.16b, v16.16b, v24.16b, v8.16b
    bcax v8.16b, v8.16b, v6.16b, v24.16b
    bcax v24.16b, v24.16b, v14.16b, v6.16b
    ld1r {v6.2d}, [x4], #8
    eor v0.16b, v0.16b, v6.16b
    eor3 v6.16b, v0.16b, v4.16b, v10.16b
    eor3 v6.16b, v6.16b, v12.16b, v11.16b
    eor3 v14.16b, v18.16b, v25.16b, v17.16b
    eor3 v14.16b, v14.16b, v23.16b, v21.16b
    eor3 v27.16b, v2.16b, v1.16b, v9.16b
    eor3 v27.16b, v27.16b, v22.16b, v16.16b
    eor3 v28.16b, v20.16b, v26.16b, v7.16b
    eor3 v28.16b, v28.16b, v15.16b, v8.16b
    eor3 v29.16b, v19.16b, v3.16b, v13.16b
    eor3 v29.16b, v29.16b, v5.16b, v24.16b
    rax1 v30.2d, v29.2d, v14.2d
    eor v0.16b, v0.16b, v30.16b
    xar v4.2d, v4.2d, v30.2d, #28
    xar v10.2d, v10.2d, v30.2d, #61
    xar v12.2d, v12.2d, v30.2d, #23
    xar v11.2d, v11.2d, v30.2d, #46
    rax1 v30.2d, v6.2d, v27.2d
    xar v18.2d, v18.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v17.2d, v17.2d, v30.2d, #54
    xar v23.2d, v23.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v14.2d, v28.2d
    xar v2.2d, v2.2d, v30.2d, #2
    xar v1.2d, v1.2d, v30.2d, #58
    xar v9.2d, v9.2d, v30.2d, #21
    xar v22.2d, v22.2d, v30.2d, #49
    xar v16.2d, v16.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v20.2d, v20.2d, v30.2d, #36
    xar v26.2d, v26.2d, v30.2d, #9
    xar v7.2d, v7.2d, v30.2d, #39
    xar v15.2d, v15.2d, v30.2d, #43
    xar v8.2d, v8.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v6.2d
    xar v19.2d, v19.2d, v30.2d, #37
    xar v3.2d, v3.2d, v30.2d, #44
    xar v13.2d, v13.2d, v30.2d, #25
    xar v5.2d, v5.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v6.16b, v0.16b, v9.16b, v25.16b
    bcax v14.16b, v25.16b, v15.16b, v9.16b
    bcax v9.16b, v9.16b, v24.16b, v15.16b
    bcax v15.16b, v15.16b, v0.16b, v24.16b
    bcax v24.16b, v24.16b, v25.16b, v0.16b
    bcax v0.16b, v20.16b, v10.16b, v3.16b
    bcax v25.16b, v3.16b, v23.16b, v10.16b
    bcax v10.16b, v10.16b, v16.16b, v23.16b
    bcax v23.16b, v23.16b, v20.16b, v16.16b
    bcax v16.16b, v16.16b, v3.16b, v20.16b
    bcax v3.16b, v18.16b, v7.16b, v1.16b
    bcax v20.16b, v1.16b, v5.16b, v7.16b
    bcax v7.16b, v7.16b, v11.16b, v5.16b
    bcax v5.16b, v5.16b, v18.16b, v11.16b
    bcax v11.16b, v11.16b, v1.16b, v18.16b
    bcax v1.16b, v19.16b, v17.16b, v4.16b
    bcax v18.16b, v4.16b, v22.16b, v17.16b
    bcax v17.16b, v17.16b, v8.16b, v22.16b
    bcax v22.16b, v22.16b, v19.16b, v8.16b
    bcax v8.16b, v8.16b, v4.16b, v19.16b
    bcax v4.16b, v2.16b, v13.16b, v26.16b
    bcax v19.16b, v26.16b, v12.16b, v13.16b
    bcax v13.16b, v13.16b, v21.16b, v12.16b
    bcax v12.16b, v12.16b, v2.16b, v21.16b
    bcax v21.16b, v21.16b, v26.16b, v2.16b
    ld1r {v2.2d}, [x4], #8
    eor v6.16b, v6.16b, v2.16b
    eor3 v2.16b, v6.16b, v0.16b, v3.16b
    eor3 v2.16b, v2.16b, v1.16b, v4.16b
    eor3 v26.16b, v14.16b, v25.16b, v20.16b
    eor3 v26.16b, v26.16b, v18.16b, v19.16b
    eor3 v27.16b, v9.16b, v10.16b, v7.16b
    eor3 v27.16b, v27.16b, v17.16b, v13.16b
    eor3 v28.16b, v15.16b, v23.16b, v5.16b
    eor3 v28.16b, v28.16b, v22.16b, v12.16b
    eor3 v29.16b, v24.16b, v16.16b, v11.16b
    eor3 v29.16b, v29.16b, v8.16b, v21.16b
    rax1 v30.2d, v29.2d, v26.2d
    eor v6.16b, v6.16b, v30.16b
    xar v0.2d, v0.2d, v30.2d, #28
    xar v3.2d, v3.2d, v30.2d, #61
    xar v1.2d, v1.2d, v30.2d, #23
    xar v4.2d, v4.2d, v30.2d, #46
    rax1 v30.2d, v2.2d, v27.2d
    xar v14.2d, v14.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v20.2d, v20.2d, v30.2d, #54
    xar v18.2d, v18.2d, v30.2d, #19
    xar v19.2d, v19.2d, v30.2d, #62
    rax1 v30.2d, v26.2d, v28.2d
    xar v9.2d, v9.2d, v30.2d, #2
    xar v10.2d, v10.2d, v30.2d, #58
    xar v7.2d, v7.2d, v30.2d, #21
    xar v17.2d, v17.2d, v30.2d, #49
    xar v13.2d, v13.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v15.2d, v15.2d, v30.2d, #36
    xar v23.2d, v23.2d, v30.2d, #9
    xar v5.2d, v5.2d, v30.2d, #39
    xar v22.2d, v22.2d, v30.2d, #43
    xar v12.2d, v12.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v2.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v16.2d, v16.2d, v30.2d, #44
    xar v11.2d, v11.2d, v30.2d, #25
    xar v8.2d, v8.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v2.16b, v6.16b, v7.16b, v25.16b
    bcax v26.16b, v25.16b, v22.16b, v7.16b
    bcax v7.16b, v7.16b, v21.16b, v22.16b
    bcax v22.16b, v22.16b, v6.16b, v21.16b
    bcax v21.16b, v21.16b, v25.16b, v6.16b
    bcax v6.16b, v15.16b, v3.16b, v16.16b
    bcax v25.16b, v16.16b, v18.16b, v3.16b
    bcax v3.16b, v3.16b, v13.16b, v18.16b
    bcax v18.16b, v18.16b, v15.16b, v13.16b
    bcax v13.16b, v13.16b, v16.16b, v15.16b
    bcax v15.16b, v14.16b, v5.16b, v10.16b
    bcax v16.16b, v10.16b, v8.16b, v5.16b
    bcax v5.16b, v5.16b, v4.16b, v8.16b
    bcax v8.16b, v8.16b, v14.16b, v4.16b
    bcax v4.16b, v4.16b, v10.16b, v14.16b
    bcax v10.16b, v24.16b, v20.16b, v0.16b
    bcax v14.16b, v0.16b, v17.16b, v20.16b
    bcax v20.16b, v20.16b, v12.16b, v17.16b
    bcax v17.16b, v17.16b, v24.16b, v12.16b
    bcax v12.16b, v12.16b, v0.16b, v24.16b
    bcax v0.16b, v9.16b, v11.16b, v23.16b
    bcax v24.16b, v23.16b, v1.16b, v11.16b
    bcax v11.16b, v11.16b, v19.16b, v1.16b
    bcax v1.16b, v1.16b, v9.16b, v19.16b
    bcax v19.16b, v19.16b, v23.16b, v9.16b
    ld1r {v9.2d}, [x4], #8
    eor v2.16b, v2.16b, v9.16b
    eor3 v9.16b, v2.16b, v6.16b, v15.16b
    eor3 v9.16b, v9.16b, v10.16b, v0.16b
    eor3 v23.16b, v26.16b, v25.16b, v16.16b
    eor3 v23.16b, v23.16b, v14.16b, v24.16b
    eor3 v27.16b, v7.16b, v3.16b, v5.16b
    eor3 v27.16b, v27.16b, v20.16b, v11.16b
    eor3 v28.16b, v22.16b, v18.16b, v8.16b
    eor3 v28.16b, v28.16b, v17.16b, v1.16b
    eor3 v29.16b, v21.16b, v13.16b, v4.16b
    eor3 v29.16b, v29.16b, v12.16b, v19.16b
    rax1 v30.2d, v29.2d, v23.2d
    eor v2.16b, v2.16b, v30.16b
    xar v6.2d, v6.2d, v30.2d, #28
    xar v15.2d, v15.2d, v30.2d, #61
    xar v10.2d, v10.2d, v30.2d, #23
    xar v0.2d, v0.2d, v30.2d, #46
    rax1 v30.2d, v9.2d, v27.2d
    xar v26.2d, v26.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v16.2d, v16.2d, v30.2d, #54
    xar v14.2d, v14.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v23.2d, v28.2d
    xar v7.2d, v7.2d, v30.2d, #2
    xar v3.2d, v3.2d, v30.2d, #58
    xar v5.2d, v5.2d, v30.2d, #21
    xar v20.2d, v20.2d, v30.2d, #49
    xar v11.2d, v11.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v22.2d, v22.2d, v30.2d, #36
    xar v18.2d, v18.2d, v30.2d, #9
    xar v8.2d, v8.2d, v30.2d, #39
    xar v17.2d, v17.2d, v30.2d, #43
    xar v1.2d, v1.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v9.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v13.2d, v13.2d, v30.2d, #44
    xar v4.2d, v4.2d, v30.2d, #25
    xar v12.2d, v12.2d, v30.2d, #56
    xar v19.2d, v19.2d, v30.2d, #50
    bcax v9.16b, v2.16b, v5.16b, v25.16b
    bcax v23.16b, v25.16b, v17.16b, v5.16b
    bcax v5.16b, v5.16b, v19.16b, v17.16b
    bcax v17.16b, v17.16b, v2.16b, v19.16b
    bcax v19.16b, v19.16b, v25.16b, v2.16b
    bcax v2.16b, v22.16b, v15.16b, v13.16b
    bcax v25.16b, v13.16b, v14.16b, v15.16b
    bcax v15.16b, v15.16b, v11.16b, v14.16b
    bcax v14.16b, v14.16b, v22.16b, v11.16b
    bcax v11.16b, v11.16b, v13.16b, v22.16b
    bcax v13.16b, v26.16b, v8.16b, v3.16b
    bcax v22.16b, v3.16b, v12.16b, v8.16b
    bcax v8.16b, v8.16b, v0.16b, v12.16b
    bcax v12.16b, v12.16b, v26.16b, v0.16b
    bcax v0.16b, v0.16b, v3.16b, v26.16b
    bcax v3.16b, v21.16b, v16.16b, v6.16b
    bcax v26.16b, v6.16b, v20.16b, v16.16b
    bcax v16.16b, v16.16b, v1.16b, v20.16b
    bcax v20.16b, v20.16b, v21.16b, v1.16b
    bcax v1.16b, v1.16b, v6.16b, v21.16b
    bcax v6.16b, v7.16b, v4.16b, v18.16b
    bcax v21.16b, v18.16b, v10.16b, v4.16b
    bcax v4.16b, v4.16b, v24.16b, v10.16b
    bcax v10.16b, v10.16b, v7.16b, v24.16b
    bcax v24.16b, v24.16b, v18.16b, v7.16b
    ld1r {v7.2d}, [x4], #8
    eor v9.16b, v9.16b, v7.16b
    eor3 v7.16b, v9.16b, v2.16b, v13.16b
    eor3 v7.16b, v7.16b, v3.16b, v6.16b
    eor3 v18.16b, v23.16b, v25.16b, v22.16b
    eor3 v18.16b, v18.16b, v26.16b, v21.16b
    eor3 v27.16b, v5.16b, v15.16b, v8.16b
    eor3 v27.16b, v27.16b, v16.16b, v4.16b
    eor3 v28.16b, v17.16b, v14.16b, v12.16b
    eor3 v28.16b, v28.16b, v20.16b, v10.16b
    eor3 v29.16b, v19.16b, v11.16b, v0.16b
    eor3 v29.16b, v29.16b, v1.16b, v24.16b
    rax1 v30.2d, v29.2d, v18.2d
    eor v9.16b, v9.16b, v30.16b
    xar v2.2d, v2.2d, v30.2d, #28
    xar v13.2d, v13.2d, v30.2d, #61
    xar v3.2d, v3.2d, v30.2d, #23
    xar v6.2d, v6.2d, v30.2d, #46
    rax1 v30.2d, v7.2d, v27.2d
    xar v23.2d, v23.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v22.2d, v22.2d, v30.2d, #54
    xar v26.2d, v26.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v18.2d, v28.2d
    xar v5.2d, v5.2d, v30.2d, #2
    xar v15.2d, v15.2d, v30.2d, #58
    xar v8.2d, v8.2d, v30.2d, #21
    xar v16.2d, v16.2d, v30.2d, #49
    xar v4.2d, v4.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v17.2d, v17.2d, v30.2d, #36
    xar v14.2d, v14.2d, v30.2d, #9
    xar v12.2d, v12.2d, v30.2d, #39
    xar v20.2d, v20.2d, v30.2d, #43
    xar v10.2d, v10.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v7.2d
    xar v19.2d, v19.2d, v30.2d, #37
    xar v11.2d, v11.2d, v30.2d, #44
    xar v0.2d, v0.2d, v30.2d, #25
    xar v1.2d, v1.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v7.16b, v9.16b, v8.16b, v25.16b
    bcax v18.16b, v25.16b, v20.16b, v8.16b
    bcax v8.16b, v8.16b, v24.16b, v20.16b
    bcax v20.16b, v20.16b, v9.16b, v24.16b
    bcax v24.16b, v24.16b, v25.16b, v9.16b
    bcax v9.16b, v17.16b, v13.16b, v11.16b
    bcax v25.16b, v11.16b, v26.16b, v13.16b
    bcax v13.16b, v13.16b, v4.16b, v26.16b
    bcax v26.16b, v26.16b, v17.16b, v4.16b
    bcax v4.16b, v4.16b, v11.16b, v17.16b
    bcax v11.16b, v23.16b, v12.16b, v15.16b
    bcax v17.16b, v15.16b, v1.16b, v12.16b
    bcax v12.16b, v12.16b, v6.16b, v1.16b
    bcax v1.16b, v1.16b, v23.16b, v6.16b
    bcax v6.16b, v6.16b, v15.16b, v23.16b
    bcax v15.16b, v19.16b, v22.16b, v2.16b
    bcax v23.16b, v2.16b, v16.16b, v22.16b
    bcax v22.16b, v22.16b, v10.16b, v16.16b
    bcax v16.16b, v16.16b, v19.16b, v10.16b
    bcax v10.16b, v10.16b, v2.16b, v19.16b
    bcax v2.16b, v5.16b, v0.16b, v14.16b
    bcax v19.16b, v14.16b, v3.16b, v0.16b
    bcax v0.16b, v0.16b, v21.16b, v3.16b
    bcax v3.16b, v3.16b, v5.16b, v21.16b
    bcax v21.16b, v21.16b, v14.16b, v5.16b
    ld1r {v5.2d}, [x4], #8
    eor v7.16b, v7.16b, v5.16b
    eor3 v5.16b, v7.16b, v9.16b, v11.16b
    eor3 v5.16b, v5.16b, v15.16b, v2.16b
    eor3 v14.16b, v18.16b, v25.16b, v17.16b
    eor3 v14.16b, v14.16b, v23.16b, v19.16b
    eor3 v27.16b, v8.16b, v13.16b, v12.16b
    eor3 v27.16b, v27.16b, v22.16b, v0.16b
    eor3 v28.16b, v20.16b, v26.16b, v1.16b
    eor3 v28.16b, v28.16b, v16.16b, v3.16b
    eor3 v29.16b, v24.16b, v4.16b, v6.16b
    eor3 v29.16b, v29.16b, v10.16b, v21.16b
    rax1 v30.2d, v29.2d, v14.2d
    eor v7.16b, v7.16b, v30.16b
    xar v9.2d, v9.2d, v30.2d, #28
    xar v11.2d, v11.2d, v30.2d, #61
    xar v15.2d, v15.2d, v30.2d, #23
    xar v2.2d, v2.2d, v30.2d, #46
    rax1 v30.2d, v5.2d, v27.2d
    xar v18.2d, v18.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v17.2d, v17.2d, v30.2d, #54
    xar v23.2d, v23.2d, v30.2d, #19
    xar v19.2d, v19.2d, v30.2d, #62
    rax1 v30.2d, v14.2d, v28.2d
    xar v8.2d, v8.2d, v30.2d, #2
    xar v13.2d, v13.2d, v30.2d, #58
    xar v12.2d, v12.2d, v30.2d, #21
    xar v22.2d, v22.2d, v30.2d, #49
    xar v0.2d, v0.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v20.2d, v20.2d, v30.2d, #36
    xar v26.2d, v26.2d, v30.2d, #9
    xar v1.2d, v1.2d, v30.2d, #39
    xar v16.2d, v16.2d, v30.2d, #43
    xar v3.2d, v3.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v5.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v4.2d, v4.2d, v30.2d, #44
    xar v6.2d, v6.2d, v30.2d, #25
    xar v10.2d, v10.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v5.16b, v7.16b, v12.16b, v25.16b
    bcax v14.16b, v25.16b, v16.16b, v12.16b
    bcax v12.16b, v12.16b, v21.16b, v16.16b
    bcax v16.16b, v16.16b, v7.16b, v21.16b
    bcax v21.16b, v21.16b, v25.16b, v7.16b
    bcax v7.16b, v20.16b, v11.16b, v4.16b
    bcax v25.16b, v4.16b, v23.16b, v11.16b
    bcax v11.16b, v11.16b, v0.16b, v23.16b
    bcax v23.16b, v23.16b, v20.16b, v0.16b
    bcax v0.16b, v0.16b, v4.16b, v20.16b
    bcax v4.16b, v18.16b, v1.16b, v13.16b
    bcax v20.16b, v13.16b, v10.16b, v1.16b
    bcax v1.16b, v1.16b, v2.16b, v10.16b
    bcax v10.16b, v10.16b, v18.16b, v2.16b
    bcax v2.16b, v2.16b, v13.16b, v18.16b
    bcax v13.16b, v24.16b, v17.16b, v9.16b
    bcax v18.16b, v9.16b, v22.16b, v17.16b
    bcax v17.16b, v17.16b, v3.16b, v22.16b
    bcax v22.16b, v22.16b, v24.16b, v3.16b
    bcax v3.16b, v3.16b, v9.16b, v24.16b
    bcax v9.16b, v8.16b, v6.16b, v26.16b
    bcax v24.16b, v26.16b, v15.16b, v6.16b
    bcax v6.16b, v6.16b, v19.16b, v15.16b
    bcax v15.16b, v15.16b, v8.16b, v19.16b
    bcax v19.16b, v19.16b, v26.16b, v8.16b
    ld1r {v8.2d}, [x4], #8
    eor v5.16b, v5.16b, v8.16b
    eor3 v8.16b, v5.16b, v7.16b, v4.16b
    eor3 v8.16b, v8.16b, v13.16b, v9.16b
    eor3 v26.16b, v14.16b, v25.16b, v20.16b
    eor3 v26.16b, v26.16b, v18.16b, v24.16b
    eor3 v27.16b, v12.16b, v11.16b, v1.16b
    eor3 v27.16b, v27.16b, v17.16b, v6.16b
    eor3 v28.16b, v16.16b, v23.16b, v10.16b
    eor3 v28.16b, v28.16b, v22.16b, v15.16b
    eor3 v29.16b, v21.16b, v0.16b, v2.16b
    eor3 v29.16b, v29.16b, v3.16b, v19.16b
    rax1 v30.2d, v29.2d, v26.2d
    eor v5.16b, v5.16b, v30.16b
    xar v7.2d, v7.2d, v30.2d, #28
    xar v4.2d, v4.2d, v30.2d, #61
    xar v13.2d, v13.2d, v30.2d, #23
    xar v9.2d, v9.2d, v30.2d, #46
    rax1 v30.2d, v8.2d, v27.2d
    xar v14.2d, v14.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v20.2d, v20.2d, v30.2d, #54
    xar v18.2d, v18.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v26.2d, v28.2d
    xar v12.2d, v12.2d, v30.2d, #2
    xar v11.2d, v11.2d, v30.2d, #58
    xar v1.2d, v1.2d, v30.2d, #21
    xar v17.2d, v17.2d, v30.2d, #49
    xar v6.2d, v6.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v16.2d, v16.2d, v30.2d, #36
    xar v23.2d, v23.2d, v30.2d, #9
    xar v10.2d, v10.2d, v30.2d, #39
    xar v22.2d, v22.2d, v30.2d, #43
    xar v15.2d, v15.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v8.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v0.2d, v0.2d, v30.2d, #44
    xar v2.2d, v2.2d, v30.2d, #25
    xar v3.2d, v3.2d, v30.2d, #56
    xar v19.2d, v19.2d, v30.2d, #50
    bcax v8.16b, v5.16b, v1.16b, v25.16b
    bcax v26.16b, v25.16b, v22.16b, v1.16b
    bcax v1.16b, v1.16b, v19.16b, v22.16b
    bcax v22.16b, v22.16b, v5.16b, v19.16b
    bcax v19.16b, v19.16b, v25.16b, v5.16b
    bcax v5.16b, v16.16b, v4.16b, v0.16b
    bcax v25.16b, v0.16b, v18.16b, v4.16b
    bcax v4.16b, v4.16b, v6.16b, v18.16b
    bcax v18.16b, v18.16b, v16.16b, v6.16b
    bcax v6.16b, v6.16b, v0.16b, v16.16b
    bcax v0.16b, v14.16b, v10.16b, v11.16b
    bcax v16.16b, v11.16b, v3.16b, v10.16b
    bcax v10.16b, v10.16b, v9.16b, v3.16b
    bcax v3.16b, v3.16b, v14.16b, v9.16b
    bcax v9.16b, v9.16b, v11.16b, v14.16b
    bcax v11.16b, v21.16b, v20.16b, v7.16b
    bcax v14.16b, v7.16b, v17.16b, v20.16b
    bcax v20.16b, v20.16b, v15.16b, v17.16b
    bcax v17.16b, v17.16b, v21.16b, v15.16b
    bcax v15.16b, v15.16b, v7.16b, v21.16b
    bcax v7.16b, v12.16b, v2.16b, v23.16b
    bcax v21.16b, v23.16b, v13.16b, v2.16b
    bcax v2.16b, v2.16b, v24.16b, v13.16b
    bcax v13.16b, v13.16b, v12.16b, v24.16b
    bcax v24.16b, v24.16b, v23.16b, v12.16b
    ld1r {v12.2d}, [x4], #8
    eor v8.16b, v8.16b, v12.16b
    eor3 v12.16b, v8.16b, v5.16b, v0.16b
    eor3 v12.16b, v12.16b, v11.16b, v7.16b
    eor3 v23.16b, v26.16b, v25.16b, v16.16b
    eor3 v23.16b, v23.16b, v14.16b, v21.16b
    eor3 v27.16b, v1.16b, v4.16b, v10.16b
    eor3 v27.16b, v27.16b, v20.16b, v2.16b
    eor3 v28.16b, v22.16b, v18.16b, v3.16b
    eor3 v28.16b, v28.16b, v17.16b, v13.16b
    eor3 v29.16b, v19.16b, v6.16b, v9.16b
    eor3 v29.16b, v29.16b, v15.16b, v24.16b
    rax1 v30.2d, v29.2d, v23.2d
    eor v8.16b, v8.16b, v30.16b
    xar v5.2d, v5.2d, v30.2d, #28
    xar v0.2d, v0.2d, v30.2d, #61
    xar v11.2d, v11.2d, v30.2d, #23
    xar v7.2d, v7.2d, v30.2d, #46
    rax1 v30.2d, v12.2d, v27.2d
    xar v26.2d, v26.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v16.2d, v16.2d, v30.2d, #54
    xar v14.2d, v14.2d, v30.2d, #19
    xar v21.2d, v21.2d, v30.2d, #62
    rax1 v30.2d, v23.2d, v28.2d
    xar v1.2d, v1.2d, v30.2d, #2
    xar v4.2d, v4.2d, v30.2d, #58
    xar v10.2d, v10.2d, v30.2d, #21
    xar v20.2d, v20.2d, v30.2d, #49
    xar v2.2d, v2.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v22.2d, v22.2d, v30.2d, #36
    xar v18.2d, v18.2d, v30.2d, #9
    xar v3.2d, v3.2d, v30.2d, #39
    xar v17.2d, v17.2d, v30.2d, #43
    xar v13.2d, v13.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v12.2d
    xar v19.2d, v19.2d, v30.2d, #37
    xar v6.2d, v6.2d, v30.2d, #44
    xar v9.2d, v9.2d, v30.2d, #25
    xar v15.2d, v15.2d, v30.2d, #56
    xar v24.2d, v24.2d, v30.2d, #50
    bcax v12.16b, v8.16b, v10.16b, v25.16b
    bcax v23.16b, v25.16b, v17.16b, v10.16b
    bcax v10.16b, v10.16b, v24.16b, v17.16b
    bcax v17.16b, v17.16b, v8.16b, v24.16b
    bcax v24.16b, v24.16b, v25.16b, v8.16b
    bcax v8.16b, v22.16b, v0.16b, v6.16b
    bcax v25.16b, v6.16b, v14.16b, v0.16b
    bcax v0.16b, v0.16b, v2.16b, v14.16b
    bcax v14.16b, v14.16b, v22.16b, v2.16b
    bcax v2.16b, v2.16b, v6.16b, v22.16b
    bcax v6.16b, v26.16b, v3.16b, v4.16b
    bcax v22.16b, v4.16b, v15.16b, v3.16b
    bcax v3.16b, v3.16b, v7.16b, v15.16b
    bcax v15.16b, v15.16b, v26.16b, v7.16b
    bcax v7.16b, v7.16b, v4.16b, v26.16b
    bcax v4.16b, v19.16b, v16.16b, v5.16b
    bcax v26.16b, v5.16b, v20.16b, v16.16b
    bcax v16.16b, v16.16b, v13.16b, v20.16b
    bcax v20.16b, v20.16b, v19.16b, v13.16b
    bcax v13.16b, v13.16b, v5.16b, v19.16b
    bcax v5.16b, v1.16b, v9.16b, v18.16b
    bcax v19.16b, v18.16b, v11.16b, v9.16b
    bcax v9.16b, v9.16b, v21.16b, v11.16b
    bcax v11.16b, v11.16b, v1.16b, v21.16b
    bcax v21.16b, v21.16b, v18.16b, v1.16b
    ld1r {v1.2d}, [x4], #8
    eor v12.16b, v12.16b, v1.16b
    eor3 v1.16b, v12.16b, v8.16b, v6.16b
    eor3 v1.16b, v1.16b, v4.16b, v5.16b
    eor3 v18.16b, v23.16b, v25.16b, v22.16b
    eor3 v18.16b, v18.16b, v26.16b, v19.16b
    eor3 v27.16b, v10.16b, v0.16b, v3.16b
    eor3 v27.16b, v27.16b, v16.16b, v9.16b
    eor3 v28.16b, v17.16b, v14.16b, v15.16b
    eor3 v28.16b, v28.16b, v20.16b, v11.16b
    eor3 v29.16b, v24.16b, v2.16b, v7.16b
    eor3 v29.16b, v29.16b, v13.16b, v21.16b
    rax1 v30.2d, v29.2d, v18.2d
    eor v12.16b, v12.16b, v30.16b
    xar v8.2d, v8.2d, v30.2d, #28
    xar v6.2d, v6.2d, v30.2d, #61
    xar v4.2d, v4.2d, v30.2d, #23
    xar v5.2d, v5.2d, v30.2d, #46
    rax1 v30.2d, v1.2d, v27.2d
    xar v23.2d, v23.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v22.2d, v22.2d, v30.2d, #54
    xar v26.2d, v26.2d, v30.2d, #19
    xar v19.2d, v19.2d, v30.2d, #62
    rax1 v30.2d, v18.2d, v28.2d
    xar v10.2d, v10.2d, v30.2d, #2
    xar v0.2d, v0.2d, v30.2d, #58
    xar v3.2d, v3.2d, v30.2d, #21
    xar v16.2d, v16.2d, v30.2d, #49
    xar v9.2d, v9.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v17.2d, v17.2d, v30.2d, #36
    xar v14.2d, v14.2d, v30.2d, #9
    xar v15.2d, v15.2d, v30.2d, #39
    xar v20.2d, v20.2d, v30.2d, #43
    xar v11.2d, v11.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v1.2d
    xar v24.2d, v24.2d, v30.2d, #37
    xar v2.2d, v2.2d, v30.2d, #44
    xar v7.2d, v7.2d, v30.2d, #25
    xar v13.2d, v13.2d, v30.2d, #56
    xar v21.2d, v21.2d, v30.2d, #50
    bcax v1.16b, v12.16b, v3.16b, v25.16b
    bcax v18.16b, v25.16b, v20.16b, v3.16b
    bcax v3.16b, v3.16b, v21.16b, v20.16b
    bcax v20.16b, v20.16b, v12.16b, v21.16b
    bcax v21.16b, v21.16b, v25.16b, v12.16b
    bcax v12.16b, v17.16b, v6.16b, v2.16b
    bcax v25.16b, v2.16b, v26.16b, v6.16b
    bcax v6.16b, v6.16b, v9.16b, v26.16b
    bcax v26.16b, v26.16b, v17.16b, v9.16b
    bcax v9.16b, v9.16b, v2.16b, v17.16b
    bcax v2.16b, v23.16b, v15.16b, v0.16b
    bcax v17.16b, v0.16b, v13.16b, v15.16b
    bcax v15.16b, v15.16b, v5.16b, v13.16b
    bcax v13.16b, v13.16b, v23.16b, v5.16b
    bcax v5.16b, v5.16b, v0.16b, v23.16b
    bcax v0.16b, v24.16b, v22.16b, v8.16b
    bcax v23.16b, v8.16b, v16.16b, v22.16b
    bcax v22.16b, v22.16b, v11.16b, v16.16b
    bcax v16.16b, v16.16b, v24.16b, v11.16b
    bcax v11.16b, v11.16b, v8.16b, v24.16b
    bcax v8.16b, v10.16b, v7.16b, v14.16b
    bcax v24.16b, v14.16b, v4.16b, v7.16b
    bcax v7.16b, v7.16b, v19.16b, v4.16b
    bcax v4.16b, v4.16b, v10.16b, v19.16b
    bcax v19.16b, v19.16b, v14.16b, v10.16b
    ld1r {v10.2d}, [x4], #8
    eor v1.16b, v1.16b, v10.16b
    eor3 v10.16b, v1.16b, v12.16b, v2.16b
    eor3 v10.16b, v10.16b, v0.16b, v8.16b
    eor3 v14.16b, v18.16b, v25.16b, v17.16b
    eor3 v14.16b, v14.16b, v23.16b, v24.16b
    eor3 v27.16b, v3.16b, v6.16b, v15.16b
    eor3 v27.16b, v27.16b, v22.16b, v7.16b
    eor3 v28.16b, v20.16b, v26.16b, v13.16b
    eor3 v28.16b, v28.16b, v16.16b, v4.16b
    eor3 v29.16b, v21.16b, v9.16b, v5.16b
    eor3 v29.16b, v29.16b, v11.16b, v19.16b
    rax1 v30.2d, v29.2d, v14.2d
    eor v1.16b, v1.16b, v30.16b
    xar v12.2d, v12.2d, v30.2d, #28
    xar v2.2d, v2.2d, v30.2d, #61
    xar v0.2d, v0.2d, v30.2d, #23
    xar v8.2d, v8.2d, v30.2d, #46
    rax1 v30.2d, v10.2d, v27.2d
    xar v18.2d, v18.2d, v30.2d, #63
    xar v25.2d, v25.2d, v30.2d, #20
    xar v17.2d, v17.2d, v30.2d, #54
    xar v23.2d, v23.2d, v30.2d, #19
    xar v24.2d, v24.2d, v30.2d, #62
    rax1 v30.2d, v14.2d, v28.2d
    xar v3.2d, v3.2d, v30.2d, #2
    xar v6.2d, v6.2d, v30.2d, #58
    xar v15.2d, v15.2d, v30.2d, #21
    xar v22.2d, v22.2d, v30.2d, #49
    xar v7.2d, v7.2d, v30.2d, #3
    rax1 v30.2d, v27.2d, v29.2d
    xar v20.2d, v20.2d, v30.2d, #36
    xar v26.2d, v26.2d, v30.2d, #9
    xar v13.2d, v13.2d, v30.2d, #39
    xar v16.2d, v16.2d, v30.2d, #43
    xar v4.2d, v4.2d, v30.2d, #8
    rax1 v30.2d, v28.2d, v10.2d
    xar v21.2d, v21.2d, v30.2d, #37
    xar v9.2d, v9.2d, v30.2d, #44
    xar v5.2d, v5.2d, v30.2d, #25
    xar v11.2d, v11.2d, v30.2d, #56
    xar v19.2d, v19.2d, v30.2d, #50
    bcax v10.16b, v1.16b, v15.16b, v25.16b
    bcax v14.16b, v25.16b, v16.16b, v15.16b
    bcax v15.16b, v15.16b, v19.16b, v16.16b
    bcax v16.16b, v16.16b, v1.16b, v19.16b
    bcax v19.16b, v19.16b, v25.16b, v1.16b
    bcax v1.16b, v20.16b, v2.16b, v9.16b
    bcax v25.16b, v9.16b, v23.16b, v2.16b
    bcax v2.16b, v2.16b, v7.16b, v23.16b
    bcax v23.16b, v23.16b, v20.16b, v7.16b
    bcax v7.16b, v7.16b, v9.16b, v20.16b
    bcax v9.16b, v18.16b, v13.16b, v6.16b
    bcax v20.16b, v6.16b, v11.16b, v13.16b
    bcax v13.16b, v13.16b, v8.16b, v11.16b
    bcax v11.16b, v11.16b, v18.16b, v8.16b
    bcax v8.16b, v8.16b, v6.16b, v18.16b
    bcax v6.16b, v21.16b, v17.16b, v12.16b
    bcax v18.16b, v12.16b, v22.16b, v17.16b
    bcax v17.16b, v17.16b, v4.16b, v22.16b
    bcax v22.16b, v22.16b, v21.16b, v4.16b
    bcax v4.16b, v4.16b, v12.16b, v21.16b
    bcax v12.16b, v3.16b, v5.16b, v26.16b
    bcax v21.16b, v26.16b, v0.16b, v5.16b
    bcax v5.16b, v5.16b, v24.16b, v0.16b
    bcax v0.16b, v0.16b, v3.16b, v24.16b
    bcax v24.16b, v24.16b, v26.16b, v3.16b
    ld1r {v3.2d}, [x4], #8
    eor v10.16b, v10.16b, v3.16b
    cmp w6, #2
    b.ne Lfused_store
    st1 {v10.d}[0], [x9], #8
    st1 {v10.d}[1], [x10], #8
    st1 {v14.d}[0], [x9], #8
    st1 {v14.d}[1], [x10], #8
    st1 {v15.d}[0], [x9], #8
    st1 {v15.d}[1], [x10], #8
    st1 {v16.d}[0], [x9], #8
    st1 {v16.d}[1], [x10], #8
    st1 {v19.d}[0], [x9], #8
    st1 {v19.d}[1], [x10], #8
    st1 {v1.d}[0], [x9], #8
    st1 {v1.d}[1], [x10], #8
    st1 {v25.d}[0], [x9], #8
    st1 {v25.d}[1], [x10], #8
    st1 {v2.d}[0], [x9], #8
    st1 {v2.d}[1], [x10], #8
    st1 {v23.d}[0], [x9], #8
    st1 {v23.d}[1], [x10], #8
    st1 {v7.d}[0], [x9], #8
    st1 {v7.d}[1], [x10], #8
    st1 {v9.d}[0], [x9], #8
    st1 {v9.d}[1], [x10], #8
    st1 {v20.d}[0], [x9], #8
    st1 {v20.d}[1], [x10], #8
    st1 {v13.d}[0], [x9], #8
    st1 {v13.d}[1], [x10], #8
    st1 {v11.d}[0], [x9], #8
    st1 {v11.d}[1], [x10], #8
    st1 {v8.d}[0], [x9], #8
    st1 {v8.d}[1], [x10], #8
    st1 {v6.d}[0], [x9], #8
    st1 {v6.d}[1], [x10], #8
    st1 {v18.d}[0], [x9], #8
    st1 {v18.d}[1], [x10], #8
    st1 {v17.d}[0], [x9], #8
    st1 {v17.d}[1], [x10], #8
    st1 {v22.d}[0], [x9], #8
    st1 {v22.d}[1], [x10], #8
    st1 {v4.d}[0], [x9], #8
    st1 {v4.d}[1], [x10], #8
    st1 {v12.d}[0], [x9], #8
    st1 {v12.d}[1], [x10], #8
    subs x11, x11, #1
    b.eq Lfused_store
    mov v3.16b, v16.16b
    mov v16.16b, v18.16b
    mov v18.16b, v22.16b
    mov v22.16b, v5.16b
    mov v5.16b, v1.16b
    mov v1.16b, v14.16b
    mov v14.16b, v8.16b
    mov v8.16b, v23.16b
    mov v23.16b, v0.16b
    mov v0.16b, v10.16b
    mov v10.16b, v9.16b
    mov v9.16b, v7.16b
    mov v7.16b, v2.16b
    mov v2.16b, v15.16b
    mov v15.16b, v6.16b
    mov v6.16b, v25.16b
    mov v25.16b, v19.16b
    mov v19.16b, v4.16b
    mov v4.16b, v25.16b
    mov v25.16b, v20.16b
    mov v20.16b, v12.16b
    mov v12.16b, v13.16b
    mov v13.16b, v11.16b
    mov v11.16b, v25.16b
    b Lfused_block
Lfused_store:
    cbz w6, Lfused_scalar
    str q10, [x0, #0]
    str q14, [x0, #16]
    str q15, [x0, #32]
    str q16, [x0, #48]
    str q19, [x0, #64]
    str q1, [x0, #80]
    str q25, [x0, #96]
    str q2, [x0, #112]
    str q23, [x0, #128]
    str q7, [x0, #144]
    str q9, [x0, #160]
    str q20, [x0, #176]
    str q13, [x0, #192]
    str q11, [x0, #208]
    str q8, [x0, #224]
    str q6, [x0, #240]
    str q18, [x0, #256]
    str q17, [x0, #272]
    str q22, [x0, #288]
    str q4, [x0, #304]
    str q12, [x0, #320]
    str q21, [x0, #336]
    str q5, [x0, #352]
    str q0, [x0, #368]
    str q24, [x0, #384]
    b Lfused_done
Lfused_scalar:
    str d10, [x0, #0]
    str d14, [x0, #8]
    str d15, [x0, #16]
    str d16, [x0, #24]
    str d19, [x0, #32]
    str d1, [x0, #40]
    str d25, [x0, #48]
    str d2, [x0, #56]
    str d23, [x0, #64]
    str d7, [x0, #72]
    str d9, [x0, #80]
    str d20, [x0, #88]
    str d13, [x0, #96]
    str d11, [x0, #104]
    str d8, [x0, #112]
    str d6, [x0, #120]
    str d18, [x0, #128]
    str d17, [x0, #136]
    str d22, [x0, #144]
    str d4, [x0, #152]
    str d12, [x0, #160]
    str d21, [x0, #168]
    str d5, [x0, #176]
    str d0, [x0, #184]
    str d24, [x0, #192]
Lfused_done:
    ldp d8, d9, [sp, #0]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
Lfused_return:
    ret
.p2align 3
Lfused_rc:
    .quad 0x0000000000000001,0x0000000000008082
    .quad 0x800000000000808a,0x8000000080008000
    .quad 0x000000000000808b,0x0000000080000001
    .quad 0x8000000080008081,0x8000000000008009
    .quad 0x000000000000008a,0x0000000000000088
    .quad 0x0000000080008009,0x000000008000000a
    .quad 0x000000008000808b,0x800000000000008b
    .quad 0x8000000000008089,0x8000000000008003
    .quad 0x8000000000008002,0x8000000000000080
    .quad 0x000000000000800a,0x800000008000000a
    .quad 0x8000000080008081,0x8000000000008080
    .quad 0x0000000080000001,0x8000000080008008
