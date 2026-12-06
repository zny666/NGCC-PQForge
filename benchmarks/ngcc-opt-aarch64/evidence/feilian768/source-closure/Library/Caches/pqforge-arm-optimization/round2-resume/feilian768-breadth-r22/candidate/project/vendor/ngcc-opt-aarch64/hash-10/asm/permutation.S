#ifdef __APPLE__
#define FN _pqf_feilian
#else
#define FN pqf_feilian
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
    ldr q0, [x0, #0]
    ldr q16, [x1, #0]
    ldr q1, [x0, #16]
    ldr q17, [x1, #16]
    ldr q2, [x0, #32]
    ldr q18, [x1, #32]
    ldr q3, [x0, #48]
    ldr q19, [x1, #48]
    ldr q4, [x0, #64]
    ldr q20, [x1, #64]
    ldr q5, [x0, #80]
    ldr q21, [x1, #80]
    ldr q6, [x0, #96]
    ldr q22, [x1, #96]
    ldr q7, [x0, #112]
    ldr q23, [x1, #112]
    ldp q24, q25, [x2]
    movi v31.2d, #0
    mov x4, x3
    mov w5, #5
L_feilian_group:
    ldp q26, q27, [x3]
    eor v0.16b, v0.16b, v16.16b
    eor v1.16b, v1.16b, v17.16b
    eor v4.16b, v4.16b, v18.16b
    eor v5.16b, v5.16b, v19.16b
    add v0.2d, v0.2d, v2.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v0.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v2.2d, v2.2d, v4.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v1.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v3.2d, v3.2d, v5.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v7.16b, v6.16b, #8
    ext v6.16b, v6.16b, v7.16b, #8
    mov v7.16b, v30.16b
    eor v0.16b, v0.16b, v20.16b
    eor v1.16b, v1.16b, v21.16b
    eor v5.16b, v5.16b, v22.16b
    eor v4.16b, v4.16b, v23.16b
    add v0.2d, v0.2d, v2.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v0.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v2.2d, v2.2d, v5.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v1.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v3.2d, v3.2d, v4.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v6.16b, v7.16b, #8
    ext v7.16b, v7.16b, v6.16b, #8
    mov v6.16b, v30.16b
    eor v2.16b, v2.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    eor v3.16b, v3.16b, v27.16b
    eor v7.16b, v7.16b, v25.16b
    add v0.2d, v0.2d, v2.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v0.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v2.2d, v2.2d, v4.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v1.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v3.2d, v3.2d, v5.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v7.16b, v6.16b, #8
    ext v6.16b, v6.16b, v7.16b, #8
    mov v7.16b, v30.16b
    add v0.2d, v0.2d, v2.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v0.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v2.2d, v2.2d, v5.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v1.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v3.2d, v3.2d, v4.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v6.16b, v7.16b, #8
    ext v7.16b, v7.16b, v6.16b, #8
    mov v6.16b, v30.16b
    eor v2.16b, v2.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    eor v3.16b, v3.16b, v27.16b
    eor v7.16b, v7.16b, v25.16b
    add v0.2d, v0.2d, v2.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v0.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v2.2d, v2.2d, v4.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v1.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v3.2d, v3.2d, v5.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v7.16b, v6.16b, #8
    ext v6.16b, v6.16b, v7.16b, #8
    mov v7.16b, v30.16b
    add v0.2d, v0.2d, v2.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v0.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v2.2d, v2.2d, v5.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v1.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v3.2d, v3.2d, v4.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v6.16b, v7.16b, #8
    ext v7.16b, v7.16b, v6.16b, #8
    mov v6.16b, v30.16b
    eor v2.16b, v2.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    eor v3.16b, v3.16b, v27.16b
    eor v7.16b, v7.16b, v25.16b
    add v0.2d, v0.2d, v2.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v0.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v2.2d, v2.2d, v4.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v1.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v3.2d, v3.2d, v5.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v7.16b, v6.16b, #8
    ext v6.16b, v6.16b, v7.16b, #8
    mov v7.16b, v30.16b
    add v0.2d, v0.2d, v2.2d
    add v5.2d, v5.2d, v7.2d
    xar v7.2d, v7.2d, v0.2d, #8
    xar v28.2d, v7.2d, v31.2d, #5
    xar v29.2d, v7.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v7.16b
    add v5.2d, v5.2d, v28.2d
    xar v2.2d, v2.2d, v5.2d, #63
    xar v28.2d, v2.2d, v31.2d, #11
    xar v29.2d, v2.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v2.16b
    add v0.2d, v0.2d, v28.2d
    add v1.2d, v1.2d, v3.2d
    add v4.2d, v4.2d, v6.2d
    xar v6.2d, v6.2d, v1.2d, #8
    xar v28.2d, v6.2d, v31.2d, #5
    xar v29.2d, v6.2d, v31.2d, #48
    eor3 v28.16b, v28.16b, v29.16b, v6.16b
    add v4.2d, v4.2d, v28.2d
    xar v3.2d, v3.2d, v4.2d, #63
    xar v28.2d, v3.2d, v31.2d, #11
    xar v29.2d, v3.2d, v31.2d, #40
    eor3 v28.16b, v28.16b, v29.16b, v3.16b
    add v1.2d, v1.2d, v28.2d
    ext v30.16b, v2.16b, v3.16b, #8
    ext v3.16b, v3.16b, v2.16b, #8
    mov v2.16b, v30.16b
    ext v30.16b, v6.16b, v7.16b, #8
    ext v7.16b, v7.16b, v6.16b, #8
    mov v6.16b, v30.16b
    eor v2.16b, v2.16b, v26.16b
    eor v6.16b, v6.16b, v24.16b
    eor v3.16b, v3.16b, v27.16b
    eor v7.16b, v7.16b, v25.16b
    add x3, x3, #32
    subs w5, w5, #1
    b.eq L_feilian_done
    cmp w5, #1
    csel x3, x4, x3, eq
    b L_feilian_group
L_feilian_done:
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    ldp d8, d9, [sp, #0]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret
