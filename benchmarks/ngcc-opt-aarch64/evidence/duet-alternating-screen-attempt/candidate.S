/* Register-resident Duet, AdvSIMD + FEAT_SHA3; no SVE/streaming mode.
 * Reuses the audited vector1920-fold kernel. x7 selects per-round writeback
 * when constants overlap state; otherwise only the final state is stored.
 */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text
/* R_i(X ^ R_21(X) ^ R_43(X)):
 * R_21(X ^ R_22(X)) is one XAR after forming R_22(X).
 * The final XAR also applies the word-dependent rotation.
 */
.macro DUET_L64 reg, shift
    shl v15.2d, \reg\().2d, #22
    sri v15.2d, \reg\().2d, #42
    xar v15.2d, \reg\().2d, v15.2d, #43
    .if \shift == 0
    eor \reg\().16b, \reg\().16b, v15.16b
    .else
    xar \reg\().2d, \reg\().2d, v15.2d, #(64-\shift)
    .endif
.endm
.p2align 4
.globl FN(pqf_duet960)
FN(pqf_duet960):
    cbz w2, .Lduet960_return
    add x3, x0, #120
    cmp x1, x3
    cset x7, lo
    uxtw x3, w2
    add x3, x1, x3, lsl #3
    cmp x0, x3
    cset x3, lo
    and x7, x7, x3
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldr d17, [x0, #0]
    ldr d18, [x0, #8]
    ldr d19, [x0, #16]
    ldr d20, [x0, #24]
    ldr d21, [x0, #32]
    ldr d22, [x0, #40]
    ldr d23, [x0, #48]
    ldr d24, [x0, #56]
    ldr d25, [x0, #64]
    ldr d26, [x0, #72]
    ldr d27, [x0, #80]
    ldr d28, [x0, #88]
    ldr d29, [x0, #96]
    ldr d30, [x0, #104]
    ldr d31, [x0, #112]
.Lduet960_round:
    mov v0.16b, v17.16b
    ins v0.d[1], v22.d[0]
    mov v1.16b, v18.16b
    ins v1.d[1], v23.d[0]
    mov v2.16b, v19.16b
    ins v2.d[1], v24.d[0]
    mov v3.16b, v20.16b
    ins v3.d[1], v25.d[0]
    mov v4.16b, v21.16b
    ins v4.d[1], v26.d[0]
    and v5.16b, v3.16b, v4.16b
    and v6.16b, v2.16b, v4.16b
    and v7.16b, v2.16b, v3.16b
    and v8.16b, v1.16b, v4.16b
    and v9.16b, v1.16b, v2.16b
    and v10.16b, v0.16b, v1.16b
    and v11.16b, v1.16b, v3.16b
    and v12.16b, v0.16b, v2.16b
    and v13.16b, v0.16b, v4.16b
    and v14.16b, v0.16b, v3.16b
    eor3 v16.16b, v0.16b, v5.16b, v6.16b
    eor3 v16.16b, v16.16b, v7.16b, v8.16b
    eor3 v16.16b, v16.16b, v9.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mvn v16.16b, v16.16b
    mov v17.16b, v16.16b
    dup v22.2d, v16.d[1]
    eor3 v16.16b, v3.16b, v2.16b, v0.16b
    eor3 v16.16b, v16.16b, v6.16b, v7.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor v16.16b, v16.16b, v12.16b
    mvn v16.16b, v16.16b
    mov v18.16b, v16.16b
    dup v23.2d, v16.d[1]
    eor3 v16.16b, v2.16b, v0.16b, v5.16b
    eor3 v16.16b, v16.16b, v6.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mov v19.16b, v16.16b
    dup v24.2d, v16.d[1]
    eor3 v16.16b, v4.16b, v3.16b, v1.16b
    eor3 v16.16b, v16.16b, v0.16b, v9.16b
    eor3 v16.16b, v16.16b, v14.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mvn v16.16b, v16.16b
    mov v20.16b, v16.16b
    dup v25.2d, v16.d[1]
    eor3 v16.16b, v1.16b, v0.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mov v21.16b, v16.16b
    dup v26.2d, v16.d[1]
    mov v0.16b, v27.16b
    mov v1.16b, v28.16b
    mov v2.16b, v29.16b
    mov v3.16b, v30.16b
    mov v4.16b, v31.16b
    and v5.16b, v3.16b, v4.16b
    and v6.16b, v2.16b, v4.16b
    and v7.16b, v2.16b, v3.16b
    and v8.16b, v1.16b, v4.16b
    and v9.16b, v1.16b, v2.16b
    and v10.16b, v0.16b, v1.16b
    and v11.16b, v1.16b, v3.16b
    and v12.16b, v0.16b, v2.16b
    and v13.16b, v0.16b, v4.16b
    and v14.16b, v0.16b, v3.16b
    eor3 v16.16b, v0.16b, v5.16b, v6.16b
    eor3 v16.16b, v16.16b, v7.16b, v8.16b
    eor3 v16.16b, v16.16b, v9.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mvn v16.16b, v16.16b
    mov v27.16b, v16.16b
    eor3 v16.16b, v3.16b, v2.16b, v0.16b
    eor3 v16.16b, v16.16b, v6.16b, v7.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor v16.16b, v16.16b, v12.16b
    mvn v16.16b, v16.16b
    mov v28.16b, v16.16b
    eor3 v16.16b, v2.16b, v0.16b, v5.16b
    eor3 v16.16b, v16.16b, v6.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mov v29.16b, v16.16b
    eor3 v16.16b, v4.16b, v3.16b, v1.16b
    eor3 v16.16b, v16.16b, v0.16b, v9.16b
    eor3 v16.16b, v16.16b, v14.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mvn v16.16b, v16.16b
    mov v30.16b, v16.16b
    eor3 v16.16b, v1.16b, v0.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mov v31.16b, v16.16b
    eor3 v0.16b, v17.16b, v20.16b, v21.16b
    eor3 v15.16b, v22.16b, v24.16b, v25.16b
    eor3 v0.16b, v0.16b, v15.16b, v30.16b
    ldr d15, [x1], #8
    eor v0.16b, v0.16b, v15.16b
    DUET_L64 v0, 0
    eor3 v1.16b, v18.16b, v21.16b, v22.16b
    eor3 v15.16b, v23.16b, v25.16b, v26.16b
    eor3 v1.16b, v1.16b, v15.16b, v31.16b
    DUET_L64 v1, 1
    eor3 v2.16b, v19.16b, v22.16b, v23.16b
    eor3 v15.16b, v24.16b, v26.16b, v27.16b
    eor3 v2.16b, v2.16b, v15.16b, v17.16b
    DUET_L64 v2, 2
    eor3 v3.16b, v20.16b, v23.16b, v24.16b
    eor3 v15.16b, v25.16b, v27.16b, v28.16b
    eor3 v3.16b, v3.16b, v15.16b, v18.16b
    DUET_L64 v3, 3
    eor3 v4.16b, v21.16b, v24.16b, v25.16b
    eor3 v15.16b, v26.16b, v28.16b, v29.16b
    eor3 v4.16b, v4.16b, v15.16b, v19.16b
    DUET_L64 v4, 4
    eor3 v5.16b, v22.16b, v25.16b, v26.16b
    eor3 v15.16b, v27.16b, v29.16b, v30.16b
    eor3 v5.16b, v5.16b, v15.16b, v20.16b
    DUET_L64 v5, 5
    eor3 v6.16b, v23.16b, v26.16b, v27.16b
    eor3 v15.16b, v28.16b, v30.16b, v31.16b
    eor3 v6.16b, v6.16b, v15.16b, v21.16b
    DUET_L64 v6, 6
    eor3 v7.16b, v24.16b, v27.16b, v28.16b
    eor3 v15.16b, v29.16b, v31.16b, v17.16b
    eor3 v7.16b, v7.16b, v15.16b, v22.16b
    DUET_L64 v7, 7
    eor3 v8.16b, v25.16b, v28.16b, v29.16b
    eor3 v15.16b, v30.16b, v17.16b, v18.16b
    eor3 v8.16b, v8.16b, v15.16b, v23.16b
    DUET_L64 v8, 8
    eor3 v9.16b, v26.16b, v29.16b, v30.16b
    eor3 v15.16b, v31.16b, v18.16b, v19.16b
    eor3 v9.16b, v9.16b, v15.16b, v24.16b
    DUET_L64 v9, 9
    eor3 v10.16b, v27.16b, v30.16b, v31.16b
    eor3 v15.16b, v17.16b, v19.16b, v20.16b
    eor3 v10.16b, v10.16b, v15.16b, v25.16b
    DUET_L64 v10, 10
    eor3 v11.16b, v28.16b, v31.16b, v17.16b
    eor3 v15.16b, v18.16b, v20.16b, v21.16b
    eor3 v11.16b, v11.16b, v15.16b, v26.16b
    DUET_L64 v11, 11
    eor3 v12.16b, v29.16b, v17.16b, v18.16b
    eor3 v15.16b, v19.16b, v21.16b, v22.16b
    eor3 v12.16b, v12.16b, v15.16b, v27.16b
    DUET_L64 v12, 12
    eor3 v13.16b, v30.16b, v18.16b, v19.16b
    eor3 v15.16b, v20.16b, v22.16b, v23.16b
    eor3 v13.16b, v13.16b, v15.16b, v28.16b
    DUET_L64 v13, 13
    eor3 v14.16b, v31.16b, v19.16b, v20.16b
    eor3 v15.16b, v21.16b, v23.16b, v24.16b
    eor3 v14.16b, v14.16b, v15.16b, v29.16b
    DUET_L64 v14, 14
    subs w2, w2, #1
    cbnz x7, .Lduet960_store_low
    cbz w2, .Lduet960_store_low
.Lduet960_round_b:
    mov v17.16b, v0.16b
    ins v17.d[1], v5.d[0]
    mov v18.16b, v1.16b
    ins v18.d[1], v6.d[0]
    mov v19.16b, v2.16b
    ins v19.d[1], v7.d[0]
    mov v20.16b, v3.16b
    ins v20.d[1], v8.d[0]
    mov v21.16b, v4.16b
    ins v21.d[1], v9.d[0]
    and v22.16b, v20.16b, v21.16b
    and v23.16b, v19.16b, v21.16b
    and v24.16b, v19.16b, v20.16b
    and v25.16b, v18.16b, v21.16b
    and v26.16b, v18.16b, v19.16b
    and v27.16b, v17.16b, v18.16b
    and v28.16b, v18.16b, v20.16b
    and v29.16b, v17.16b, v19.16b
    and v30.16b, v17.16b, v21.16b
    and v31.16b, v17.16b, v20.16b
    eor3 v16.16b, v17.16b, v22.16b, v23.16b
    eor3 v16.16b, v16.16b, v24.16b, v25.16b
    eor3 v16.16b, v16.16b, v26.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mvn v16.16b, v16.16b
    mov v0.16b, v16.16b
    dup v5.2d, v16.d[1]
    eor3 v16.16b, v20.16b, v19.16b, v17.16b
    eor3 v16.16b, v16.16b, v23.16b, v24.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor v16.16b, v16.16b, v29.16b
    mvn v16.16b, v16.16b
    mov v1.16b, v16.16b
    dup v6.2d, v16.d[1]
    eor3 v16.16b, v19.16b, v17.16b, v22.16b
    eor3 v16.16b, v16.16b, v23.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mov v2.16b, v16.16b
    dup v7.2d, v16.d[1]
    eor3 v16.16b, v21.16b, v20.16b, v18.16b
    eor3 v16.16b, v16.16b, v17.16b, v26.16b
    eor3 v16.16b, v16.16b, v31.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mvn v16.16b, v16.16b
    mov v3.16b, v16.16b
    dup v8.2d, v16.d[1]
    eor3 v16.16b, v18.16b, v17.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mov v4.16b, v16.16b
    dup v9.2d, v16.d[1]
    mov v17.16b, v10.16b
    mov v18.16b, v11.16b
    mov v19.16b, v12.16b
    mov v20.16b, v13.16b
    mov v21.16b, v14.16b
    and v22.16b, v20.16b, v21.16b
    and v23.16b, v19.16b, v21.16b
    and v24.16b, v19.16b, v20.16b
    and v25.16b, v18.16b, v21.16b
    and v26.16b, v18.16b, v19.16b
    and v27.16b, v17.16b, v18.16b
    and v28.16b, v18.16b, v20.16b
    and v29.16b, v17.16b, v19.16b
    and v30.16b, v17.16b, v21.16b
    and v31.16b, v17.16b, v20.16b
    eor3 v16.16b, v17.16b, v22.16b, v23.16b
    eor3 v16.16b, v16.16b, v24.16b, v25.16b
    eor3 v16.16b, v16.16b, v26.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mvn v16.16b, v16.16b
    mov v10.16b, v16.16b
    eor3 v16.16b, v20.16b, v19.16b, v17.16b
    eor3 v16.16b, v16.16b, v23.16b, v24.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor v16.16b, v16.16b, v29.16b
    mvn v16.16b, v16.16b
    mov v11.16b, v16.16b
    eor3 v16.16b, v19.16b, v17.16b, v22.16b
    eor3 v16.16b, v16.16b, v23.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mov v12.16b, v16.16b
    eor3 v16.16b, v21.16b, v20.16b, v18.16b
    eor3 v16.16b, v16.16b, v17.16b, v26.16b
    eor3 v16.16b, v16.16b, v31.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mvn v16.16b, v16.16b
    mov v13.16b, v16.16b
    eor3 v16.16b, v18.16b, v17.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mov v14.16b, v16.16b
    eor3 v17.16b, v0.16b, v3.16b, v4.16b
    eor3 v15.16b, v5.16b, v7.16b, v8.16b
    eor3 v17.16b, v17.16b, v15.16b, v13.16b
    ldr d15, [x1], #8
    eor v17.16b, v17.16b, v15.16b
    DUET_L64 v17, 0
    eor3 v18.16b, v1.16b, v4.16b, v5.16b
    eor3 v15.16b, v6.16b, v8.16b, v9.16b
    eor3 v18.16b, v18.16b, v15.16b, v14.16b
    DUET_L64 v18, 1
    eor3 v19.16b, v2.16b, v5.16b, v6.16b
    eor3 v15.16b, v7.16b, v9.16b, v10.16b
    eor3 v19.16b, v19.16b, v15.16b, v0.16b
    DUET_L64 v19, 2
    eor3 v20.16b, v3.16b, v6.16b, v7.16b
    eor3 v15.16b, v8.16b, v10.16b, v11.16b
    eor3 v20.16b, v20.16b, v15.16b, v1.16b
    DUET_L64 v20, 3
    eor3 v21.16b, v4.16b, v7.16b, v8.16b
    eor3 v15.16b, v9.16b, v11.16b, v12.16b
    eor3 v21.16b, v21.16b, v15.16b, v2.16b
    DUET_L64 v21, 4
    eor3 v22.16b, v5.16b, v8.16b, v9.16b
    eor3 v15.16b, v10.16b, v12.16b, v13.16b
    eor3 v22.16b, v22.16b, v15.16b, v3.16b
    DUET_L64 v22, 5
    eor3 v23.16b, v6.16b, v9.16b, v10.16b
    eor3 v15.16b, v11.16b, v13.16b, v14.16b
    eor3 v23.16b, v23.16b, v15.16b, v4.16b
    DUET_L64 v23, 6
    eor3 v24.16b, v7.16b, v10.16b, v11.16b
    eor3 v15.16b, v12.16b, v14.16b, v0.16b
    eor3 v24.16b, v24.16b, v15.16b, v5.16b
    DUET_L64 v24, 7
    eor3 v25.16b, v8.16b, v11.16b, v12.16b
    eor3 v15.16b, v13.16b, v0.16b, v1.16b
    eor3 v25.16b, v25.16b, v15.16b, v6.16b
    DUET_L64 v25, 8
    eor3 v26.16b, v9.16b, v12.16b, v13.16b
    eor3 v15.16b, v14.16b, v1.16b, v2.16b
    eor3 v26.16b, v26.16b, v15.16b, v7.16b
    DUET_L64 v26, 9
    eor3 v27.16b, v10.16b, v13.16b, v14.16b
    eor3 v15.16b, v0.16b, v2.16b, v3.16b
    eor3 v27.16b, v27.16b, v15.16b, v8.16b
    DUET_L64 v27, 10
    eor3 v28.16b, v11.16b, v14.16b, v0.16b
    eor3 v15.16b, v1.16b, v3.16b, v4.16b
    eor3 v28.16b, v28.16b, v15.16b, v9.16b
    DUET_L64 v28, 11
    eor3 v29.16b, v12.16b, v0.16b, v1.16b
    eor3 v15.16b, v2.16b, v4.16b, v5.16b
    eor3 v29.16b, v29.16b, v15.16b, v10.16b
    DUET_L64 v29, 12
    eor3 v30.16b, v13.16b, v1.16b, v2.16b
    eor3 v15.16b, v3.16b, v5.16b, v6.16b
    eor3 v30.16b, v30.16b, v15.16b, v11.16b
    DUET_L64 v30, 13
    eor3 v31.16b, v14.16b, v2.16b, v3.16b
    eor3 v15.16b, v4.16b, v6.16b, v7.16b
    eor3 v31.16b, v31.16b, v15.16b, v12.16b
    DUET_L64 v31, 14
    subs w2, w2, #1
    cbnz x7, .Lduet960_store
    b.ne .Lduet960_round
.Lduet960_store:
    str d17, [x0, #0]
    str d18, [x0, #8]
    str d19, [x0, #16]
    str d20, [x0, #24]
    str d21, [x0, #32]
    str d22, [x0, #40]
    str d23, [x0, #48]
    str d24, [x0, #56]
    str d25, [x0, #64]
    str d26, [x0, #72]
    str d27, [x0, #80]
    str d28, [x0, #88]
    str d29, [x0, #96]
    str d30, [x0, #104]
    str d31, [x0, #112]
    cbnz w2, .Lduet960_round
.Lduet960_epilogue:
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
.Lduet960_return:
    ret
.Lduet960_store_low:
    str d0, [x0, #0]
    str d1, [x0, #8]
    str d2, [x0, #16]
    str d3, [x0, #24]
    str d4, [x0, #32]
    str d5, [x0, #40]
    str d6, [x0, #48]
    str d7, [x0, #56]
    str d8, [x0, #64]
    str d9, [x0, #72]
    str d10, [x0, #80]
    str d11, [x0, #88]
    str d12, [x0, #96]
    str d13, [x0, #104]
    str d14, [x0, #112]
    cbnz w2, .Lduet960_round_b
    b .Lduet960_epilogue
.p2align 4
.globl FN(pqf_duet1920)
FN(pqf_duet1920):
    cbz w2, .Lduet1920_return
    add x3, x0, #240
    cmp x1, x3
    cset x7, lo
    uxtw x3, w2
    add x3, x1, x3, lsl #3
    cmp x0, x3
    cset x3, lo
    and x7, x7, x3
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldr d17, [x0, #0]
    ldr x3, [x0, #120]
    ins v17.d[1], x3
    ldr d18, [x0, #8]
    ldr x3, [x0, #128]
    ins v18.d[1], x3
    ldr d19, [x0, #16]
    ldr x3, [x0, #136]
    ins v19.d[1], x3
    ldr d20, [x0, #24]
    ldr x3, [x0, #144]
    ins v20.d[1], x3
    ldr d21, [x0, #32]
    ldr x3, [x0, #152]
    ins v21.d[1], x3
    ldr d22, [x0, #40]
    ldr x3, [x0, #160]
    ins v22.d[1], x3
    ldr d23, [x0, #48]
    ldr x3, [x0, #168]
    ins v23.d[1], x3
    ldr d24, [x0, #56]
    ldr x3, [x0, #176]
    ins v24.d[1], x3
    ldr d25, [x0, #64]
    ldr x3, [x0, #184]
    ins v25.d[1], x3
    ldr d26, [x0, #72]
    ldr x3, [x0, #192]
    ins v26.d[1], x3
    ldr d27, [x0, #80]
    ldr x3, [x0, #200]
    ins v27.d[1], x3
    ldr d28, [x0, #88]
    ldr x3, [x0, #208]
    ins v28.d[1], x3
    ldr d29, [x0, #96]
    ldr x3, [x0, #216]
    ins v29.d[1], x3
    ldr d30, [x0, #104]
    ldr x3, [x0, #224]
    ins v30.d[1], x3
    ldr d31, [x0, #112]
    ldr x3, [x0, #232]
    ins v31.d[1], x3
.Lduet1920_round:
    mov v0.16b, v17.16b
    mov v1.16b, v18.16b
    mov v2.16b, v19.16b
    mov v3.16b, v20.16b
    mov v4.16b, v21.16b
    and v5.16b, v3.16b, v4.16b
    and v6.16b, v2.16b, v4.16b
    and v7.16b, v2.16b, v3.16b
    and v8.16b, v1.16b, v4.16b
    and v9.16b, v1.16b, v2.16b
    and v10.16b, v0.16b, v1.16b
    and v11.16b, v1.16b, v3.16b
    and v12.16b, v0.16b, v2.16b
    and v13.16b, v0.16b, v4.16b
    and v14.16b, v0.16b, v3.16b
    eor3 v16.16b, v0.16b, v5.16b, v6.16b
    eor3 v16.16b, v16.16b, v7.16b, v8.16b
    eor3 v16.16b, v16.16b, v9.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mvn v16.16b, v16.16b
    mov v17.16b, v16.16b
    eor3 v16.16b, v3.16b, v2.16b, v0.16b
    eor3 v16.16b, v16.16b, v6.16b, v7.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor v16.16b, v16.16b, v12.16b
    mvn v16.16b, v16.16b
    mov v18.16b, v16.16b
    eor3 v16.16b, v2.16b, v0.16b, v5.16b
    eor3 v16.16b, v16.16b, v6.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mov v19.16b, v16.16b
    eor3 v16.16b, v4.16b, v3.16b, v1.16b
    eor3 v16.16b, v16.16b, v0.16b, v9.16b
    eor3 v16.16b, v16.16b, v14.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mvn v16.16b, v16.16b
    mov v20.16b, v16.16b
    eor3 v16.16b, v1.16b, v0.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mov v21.16b, v16.16b
    mov v0.16b, v22.16b
    mov v1.16b, v23.16b
    mov v2.16b, v24.16b
    mov v3.16b, v25.16b
    mov v4.16b, v26.16b
    and v5.16b, v3.16b, v4.16b
    and v6.16b, v2.16b, v4.16b
    and v7.16b, v2.16b, v3.16b
    and v8.16b, v1.16b, v4.16b
    and v9.16b, v1.16b, v2.16b
    and v10.16b, v0.16b, v1.16b
    and v11.16b, v1.16b, v3.16b
    and v12.16b, v0.16b, v2.16b
    and v13.16b, v0.16b, v4.16b
    and v14.16b, v0.16b, v3.16b
    eor3 v16.16b, v0.16b, v5.16b, v6.16b
    eor3 v16.16b, v16.16b, v7.16b, v8.16b
    eor3 v16.16b, v16.16b, v9.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mvn v16.16b, v16.16b
    mov v22.16b, v16.16b
    eor3 v16.16b, v3.16b, v2.16b, v0.16b
    eor3 v16.16b, v16.16b, v6.16b, v7.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor v16.16b, v16.16b, v12.16b
    mvn v16.16b, v16.16b
    mov v23.16b, v16.16b
    eor3 v16.16b, v2.16b, v0.16b, v5.16b
    eor3 v16.16b, v16.16b, v6.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mov v24.16b, v16.16b
    eor3 v16.16b, v4.16b, v3.16b, v1.16b
    eor3 v16.16b, v16.16b, v0.16b, v9.16b
    eor3 v16.16b, v16.16b, v14.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mvn v16.16b, v16.16b
    mov v25.16b, v16.16b
    eor3 v16.16b, v1.16b, v0.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mov v26.16b, v16.16b
    mov v0.16b, v27.16b
    mov v1.16b, v28.16b
    mov v2.16b, v29.16b
    mov v3.16b, v30.16b
    mov v4.16b, v31.16b
    and v5.16b, v3.16b, v4.16b
    and v6.16b, v2.16b, v4.16b
    and v7.16b, v2.16b, v3.16b
    and v8.16b, v1.16b, v4.16b
    and v9.16b, v1.16b, v2.16b
    and v10.16b, v0.16b, v1.16b
    and v11.16b, v1.16b, v3.16b
    and v12.16b, v0.16b, v2.16b
    and v13.16b, v0.16b, v4.16b
    and v14.16b, v0.16b, v3.16b
    eor3 v16.16b, v0.16b, v5.16b, v6.16b
    eor3 v16.16b, v16.16b, v7.16b, v8.16b
    eor3 v16.16b, v16.16b, v9.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mvn v16.16b, v16.16b
    mov v27.16b, v16.16b
    eor3 v16.16b, v3.16b, v2.16b, v0.16b
    eor3 v16.16b, v16.16b, v6.16b, v7.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor v16.16b, v16.16b, v12.16b
    mvn v16.16b, v16.16b
    mov v28.16b, v16.16b
    eor3 v16.16b, v2.16b, v0.16b, v5.16b
    eor3 v16.16b, v16.16b, v6.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mov v29.16b, v16.16b
    eor3 v16.16b, v4.16b, v3.16b, v1.16b
    eor3 v16.16b, v16.16b, v0.16b, v9.16b
    eor3 v16.16b, v16.16b, v14.16b, v12.16b
    eor v16.16b, v16.16b, v10.16b
    mvn v16.16b, v16.16b
    mov v30.16b, v16.16b
    eor3 v16.16b, v1.16b, v0.16b, v8.16b
    eor3 v16.16b, v16.16b, v11.16b, v9.16b
    eor3 v16.16b, v16.16b, v13.16b, v10.16b
    eor3 v16.16b, v16.16b, v4.16b, v2.16b
    mov v31.16b, v16.16b
    eor3 v0.16b, v17.16b, v20.16b, v30.16b
    ext v15.16b, v0.16b, v0.16b, #8
    eor v0.16b, v0.16b, v15.16b
    eor3 v0.16b, v0.16b, v27.16b, v31.16b
    ext v15.16b, v18.16b, v18.16b, #8
    ext v16.16b, v23.16b, v23.16b, #8
    eor3 v0.16b, v0.16b, v15.16b, v16.16b
    ext v15.16b, v28.16b, v28.16b, #8
    eor v0.16b, v0.16b, v15.16b
    eor3 v1.16b, v18.16b, v21.16b, v31.16b
    ext v15.16b, v1.16b, v1.16b, #8
    eor v1.16b, v1.16b, v15.16b
    ext v16.16b, v17.16b, v17.16b, #8
    eor3 v1.16b, v1.16b, v28.16b, v16.16b
    ext v15.16b, v19.16b, v19.16b, #8
    ext v16.16b, v24.16b, v24.16b, #8
    eor3 v1.16b, v1.16b, v15.16b, v16.16b
    ext v15.16b, v29.16b, v29.16b, #8
    eor v1.16b, v1.16b, v15.16b
    eor3 v2.16b, v19.16b, v22.16b, v17.16b
    ext v15.16b, v2.16b, v2.16b, #8
    eor v2.16b, v2.16b, v15.16b
    ext v16.16b, v18.16b, v18.16b, #8
    eor3 v2.16b, v2.16b, v29.16b, v16.16b
    ext v15.16b, v20.16b, v20.16b, #8
    ext v16.16b, v25.16b, v25.16b, #8
    eor3 v2.16b, v2.16b, v15.16b, v16.16b
    ext v15.16b, v30.16b, v30.16b, #8
    eor v2.16b, v2.16b, v15.16b
    eor3 v3.16b, v20.16b, v23.16b, v18.16b
    ext v15.16b, v3.16b, v3.16b, #8
    eor v3.16b, v3.16b, v15.16b
    ext v16.16b, v19.16b, v19.16b, #8
    eor3 v3.16b, v3.16b, v30.16b, v16.16b
    ext v15.16b, v21.16b, v21.16b, #8
    ext v16.16b, v26.16b, v26.16b, #8
    eor3 v3.16b, v3.16b, v15.16b, v16.16b
    ext v15.16b, v31.16b, v31.16b, #8
    eor v3.16b, v3.16b, v15.16b
    eor3 v4.16b, v21.16b, v24.16b, v19.16b
    ext v15.16b, v4.16b, v4.16b, #8
    eor v4.16b, v4.16b, v15.16b
    ext v16.16b, v20.16b, v20.16b, #8
    eor3 v4.16b, v4.16b, v31.16b, v16.16b
    ext v15.16b, v22.16b, v22.16b, #8
    ext v16.16b, v27.16b, v27.16b, #8
    eor3 v4.16b, v4.16b, v15.16b, v16.16b
    eor v4.16b, v4.16b, v17.16b
    eor3 v5.16b, v22.16b, v25.16b, v20.16b
    ext v15.16b, v5.16b, v5.16b, #8
    eor v5.16b, v5.16b, v15.16b
    ext v15.16b, v17.16b, v17.16b, #8
    ext v16.16b, v21.16b, v21.16b, #8
    eor3 v5.16b, v5.16b, v15.16b, v16.16b
    ext v15.16b, v23.16b, v23.16b, #8
    ext v16.16b, v28.16b, v28.16b, #8
    eor3 v5.16b, v5.16b, v15.16b, v16.16b
    eor v5.16b, v5.16b, v18.16b
    eor3 v6.16b, v23.16b, v26.16b, v21.16b
    ext v15.16b, v6.16b, v6.16b, #8
    eor v6.16b, v6.16b, v15.16b
    ext v15.16b, v18.16b, v18.16b, #8
    ext v16.16b, v22.16b, v22.16b, #8
    eor3 v6.16b, v6.16b, v15.16b, v16.16b
    ext v15.16b, v24.16b, v24.16b, #8
    ext v16.16b, v29.16b, v29.16b, #8
    eor3 v6.16b, v6.16b, v15.16b, v16.16b
    eor v6.16b, v6.16b, v19.16b
    eor3 v7.16b, v24.16b, v27.16b, v22.16b
    ext v15.16b, v7.16b, v7.16b, #8
    eor v7.16b, v7.16b, v15.16b
    ext v15.16b, v19.16b, v19.16b, #8
    ext v16.16b, v23.16b, v23.16b, #8
    eor3 v7.16b, v7.16b, v15.16b, v16.16b
    ext v15.16b, v25.16b, v25.16b, #8
    ext v16.16b, v30.16b, v30.16b, #8
    eor3 v7.16b, v7.16b, v15.16b, v16.16b
    eor v7.16b, v7.16b, v20.16b
    eor3 v8.16b, v25.16b, v28.16b, v23.16b
    ext v15.16b, v8.16b, v8.16b, #8
    eor v8.16b, v8.16b, v15.16b
    ext v15.16b, v20.16b, v20.16b, #8
    ext v16.16b, v24.16b, v24.16b, #8
    eor3 v8.16b, v8.16b, v15.16b, v16.16b
    ext v15.16b, v26.16b, v26.16b, #8
    ext v16.16b, v31.16b, v31.16b, #8
    eor3 v8.16b, v8.16b, v15.16b, v16.16b
    eor v8.16b, v8.16b, v21.16b
    eor3 v9.16b, v26.16b, v29.16b, v24.16b
    ext v15.16b, v9.16b, v9.16b, #8
    eor v9.16b, v9.16b, v15.16b
    ext v15.16b, v21.16b, v21.16b, #8
    ext v16.16b, v25.16b, v25.16b, #8
    eor3 v9.16b, v9.16b, v15.16b, v16.16b
    ext v15.16b, v27.16b, v27.16b, #8
    eor3 v9.16b, v9.16b, v15.16b, v17.16b
    eor v9.16b, v9.16b, v22.16b
    eor3 v10.16b, v27.16b, v30.16b, v25.16b
    ext v15.16b, v10.16b, v10.16b, #8
    eor v10.16b, v10.16b, v15.16b
    ext v15.16b, v22.16b, v22.16b, #8
    ext v16.16b, v26.16b, v26.16b, #8
    eor3 v10.16b, v10.16b, v15.16b, v16.16b
    ext v15.16b, v28.16b, v28.16b, #8
    eor3 v10.16b, v10.16b, v15.16b, v18.16b
    eor v10.16b, v10.16b, v23.16b
    eor3 v11.16b, v28.16b, v31.16b, v26.16b
    ext v15.16b, v11.16b, v11.16b, #8
    eor v11.16b, v11.16b, v15.16b
    ext v15.16b, v23.16b, v23.16b, #8
    ext v16.16b, v27.16b, v27.16b, #8
    eor3 v11.16b, v11.16b, v15.16b, v16.16b
    ext v15.16b, v29.16b, v29.16b, #8
    eor3 v11.16b, v11.16b, v15.16b, v19.16b
    eor v11.16b, v11.16b, v24.16b
    eor3 v12.16b, v29.16b, v17.16b, v27.16b
    ext v15.16b, v12.16b, v12.16b, #8
    eor v12.16b, v12.16b, v15.16b
    ext v15.16b, v24.16b, v24.16b, #8
    ext v16.16b, v28.16b, v28.16b, #8
    eor3 v12.16b, v12.16b, v15.16b, v16.16b
    ext v15.16b, v30.16b, v30.16b, #8
    eor3 v12.16b, v12.16b, v15.16b, v20.16b
    eor v12.16b, v12.16b, v25.16b
    eor3 v13.16b, v30.16b, v18.16b, v28.16b
    ext v15.16b, v13.16b, v13.16b, #8
    eor v13.16b, v13.16b, v15.16b
    ext v15.16b, v25.16b, v25.16b, #8
    ext v16.16b, v29.16b, v29.16b, #8
    eor3 v13.16b, v13.16b, v15.16b, v16.16b
    ext v15.16b, v31.16b, v31.16b, #8
    eor3 v13.16b, v13.16b, v15.16b, v21.16b
    eor v13.16b, v13.16b, v26.16b
    eor3 v14.16b, v31.16b, v19.16b, v29.16b
    ext v15.16b, v14.16b, v14.16b, #8
    eor v14.16b, v14.16b, v15.16b
    ext v15.16b, v26.16b, v26.16b, #8
    ext v16.16b, v30.16b, v30.16b, #8
    eor3 v14.16b, v14.16b, v15.16b, v16.16b
    eor3 v14.16b, v14.16b, v17.16b, v22.16b
    eor v14.16b, v14.16b, v27.16b
    ldr d15, [x1], #8
    eor v0.16b, v0.16b, v15.16b
    DUET_L64 v0, 0
    shl v15.2d, v0.2d, #15
    sri v15.2d, v0.2d, #49
    ins v0.d[1], v15.d[1]
    DUET_L64 v1, 1
    shl v15.2d, v1.2d, #15
    sri v15.2d, v1.2d, #49
    ins v1.d[1], v15.d[1]
    DUET_L64 v2, 2
    shl v15.2d, v2.2d, #15
    sri v15.2d, v2.2d, #49
    ins v2.d[1], v15.d[1]
    DUET_L64 v3, 3
    shl v15.2d, v3.2d, #15
    sri v15.2d, v3.2d, #49
    ins v3.d[1], v15.d[1]
    DUET_L64 v4, 4
    shl v15.2d, v4.2d, #15
    sri v15.2d, v4.2d, #49
    ins v4.d[1], v15.d[1]
    DUET_L64 v5, 5
    shl v15.2d, v5.2d, #15
    sri v15.2d, v5.2d, #49
    ins v5.d[1], v15.d[1]
    DUET_L64 v6, 6
    shl v15.2d, v6.2d, #15
    sri v15.2d, v6.2d, #49
    ins v6.d[1], v15.d[1]
    DUET_L64 v7, 7
    shl v15.2d, v7.2d, #15
    sri v15.2d, v7.2d, #49
    ins v7.d[1], v15.d[1]
    DUET_L64 v8, 8
    shl v15.2d, v8.2d, #15
    sri v15.2d, v8.2d, #49
    ins v8.d[1], v15.d[1]
    DUET_L64 v9, 9
    shl v15.2d, v9.2d, #15
    sri v15.2d, v9.2d, #49
    ins v9.d[1], v15.d[1]
    DUET_L64 v10, 10
    shl v15.2d, v10.2d, #15
    sri v15.2d, v10.2d, #49
    ins v10.d[1], v15.d[1]
    DUET_L64 v11, 11
    shl v15.2d, v11.2d, #15
    sri v15.2d, v11.2d, #49
    ins v11.d[1], v15.d[1]
    DUET_L64 v12, 12
    shl v15.2d, v12.2d, #15
    sri v15.2d, v12.2d, #49
    ins v12.d[1], v15.d[1]
    DUET_L64 v13, 13
    shl v15.2d, v13.2d, #15
    sri v15.2d, v13.2d, #49
    ins v13.d[1], v15.d[1]
    DUET_L64 v14, 14
    shl v15.2d, v14.2d, #15
    sri v15.2d, v14.2d, #49
    ins v14.d[1], v15.d[1]
    subs w2, w2, #1
    cbnz x7, .Lduet1920_store_low
    cbz w2, .Lduet1920_store_low
.Lduet1920_round_b:
    mov v17.16b, v0.16b
    mov v18.16b, v1.16b
    mov v19.16b, v2.16b
    mov v20.16b, v3.16b
    mov v21.16b, v4.16b
    and v22.16b, v20.16b, v21.16b
    and v23.16b, v19.16b, v21.16b
    and v24.16b, v19.16b, v20.16b
    and v25.16b, v18.16b, v21.16b
    and v26.16b, v18.16b, v19.16b
    and v27.16b, v17.16b, v18.16b
    and v28.16b, v18.16b, v20.16b
    and v29.16b, v17.16b, v19.16b
    and v30.16b, v17.16b, v21.16b
    and v31.16b, v17.16b, v20.16b
    eor3 v16.16b, v17.16b, v22.16b, v23.16b
    eor3 v16.16b, v16.16b, v24.16b, v25.16b
    eor3 v16.16b, v16.16b, v26.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mvn v16.16b, v16.16b
    mov v0.16b, v16.16b
    eor3 v16.16b, v20.16b, v19.16b, v17.16b
    eor3 v16.16b, v16.16b, v23.16b, v24.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor v16.16b, v16.16b, v29.16b
    mvn v16.16b, v16.16b
    mov v1.16b, v16.16b
    eor3 v16.16b, v19.16b, v17.16b, v22.16b
    eor3 v16.16b, v16.16b, v23.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mov v2.16b, v16.16b
    eor3 v16.16b, v21.16b, v20.16b, v18.16b
    eor3 v16.16b, v16.16b, v17.16b, v26.16b
    eor3 v16.16b, v16.16b, v31.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mvn v16.16b, v16.16b
    mov v3.16b, v16.16b
    eor3 v16.16b, v18.16b, v17.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mov v4.16b, v16.16b
    mov v17.16b, v5.16b
    mov v18.16b, v6.16b
    mov v19.16b, v7.16b
    mov v20.16b, v8.16b
    mov v21.16b, v9.16b
    and v22.16b, v20.16b, v21.16b
    and v23.16b, v19.16b, v21.16b
    and v24.16b, v19.16b, v20.16b
    and v25.16b, v18.16b, v21.16b
    and v26.16b, v18.16b, v19.16b
    and v27.16b, v17.16b, v18.16b
    and v28.16b, v18.16b, v20.16b
    and v29.16b, v17.16b, v19.16b
    and v30.16b, v17.16b, v21.16b
    and v31.16b, v17.16b, v20.16b
    eor3 v16.16b, v17.16b, v22.16b, v23.16b
    eor3 v16.16b, v16.16b, v24.16b, v25.16b
    eor3 v16.16b, v16.16b, v26.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mvn v16.16b, v16.16b
    mov v5.16b, v16.16b
    eor3 v16.16b, v20.16b, v19.16b, v17.16b
    eor3 v16.16b, v16.16b, v23.16b, v24.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor v16.16b, v16.16b, v29.16b
    mvn v16.16b, v16.16b
    mov v6.16b, v16.16b
    eor3 v16.16b, v19.16b, v17.16b, v22.16b
    eor3 v16.16b, v16.16b, v23.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mov v7.16b, v16.16b
    eor3 v16.16b, v21.16b, v20.16b, v18.16b
    eor3 v16.16b, v16.16b, v17.16b, v26.16b
    eor3 v16.16b, v16.16b, v31.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mvn v16.16b, v16.16b
    mov v8.16b, v16.16b
    eor3 v16.16b, v18.16b, v17.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mov v9.16b, v16.16b
    mov v17.16b, v10.16b
    mov v18.16b, v11.16b
    mov v19.16b, v12.16b
    mov v20.16b, v13.16b
    mov v21.16b, v14.16b
    and v22.16b, v20.16b, v21.16b
    and v23.16b, v19.16b, v21.16b
    and v24.16b, v19.16b, v20.16b
    and v25.16b, v18.16b, v21.16b
    and v26.16b, v18.16b, v19.16b
    and v27.16b, v17.16b, v18.16b
    and v28.16b, v18.16b, v20.16b
    and v29.16b, v17.16b, v19.16b
    and v30.16b, v17.16b, v21.16b
    and v31.16b, v17.16b, v20.16b
    eor3 v16.16b, v17.16b, v22.16b, v23.16b
    eor3 v16.16b, v16.16b, v24.16b, v25.16b
    eor3 v16.16b, v16.16b, v26.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mvn v16.16b, v16.16b
    mov v10.16b, v16.16b
    eor3 v16.16b, v20.16b, v19.16b, v17.16b
    eor3 v16.16b, v16.16b, v23.16b, v24.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor v16.16b, v16.16b, v29.16b
    mvn v16.16b, v16.16b
    mov v11.16b, v16.16b
    eor3 v16.16b, v19.16b, v17.16b, v22.16b
    eor3 v16.16b, v16.16b, v23.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mov v12.16b, v16.16b
    eor3 v16.16b, v21.16b, v20.16b, v18.16b
    eor3 v16.16b, v16.16b, v17.16b, v26.16b
    eor3 v16.16b, v16.16b, v31.16b, v29.16b
    eor v16.16b, v16.16b, v27.16b
    mvn v16.16b, v16.16b
    mov v13.16b, v16.16b
    eor3 v16.16b, v18.16b, v17.16b, v25.16b
    eor3 v16.16b, v16.16b, v28.16b, v26.16b
    eor3 v16.16b, v16.16b, v30.16b, v27.16b
    eor3 v16.16b, v16.16b, v21.16b, v19.16b
    mov v14.16b, v16.16b
    eor3 v17.16b, v0.16b, v3.16b, v13.16b
    ext v15.16b, v17.16b, v17.16b, #8
    eor v17.16b, v17.16b, v15.16b
    eor3 v17.16b, v17.16b, v10.16b, v14.16b
    ext v15.16b, v1.16b, v1.16b, #8
    ext v16.16b, v6.16b, v6.16b, #8
    eor3 v17.16b, v17.16b, v15.16b, v16.16b
    ext v15.16b, v11.16b, v11.16b, #8
    eor v17.16b, v17.16b, v15.16b
    eor3 v18.16b, v1.16b, v4.16b, v14.16b
    ext v15.16b, v18.16b, v18.16b, #8
    eor v18.16b, v18.16b, v15.16b
    ext v16.16b, v0.16b, v0.16b, #8
    eor3 v18.16b, v18.16b, v11.16b, v16.16b
    ext v15.16b, v2.16b, v2.16b, #8
    ext v16.16b, v7.16b, v7.16b, #8
    eor3 v18.16b, v18.16b, v15.16b, v16.16b
    ext v15.16b, v12.16b, v12.16b, #8
    eor v18.16b, v18.16b, v15.16b
    eor3 v19.16b, v2.16b, v5.16b, v0.16b
    ext v15.16b, v19.16b, v19.16b, #8
    eor v19.16b, v19.16b, v15.16b
    ext v16.16b, v1.16b, v1.16b, #8
    eor3 v19.16b, v19.16b, v12.16b, v16.16b
    ext v15.16b, v3.16b, v3.16b, #8
    ext v16.16b, v8.16b, v8.16b, #8
    eor3 v19.16b, v19.16b, v15.16b, v16.16b
    ext v15.16b, v13.16b, v13.16b, #8
    eor v19.16b, v19.16b, v15.16b
    eor3 v20.16b, v3.16b, v6.16b, v1.16b
    ext v15.16b, v20.16b, v20.16b, #8
    eor v20.16b, v20.16b, v15.16b
    ext v16.16b, v2.16b, v2.16b, #8
    eor3 v20.16b, v20.16b, v13.16b, v16.16b
    ext v15.16b, v4.16b, v4.16b, #8
    ext v16.16b, v9.16b, v9.16b, #8
    eor3 v20.16b, v20.16b, v15.16b, v16.16b
    ext v15.16b, v14.16b, v14.16b, #8
    eor v20.16b, v20.16b, v15.16b
    eor3 v21.16b, v4.16b, v7.16b, v2.16b
    ext v15.16b, v21.16b, v21.16b, #8
    eor v21.16b, v21.16b, v15.16b
    ext v16.16b, v3.16b, v3.16b, #8
    eor3 v21.16b, v21.16b, v14.16b, v16.16b
    ext v15.16b, v5.16b, v5.16b, #8
    ext v16.16b, v10.16b, v10.16b, #8
    eor3 v21.16b, v21.16b, v15.16b, v16.16b
    eor v21.16b, v21.16b, v0.16b
    eor3 v22.16b, v5.16b, v8.16b, v3.16b
    ext v15.16b, v22.16b, v22.16b, #8
    eor v22.16b, v22.16b, v15.16b
    ext v15.16b, v0.16b, v0.16b, #8
    ext v16.16b, v4.16b, v4.16b, #8
    eor3 v22.16b, v22.16b, v15.16b, v16.16b
    ext v15.16b, v6.16b, v6.16b, #8
    ext v16.16b, v11.16b, v11.16b, #8
    eor3 v22.16b, v22.16b, v15.16b, v16.16b
    eor v22.16b, v22.16b, v1.16b
    eor3 v23.16b, v6.16b, v9.16b, v4.16b
    ext v15.16b, v23.16b, v23.16b, #8
    eor v23.16b, v23.16b, v15.16b
    ext v15.16b, v1.16b, v1.16b, #8
    ext v16.16b, v5.16b, v5.16b, #8
    eor3 v23.16b, v23.16b, v15.16b, v16.16b
    ext v15.16b, v7.16b, v7.16b, #8
    ext v16.16b, v12.16b, v12.16b, #8
    eor3 v23.16b, v23.16b, v15.16b, v16.16b
    eor v23.16b, v23.16b, v2.16b
    eor3 v24.16b, v7.16b, v10.16b, v5.16b
    ext v15.16b, v24.16b, v24.16b, #8
    eor v24.16b, v24.16b, v15.16b
    ext v15.16b, v2.16b, v2.16b, #8
    ext v16.16b, v6.16b, v6.16b, #8
    eor3 v24.16b, v24.16b, v15.16b, v16.16b
    ext v15.16b, v8.16b, v8.16b, #8
    ext v16.16b, v13.16b, v13.16b, #8
    eor3 v24.16b, v24.16b, v15.16b, v16.16b
    eor v24.16b, v24.16b, v3.16b
    eor3 v25.16b, v8.16b, v11.16b, v6.16b
    ext v15.16b, v25.16b, v25.16b, #8
    eor v25.16b, v25.16b, v15.16b
    ext v15.16b, v3.16b, v3.16b, #8
    ext v16.16b, v7.16b, v7.16b, #8
    eor3 v25.16b, v25.16b, v15.16b, v16.16b
    ext v15.16b, v9.16b, v9.16b, #8
    ext v16.16b, v14.16b, v14.16b, #8
    eor3 v25.16b, v25.16b, v15.16b, v16.16b
    eor v25.16b, v25.16b, v4.16b
    eor3 v26.16b, v9.16b, v12.16b, v7.16b
    ext v15.16b, v26.16b, v26.16b, #8
    eor v26.16b, v26.16b, v15.16b
    ext v15.16b, v4.16b, v4.16b, #8
    ext v16.16b, v8.16b, v8.16b, #8
    eor3 v26.16b, v26.16b, v15.16b, v16.16b
    ext v15.16b, v10.16b, v10.16b, #8
    eor3 v26.16b, v26.16b, v15.16b, v0.16b
    eor v26.16b, v26.16b, v5.16b
    eor3 v27.16b, v10.16b, v13.16b, v8.16b
    ext v15.16b, v27.16b, v27.16b, #8
    eor v27.16b, v27.16b, v15.16b
    ext v15.16b, v5.16b, v5.16b, #8
    ext v16.16b, v9.16b, v9.16b, #8
    eor3 v27.16b, v27.16b, v15.16b, v16.16b
    ext v15.16b, v11.16b, v11.16b, #8
    eor3 v27.16b, v27.16b, v15.16b, v1.16b
    eor v27.16b, v27.16b, v6.16b
    eor3 v28.16b, v11.16b, v14.16b, v9.16b
    ext v15.16b, v28.16b, v28.16b, #8
    eor v28.16b, v28.16b, v15.16b
    ext v15.16b, v6.16b, v6.16b, #8
    ext v16.16b, v10.16b, v10.16b, #8
    eor3 v28.16b, v28.16b, v15.16b, v16.16b
    ext v15.16b, v12.16b, v12.16b, #8
    eor3 v28.16b, v28.16b, v15.16b, v2.16b
    eor v28.16b, v28.16b, v7.16b
    eor3 v29.16b, v12.16b, v0.16b, v10.16b
    ext v15.16b, v29.16b, v29.16b, #8
    eor v29.16b, v29.16b, v15.16b
    ext v15.16b, v7.16b, v7.16b, #8
    ext v16.16b, v11.16b, v11.16b, #8
    eor3 v29.16b, v29.16b, v15.16b, v16.16b
    ext v15.16b, v13.16b, v13.16b, #8
    eor3 v29.16b, v29.16b, v15.16b, v3.16b
    eor v29.16b, v29.16b, v8.16b
    eor3 v30.16b, v13.16b, v1.16b, v11.16b
    ext v15.16b, v30.16b, v30.16b, #8
    eor v30.16b, v30.16b, v15.16b
    ext v15.16b, v8.16b, v8.16b, #8
    ext v16.16b, v12.16b, v12.16b, #8
    eor3 v30.16b, v30.16b, v15.16b, v16.16b
    ext v15.16b, v14.16b, v14.16b, #8
    eor3 v30.16b, v30.16b, v15.16b, v4.16b
    eor v30.16b, v30.16b, v9.16b
    eor3 v31.16b, v14.16b, v2.16b, v12.16b
    ext v15.16b, v31.16b, v31.16b, #8
    eor v31.16b, v31.16b, v15.16b
    ext v15.16b, v9.16b, v9.16b, #8
    ext v16.16b, v13.16b, v13.16b, #8
    eor3 v31.16b, v31.16b, v15.16b, v16.16b
    eor3 v31.16b, v31.16b, v0.16b, v5.16b
    eor v31.16b, v31.16b, v10.16b
    ldr d15, [x1], #8
    eor v17.16b, v17.16b, v15.16b
    DUET_L64 v17, 0
    shl v15.2d, v17.2d, #15
    sri v15.2d, v17.2d, #49
    ins v17.d[1], v15.d[1]
    DUET_L64 v18, 1
    shl v15.2d, v18.2d, #15
    sri v15.2d, v18.2d, #49
    ins v18.d[1], v15.d[1]
    DUET_L64 v19, 2
    shl v15.2d, v19.2d, #15
    sri v15.2d, v19.2d, #49
    ins v19.d[1], v15.d[1]
    DUET_L64 v20, 3
    shl v15.2d, v20.2d, #15
    sri v15.2d, v20.2d, #49
    ins v20.d[1], v15.d[1]
    DUET_L64 v21, 4
    shl v15.2d, v21.2d, #15
    sri v15.2d, v21.2d, #49
    ins v21.d[1], v15.d[1]
    DUET_L64 v22, 5
    shl v15.2d, v22.2d, #15
    sri v15.2d, v22.2d, #49
    ins v22.d[1], v15.d[1]
    DUET_L64 v23, 6
    shl v15.2d, v23.2d, #15
    sri v15.2d, v23.2d, #49
    ins v23.d[1], v15.d[1]
    DUET_L64 v24, 7
    shl v15.2d, v24.2d, #15
    sri v15.2d, v24.2d, #49
    ins v24.d[1], v15.d[1]
    DUET_L64 v25, 8
    shl v15.2d, v25.2d, #15
    sri v15.2d, v25.2d, #49
    ins v25.d[1], v15.d[1]
    DUET_L64 v26, 9
    shl v15.2d, v26.2d, #15
    sri v15.2d, v26.2d, #49
    ins v26.d[1], v15.d[1]
    DUET_L64 v27, 10
    shl v15.2d, v27.2d, #15
    sri v15.2d, v27.2d, #49
    ins v27.d[1], v15.d[1]
    DUET_L64 v28, 11
    shl v15.2d, v28.2d, #15
    sri v15.2d, v28.2d, #49
    ins v28.d[1], v15.d[1]
    DUET_L64 v29, 12
    shl v15.2d, v29.2d, #15
    sri v15.2d, v29.2d, #49
    ins v29.d[1], v15.d[1]
    DUET_L64 v30, 13
    shl v15.2d, v30.2d, #15
    sri v15.2d, v30.2d, #49
    ins v30.d[1], v15.d[1]
    DUET_L64 v31, 14
    shl v15.2d, v31.2d, #15
    sri v15.2d, v31.2d, #49
    ins v31.d[1], v15.d[1]
    subs w2, w2, #1
    cbnz x7, .Lduet1920_store
    b.ne .Lduet1920_round
.Lduet1920_store:
    str d17, [x0, #0]
    umov x3, v17.d[1]
    str x3, [x0, #120]
    str d18, [x0, #8]
    umov x3, v18.d[1]
    str x3, [x0, #128]
    str d19, [x0, #16]
    umov x3, v19.d[1]
    str x3, [x0, #136]
    str d20, [x0, #24]
    umov x3, v20.d[1]
    str x3, [x0, #144]
    str d21, [x0, #32]
    umov x3, v21.d[1]
    str x3, [x0, #152]
    str d22, [x0, #40]
    umov x3, v22.d[1]
    str x3, [x0, #160]
    str d23, [x0, #48]
    umov x3, v23.d[1]
    str x3, [x0, #168]
    str d24, [x0, #56]
    umov x3, v24.d[1]
    str x3, [x0, #176]
    str d25, [x0, #64]
    umov x3, v25.d[1]
    str x3, [x0, #184]
    str d26, [x0, #72]
    umov x3, v26.d[1]
    str x3, [x0, #192]
    str d27, [x0, #80]
    umov x3, v27.d[1]
    str x3, [x0, #200]
    str d28, [x0, #88]
    umov x3, v28.d[1]
    str x3, [x0, #208]
    str d29, [x0, #96]
    umov x3, v29.d[1]
    str x3, [x0, #216]
    str d30, [x0, #104]
    umov x3, v30.d[1]
    str x3, [x0, #224]
    str d31, [x0, #112]
    umov x3, v31.d[1]
    str x3, [x0, #232]
    cbnz w2, .Lduet1920_round
.Lduet1920_epilogue:
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
.Lduet1920_return:
    ret
.Lduet1920_store_low:
    str d0, [x0, #0]
    umov x3, v0.d[1]
    str x3, [x0, #120]
    str d1, [x0, #8]
    umov x3, v1.d[1]
    str x3, [x0, #128]
    str d2, [x0, #16]
    umov x3, v2.d[1]
    str x3, [x0, #136]
    str d3, [x0, #24]
    umov x3, v3.d[1]
    str x3, [x0, #144]
    str d4, [x0, #32]
    umov x3, v4.d[1]
    str x3, [x0, #152]
    str d5, [x0, #40]
    umov x3, v5.d[1]
    str x3, [x0, #160]
    str d6, [x0, #48]
    umov x3, v6.d[1]
    str x3, [x0, #168]
    str d7, [x0, #56]
    umov x3, v7.d[1]
    str x3, [x0, #176]
    str d8, [x0, #64]
    umov x3, v8.d[1]
    str x3, [x0, #184]
    str d9, [x0, #72]
    umov x3, v9.d[1]
    str x3, [x0, #192]
    str d10, [x0, #80]
    umov x3, v10.d[1]
    str x3, [x0, #200]
    str d11, [x0, #88]
    umov x3, v11.d[1]
    str x3, [x0, #208]
    str d12, [x0, #96]
    umov x3, v12.d[1]
    str x3, [x0, #216]
    str d13, [x0, #104]
    umov x3, v13.d[1]
    str x3, [x0, #224]
    str d14, [x0, #112]
    umov x3, v14.d[1]
    str x3, [x0, #232]
    cbnz w2, .Lduet1920_round_b
    b .Lduet1920_epilogue
