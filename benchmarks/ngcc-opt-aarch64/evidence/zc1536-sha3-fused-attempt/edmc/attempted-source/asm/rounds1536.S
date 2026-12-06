/* SHA3 BCAX/EOR3/XAR arithmetic. 24 lanes resident in caller-saved SIMD registers across every round.
 * x0 state, x1 constants, w2 rounds. No stack, calls or callee-saved registers. */
#ifdef __APPLE__
#define LEAF _pqf_zcedmc1536_rounds
#else
#define LEAF pqf_zcedmc1536_rounds
#endif
.text
.p2align 4
.globl LEAF
LEAF:
    cbz w2, 2f
    movi v31.2d, #0
    ldp q0, q1, [x0, #0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q16, q17, [x0, #128]
    ldp q18, q19, [x0, #160]
1:
    ldr x3, [x1], #8
    fmov d24, x3
    eor v0.16b, v0.16b, v24.16b
    bcax v0.16b, v0.16b, v16.16b, v4.16b
    bcax v4.16b, v4.16b, v0.16b, v16.16b
    bcax v16.16b, v16.16b, v4.16b, v0.16b
    bcax v1.16b, v1.16b, v17.16b, v5.16b
    bcax v5.16b, v5.16b, v1.16b, v17.16b
    bcax v17.16b, v17.16b, v5.16b, v1.16b
    bcax v2.16b, v2.16b, v18.16b, v6.16b
    bcax v6.16b, v6.16b, v2.16b, v18.16b
    bcax v18.16b, v18.16b, v6.16b, v2.16b
    bcax v3.16b, v3.16b, v19.16b, v7.16b
    bcax v7.16b, v7.16b, v3.16b, v19.16b
    bcax v19.16b, v19.16b, v7.16b, v3.16b
    ext v20.16b, v6.16b, v7.16b, #8
    ext v21.16b, v7.16b, v4.16b, #8
    ext v22.16b, v4.16b, v5.16b, #8
    ext v23.16b, v5.16b, v6.16b, #8
    xar v4.2d, v20.2d, v31.2d, #61
    xar v5.2d, v21.2d, v31.2d, #61
    xar v6.2d, v22.2d, v31.2d, #61
    xar v7.2d, v23.2d, v31.2d, #61
    ext v20.16b, v17.16b, v18.16b, #8
    ext v21.16b, v18.16b, v19.16b, #8
    ext v22.16b, v19.16b, v16.16b, #8
    ext v23.16b, v16.16b, v17.16b, #8
    mov v16.16b, v20.16b
    mov v17.16b, v21.16b
    mov v18.16b, v22.16b
    mov v19.16b, v23.16b
    eor3 v20.16b, v0.16b, v4.16b, v16.16b
    eor3 v21.16b, v1.16b, v5.16b, v17.16b
    eor3 v22.16b, v2.16b, v6.16b, v18.16b
    eor3 v23.16b, v3.16b, v7.16b, v19.16b
    ext v24.16b, v23.16b, v20.16b, #8
    ext v25.16b, v20.16b, v21.16b, #8
    ext v26.16b, v21.16b, v22.16b, #8
    ext v27.16b, v22.16b, v23.16b, #8
    xar v28.2d, v24.2d, v31.2d, #44
    xar v29.2d, v24.2d, v31.2d, #8
    eor v28.16b, v28.16b, v29.16b
    eor v0.16b, v0.16b, v28.16b
    eor v4.16b, v4.16b, v28.16b
    eor v16.16b, v16.16b, v28.16b
    xar v28.2d, v25.2d, v31.2d, #44
    xar v29.2d, v25.2d, v31.2d, #8
    eor v28.16b, v28.16b, v29.16b
    eor v1.16b, v1.16b, v28.16b
    eor v5.16b, v5.16b, v28.16b
    eor v17.16b, v17.16b, v28.16b
    xar v28.2d, v26.2d, v31.2d, #44
    xar v29.2d, v26.2d, v31.2d, #8
    eor v28.16b, v28.16b, v29.16b
    eor v2.16b, v2.16b, v28.16b
    eor v6.16b, v6.16b, v28.16b
    eor v18.16b, v18.16b, v28.16b
    xar v28.2d, v27.2d, v31.2d, #44
    xar v29.2d, v27.2d, v31.2d, #8
    eor v28.16b, v28.16b, v29.16b
    eor v3.16b, v3.16b, v28.16b
    eor v7.16b, v7.16b, v28.16b
    eor v19.16b, v19.16b, v28.16b
    ext v20.16b, v6.16b, v7.16b, #8
    ext v21.16b, v7.16b, v4.16b, #8
    ext v22.16b, v4.16b, v5.16b, #8
    ext v23.16b, v5.16b, v6.16b, #8
    xar v4.2d, v20.2d, v31.2d, #61
    xar v5.2d, v21.2d, v31.2d, #61
    xar v6.2d, v22.2d, v31.2d, #61
    xar v7.2d, v23.2d, v31.2d, #61
    ext v20.16b, v17.16b, v18.16b, #8
    ext v21.16b, v18.16b, v19.16b, #8
    ext v22.16b, v19.16b, v16.16b, #8
    ext v23.16b, v16.16b, v17.16b, #8
    mov v16.16b, v20.16b
    mov v17.16b, v21.16b
    mov v18.16b, v22.16b
    mov v19.16b, v23.16b
    subs w2, w2, #1
    b.ne 1b
    stp q0, q1, [x0, #0]
    stp q2, q3, [x0, #32]
    stp q4, q5, [x0, #64]
    stp q6, q7, [x0, #96]
    stp q16, q17, [x0, #128]
    stp q18, q19, [x0, #160]
2:
    ret
