#if defined(__APPLE__)
#define ROUND _pqf_zcdmc512_round
#else
#define ROUND pqf_zcdmc512_round
#endif
.text
.p2align 4
.global ROUND
// One exact round. Caller-saved SIMD registers only; no stack or calls.
.macro rot reg, bits
    ushr v26.2d, \reg\().2d, #(64-\bits)
    sli v26.2d, \reg\().2d, #\bits
    mov \reg\().16b, v26.16b
.endm
.macro column a,b,c,d,e
    mov v20.16b, \a\().16b
    mov v21.16b, \b\().16b
    mov v22.16b, \c\().16b
    mov v23.16b, \d\().16b
    mov v24.16b, \e\().16b
    bic v25.16b, v22.16b, v21.16b
    eor \a\().16b, v20.16b, v25.16b
    bic v25.16b, v23.16b, v22.16b
    eor \b\().16b, v21.16b, v25.16b
    bic v25.16b, v24.16b, v23.16b
    eor \c\().16b, v22.16b, v25.16b
    bic v25.16b, v20.16b, v24.16b
    eor \d\().16b, v23.16b, v25.16b
    bic v25.16b, v21.16b, v20.16b
    eor \e\().16b, v24.16b, v25.16b
.endm
.macro rho
    ext v18.16b, v3.16b, v2.16b, #8
    ext v19.16b, v2.16b, v3.16b, #8
    mov v2.16b, v18.16b
    mov v3.16b, v19.16b
    rot v2,5
    rot v3,5
    ext v18.16b, v4.16b, v5.16b, #8
    ext v19.16b, v5.16b, v4.16b, #8
    mov v4.16b, v18.16b
    mov v5.16b, v19.16b
    rot v4,24
    rot v5,24
    rot v6,1
    rot v7,1
    mov v18.16b, v16.16b
    mov v16.16b, v17.16b
    mov v17.16b, v18.16b
    rot v16,3
    rot v17,3
.endm
ROUND:
    ldp q0,q1,[x0]
    ldp q2,q3,[x0,#32]
    ldp q4,q5,[x0,#64]
    ldp q6,q7,[x0,#96]
    ldp q16,q17,[x0,#128]
    fmov d18,x1
    eor v0.16b,v0.16b,v18.16b
    column v0,v2,v4,v6,v16
    column v1,v3,v5,v7,v17
    rho
    eor v18.16b,v0.16b,v2.16b
    eor v18.16b,v18.16b,v4.16b
    eor v18.16b,v18.16b,v6.16b
    eor v18.16b,v18.16b,v16.16b
    eor v19.16b,v1.16b,v3.16b
    eor v19.16b,v19.16b,v5.16b
    eor v19.16b,v19.16b,v7.16b
    eor v19.16b,v19.16b,v17.16b
    ext v20.16b,v19.16b,v18.16b,#8
    ext v21.16b,v18.16b,v19.16b,#8
    mov v22.16b,v20.16b
    mov v23.16b,v21.16b
    rot v20,5
    rot v21,5
    rot v22,14
    rot v23,14
    eor v20.16b,v20.16b,v22.16b
    eor v21.16b,v21.16b,v23.16b
    eor v0.16b,v0.16b,v20.16b
    eor v2.16b,v2.16b,v20.16b
    eor v4.16b,v4.16b,v20.16b
    eor v6.16b,v6.16b,v20.16b
    eor v16.16b,v16.16b,v20.16b
    eor v1.16b,v1.16b,v21.16b
    eor v3.16b,v3.16b,v21.16b
    eor v5.16b,v5.16b,v21.16b
    eor v7.16b,v7.16b,v21.16b
    eor v17.16b,v17.16b,v21.16b
    rho
    stp q0,q1,[x0]
    stp q2,q3,[x0,#32]
    stp q4,q5,[x0,#64]
    stp q6,q7,[x0,#96]
    stp q16,q17,[x0,#128]
    ret
