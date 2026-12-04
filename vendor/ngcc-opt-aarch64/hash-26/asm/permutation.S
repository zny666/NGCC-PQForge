/* Generated fixed instruction schedule; materializer stays in external cache. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text

.p2align 4
.globl SYM(pqf_chime_permute)
SYM(pqf_chime_permute):
    cmp w1, #0
    b.le L_chime_ret
#ifdef __APPLE__
    adrp x4, L_chime_rc@PAGE
    add x4, x4, L_chime_rc@PAGEOFF
#else
    adrp x4, L_chime_rc
    add x4, x4, :lo12:L_chime_rc
#endif
    eor v31.16b, v31.16b, v31.16b
    ldp q0, q1, [x0, #0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q16, q17, [x0, #128]
    ldp q18, q19, [x0, #160]
L_chime_phase0:
    ext v22.16b, v18.16b, v18.16b, #4
    eor v4.16b, v4.16b, v2.16b
    xar v21.2d, v0.2d, v31.2d, #35
    xar v20.2d, v2.2d, v31.2d, #33
    eor3 v6.16b, v6.16b, v20.16b, v22.16b
    xar v20.2d, v0.2d, v31.2d, #51
    eor v18.16b, v18.16b, v20.16b
    eor3 v16.16b, v16.16b, v6.16b, v21.16b
    ext v22.16b, v19.16b, v19.16b, #4
    eor v5.16b, v5.16b, v3.16b
    xar v21.2d, v1.2d, v31.2d, #35
    xar v20.2d, v3.2d, v31.2d, #33
    eor3 v7.16b, v7.16b, v20.16b, v22.16b
    xar v20.2d, v1.2d, v31.2d, #51
    eor v19.16b, v19.16b, v20.16b
    eor3 v17.16b, v17.16b, v7.16b, v21.16b
    ext v23.16b, v1.16b, v0.16b, #8
    ext v1.16b, v0.16b, v1.16b, #8
    ext v20.16b, v16.16b, v16.16b, #8
    eor v23.16b, v23.16b, v20.16b
    ext v21.16b, v6.16b, v6.16b, #4
    ext v20.16b, v4.16b, v4.16b, #4
    eor v3.16b, v3.16b, v20.16b
    shl v20.2d, v23.2d, #7
    eor v6.16b, v6.16b, v20.16b
    ushr v20.2d, v3.2d, #5
    eor3 v18.16b, v18.16b, v21.16b, v20.16b
    ext v20.16b, v17.16b, v17.16b, #8
    eor v1.16b, v1.16b, v20.16b
    ext v21.16b, v7.16b, v7.16b, #4
    ext v20.16b, v5.16b, v5.16b, #4
    eor v2.16b, v2.16b, v20.16b
    shl v20.2d, v1.2d, #7
    eor v7.16b, v7.16b, v20.16b
    ushr v20.2d, v2.2d, #5
    eor3 v19.16b, v19.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v23.16b, v23.16b, v20.16b
    eor v1.16b, v1.16b, v20.16b
    bcax v0.16b, v23.16b, v16.16b, v4.16b
    bcax v24.16b, v4.16b, v23.16b, v16.16b
    bcax v25.16b, v16.16b, v4.16b, v23.16b
    bcax v4.16b, v1.16b, v17.16b, v5.16b
    bcax v16.16b, v5.16b, v1.16b, v17.16b
    bcax v23.16b, v17.16b, v5.16b, v1.16b
    bcax v1.16b, v3.16b, v18.16b, v6.16b
    bcax v5.16b, v6.16b, v3.16b, v18.16b
    bcax v17.16b, v18.16b, v6.16b, v3.16b
    bcax v3.16b, v2.16b, v19.16b, v7.16b
    bcax v6.16b, v7.16b, v2.16b, v19.16b
    bcax v18.16b, v19.16b, v7.16b, v2.16b
    subs w1, w1, #1
    b.eq L_chime_exit0
L_chime_phase1:
    ext v22.16b, v25.16b, v25.16b, #4
    eor v1.16b, v1.16b, v0.16b
    xar v21.2d, v17.2d, v31.2d, #35
    xar v20.2d, v0.2d, v31.2d, #33
    eor3 v24.16b, v24.16b, v20.16b, v22.16b
    xar v20.2d, v17.2d, v31.2d, #51
    eor v25.16b, v25.16b, v20.16b
    eor3 v5.16b, v5.16b, v24.16b, v21.16b
    ext v22.16b, v23.16b, v23.16b, #4
    eor v3.16b, v3.16b, v4.16b
    xar v21.2d, v18.2d, v31.2d, #35
    xar v20.2d, v4.2d, v31.2d, #33
    eor3 v16.16b, v16.16b, v20.16b, v22.16b
    xar v20.2d, v18.2d, v31.2d, #51
    eor v23.16b, v23.16b, v20.16b
    eor3 v6.16b, v6.16b, v16.16b, v21.16b
    ext v2.16b, v18.16b, v17.16b, #8
    ext v18.16b, v17.16b, v18.16b, #8
    ext v20.16b, v5.16b, v5.16b, #8
    eor v2.16b, v2.16b, v20.16b
    ext v21.16b, v24.16b, v24.16b, #4
    ext v20.16b, v1.16b, v1.16b, #4
    eor v4.16b, v4.16b, v20.16b
    shl v20.2d, v2.2d, #7
    eor v24.16b, v24.16b, v20.16b
    ushr v20.2d, v4.2d, #5
    eor3 v25.16b, v25.16b, v21.16b, v20.16b
    ext v20.16b, v6.16b, v6.16b, #8
    eor v18.16b, v18.16b, v20.16b
    ext v21.16b, v16.16b, v16.16b, #4
    ext v20.16b, v3.16b, v3.16b, #4
    eor v0.16b, v0.16b, v20.16b
    shl v20.2d, v18.2d, #7
    eor v16.16b, v16.16b, v20.16b
    ushr v20.2d, v0.2d, #5
    eor3 v23.16b, v23.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v2.16b, v2.16b, v20.16b
    eor v18.16b, v18.16b, v20.16b
    bcax v7.16b, v2.16b, v25.16b, v24.16b
    bcax v17.16b, v24.16b, v2.16b, v25.16b
    bcax v19.16b, v25.16b, v24.16b, v2.16b
    bcax v2.16b, v18.16b, v23.16b, v16.16b
    bcax v24.16b, v16.16b, v18.16b, v23.16b
    bcax v25.16b, v23.16b, v16.16b, v18.16b
    bcax v16.16b, v4.16b, v5.16b, v1.16b
    bcax v18.16b, v1.16b, v4.16b, v5.16b
    bcax v23.16b, v5.16b, v1.16b, v4.16b
    bcax v1.16b, v0.16b, v6.16b, v3.16b
    bcax v4.16b, v3.16b, v0.16b, v6.16b
    bcax v5.16b, v6.16b, v3.16b, v0.16b
    subs w1, w1, #1
    b.eq L_chime_exit1
L_chime_phase2:
    ext v22.16b, v23.16b, v23.16b, #4
    eor v16.16b, v16.16b, v7.16b
    xar v21.2d, v19.2d, v31.2d, #35
    xar v20.2d, v7.2d, v31.2d, #33
    eor3 v18.16b, v18.16b, v20.16b, v22.16b
    xar v20.2d, v19.2d, v31.2d, #51
    eor v23.16b, v23.16b, v20.16b
    eor3 v17.16b, v17.16b, v18.16b, v21.16b
    ext v22.16b, v5.16b, v5.16b, #4
    eor v1.16b, v1.16b, v2.16b
    xar v21.2d, v25.2d, v31.2d, #35
    xar v20.2d, v2.2d, v31.2d, #33
    eor3 v4.16b, v4.16b, v20.16b, v22.16b
    xar v20.2d, v25.2d, v31.2d, #51
    eor v5.16b, v5.16b, v20.16b
    eor3 v24.16b, v24.16b, v4.16b, v21.16b
    ext v0.16b, v25.16b, v19.16b, #8
    ext v25.16b, v19.16b, v25.16b, #8
    ext v20.16b, v17.16b, v17.16b, #8
    eor v0.16b, v0.16b, v20.16b
    ext v21.16b, v18.16b, v18.16b, #4
    ext v20.16b, v16.16b, v16.16b, #4
    eor v2.16b, v2.16b, v20.16b
    shl v20.2d, v0.2d, #7
    eor v18.16b, v18.16b, v20.16b
    ushr v20.2d, v2.2d, #5
    eor3 v23.16b, v23.16b, v21.16b, v20.16b
    ext v20.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v20.16b
    ext v21.16b, v4.16b, v4.16b, #4
    ext v20.16b, v1.16b, v1.16b, #4
    eor v7.16b, v7.16b, v20.16b
    shl v20.2d, v25.2d, #7
    eor v4.16b, v4.16b, v20.16b
    ushr v20.2d, v7.2d, #5
    eor3 v5.16b, v5.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v0.16b, v0.16b, v20.16b
    eor v25.16b, v25.16b, v20.16b
    bcax v3.16b, v0.16b, v17.16b, v16.16b
    bcax v6.16b, v16.16b, v0.16b, v17.16b
    bcax v19.16b, v17.16b, v16.16b, v0.16b
    bcax v0.16b, v25.16b, v24.16b, v1.16b
    bcax v16.16b, v1.16b, v25.16b, v24.16b
    bcax v17.16b, v24.16b, v1.16b, v25.16b
    bcax v1.16b, v2.16b, v23.16b, v18.16b
    bcax v24.16b, v18.16b, v2.16b, v23.16b
    bcax v25.16b, v23.16b, v18.16b, v2.16b
    bcax v2.16b, v7.16b, v5.16b, v4.16b
    bcax v18.16b, v4.16b, v7.16b, v5.16b
    bcax v23.16b, v5.16b, v4.16b, v7.16b
    subs w1, w1, #1
    b.eq L_chime_exit2
L_chime_phase3:
    ext v22.16b, v19.16b, v19.16b, #4
    eor v1.16b, v1.16b, v3.16b
    xar v21.2d, v25.2d, v31.2d, #35
    xar v20.2d, v3.2d, v31.2d, #33
    eor3 v6.16b, v6.16b, v20.16b, v22.16b
    xar v20.2d, v25.2d, v31.2d, #51
    eor v19.16b, v19.16b, v20.16b
    eor3 v24.16b, v24.16b, v6.16b, v21.16b
    ext v22.16b, v17.16b, v17.16b, #4
    eor v2.16b, v2.16b, v0.16b
    xar v21.2d, v23.2d, v31.2d, #35
    xar v20.2d, v0.2d, v31.2d, #33
    eor3 v16.16b, v16.16b, v20.16b, v22.16b
    xar v20.2d, v23.2d, v31.2d, #51
    eor v17.16b, v17.16b, v20.16b
    eor3 v18.16b, v18.16b, v16.16b, v21.16b
    ext v4.16b, v23.16b, v25.16b, #8
    ext v23.16b, v25.16b, v23.16b, #8
    ext v20.16b, v24.16b, v24.16b, #8
    eor v4.16b, v4.16b, v20.16b
    ext v21.16b, v6.16b, v6.16b, #4
    ext v20.16b, v1.16b, v1.16b, #4
    eor v0.16b, v0.16b, v20.16b
    shl v20.2d, v4.2d, #7
    eor v6.16b, v6.16b, v20.16b
    ushr v20.2d, v0.2d, #5
    eor3 v19.16b, v19.16b, v21.16b, v20.16b
    ext v20.16b, v18.16b, v18.16b, #8
    eor v23.16b, v23.16b, v20.16b
    ext v21.16b, v16.16b, v16.16b, #4
    ext v20.16b, v2.16b, v2.16b, #4
    eor v3.16b, v3.16b, v20.16b
    shl v20.2d, v23.2d, #7
    eor v16.16b, v16.16b, v20.16b
    ushr v20.2d, v3.2d, #5
    eor3 v17.16b, v17.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v4.16b, v4.16b, v20.16b
    eor v23.16b, v23.16b, v20.16b
    bcax v5.16b, v4.16b, v19.16b, v6.16b
    bcax v7.16b, v6.16b, v4.16b, v19.16b
    bcax v25.16b, v19.16b, v6.16b, v4.16b
    bcax v4.16b, v23.16b, v17.16b, v16.16b
    bcax v6.16b, v16.16b, v23.16b, v17.16b
    bcax v19.16b, v17.16b, v16.16b, v23.16b
    bcax v16.16b, v0.16b, v24.16b, v1.16b
    bcax v17.16b, v1.16b, v0.16b, v24.16b
    bcax v23.16b, v24.16b, v1.16b, v0.16b
    bcax v0.16b, v3.16b, v18.16b, v2.16b
    bcax v1.16b, v2.16b, v3.16b, v18.16b
    bcax v24.16b, v18.16b, v2.16b, v3.16b
    subs w1, w1, #1
    b.eq L_chime_exit3
L_chime_phase4:
    ext v22.16b, v5.16b, v5.16b, #4
    eor v7.16b, v7.16b, v17.16b
    xar v21.2d, v16.2d, v31.2d, #35
    xar v20.2d, v17.2d, v31.2d, #33
    eor3 v23.16b, v23.16b, v20.16b, v22.16b
    xar v20.2d, v16.2d, v31.2d, #51
    eor v5.16b, v5.16b, v20.16b
    eor3 v25.16b, v25.16b, v23.16b, v21.16b
    ext v22.16b, v4.16b, v4.16b, #4
    eor v6.16b, v6.16b, v1.16b
    xar v21.2d, v0.2d, v31.2d, #35
    xar v20.2d, v1.2d, v31.2d, #33
    eor3 v24.16b, v24.16b, v20.16b, v22.16b
    xar v20.2d, v0.2d, v31.2d, #51
    eor v4.16b, v4.16b, v20.16b
    eor3 v19.16b, v19.16b, v24.16b, v21.16b
    ext v2.16b, v0.16b, v16.16b, #8
    ext v0.16b, v16.16b, v0.16b, #8
    ext v20.16b, v25.16b, v25.16b, #8
    eor v2.16b, v2.16b, v20.16b
    ext v21.16b, v23.16b, v23.16b, #4
    ext v20.16b, v7.16b, v7.16b, #4
    eor v1.16b, v1.16b, v20.16b
    shl v20.2d, v2.2d, #7
    eor v23.16b, v23.16b, v20.16b
    ushr v20.2d, v1.2d, #5
    eor3 v5.16b, v5.16b, v21.16b, v20.16b
    ext v20.16b, v19.16b, v19.16b, #8
    eor v0.16b, v0.16b, v20.16b
    ext v21.16b, v24.16b, v24.16b, #4
    ext v20.16b, v6.16b, v6.16b, #4
    eor v17.16b, v17.16b, v20.16b
    shl v20.2d, v0.2d, #7
    eor v24.16b, v24.16b, v20.16b
    ushr v20.2d, v17.2d, #5
    eor3 v4.16b, v4.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v2.16b, v2.16b, v20.16b
    eor v0.16b, v0.16b, v20.16b
    bcax v3.16b, v2.16b, v25.16b, v7.16b
    bcax v16.16b, v7.16b, v2.16b, v25.16b
    bcax v18.16b, v25.16b, v7.16b, v2.16b
    bcax v2.16b, v0.16b, v19.16b, v6.16b
    bcax v7.16b, v6.16b, v0.16b, v19.16b
    bcax v25.16b, v19.16b, v6.16b, v0.16b
    bcax v0.16b, v1.16b, v5.16b, v23.16b
    bcax v6.16b, v23.16b, v1.16b, v5.16b
    bcax v19.16b, v5.16b, v23.16b, v1.16b
    bcax v1.16b, v17.16b, v4.16b, v24.16b
    bcax v5.16b, v24.16b, v17.16b, v4.16b
    bcax v23.16b, v4.16b, v24.16b, v17.16b
    subs w1, w1, #1
    b.eq L_chime_exit4
L_chime_phase5:
    ext v22.16b, v3.16b, v3.16b, #4
    eor v6.16b, v6.16b, v16.16b
    xar v21.2d, v0.2d, v31.2d, #35
    xar v20.2d, v16.2d, v31.2d, #33
    eor3 v18.16b, v18.16b, v20.16b, v22.16b
    xar v20.2d, v0.2d, v31.2d, #51
    eor v3.16b, v3.16b, v20.16b
    eor3 v19.16b, v19.16b, v18.16b, v21.16b
    ext v22.16b, v2.16b, v2.16b, #4
    eor v5.16b, v5.16b, v7.16b
    xar v21.2d, v1.2d, v31.2d, #35
    xar v20.2d, v7.2d, v31.2d, #33
    eor3 v25.16b, v25.16b, v20.16b, v22.16b
    xar v20.2d, v1.2d, v31.2d, #51
    eor v2.16b, v2.16b, v20.16b
    eor3 v23.16b, v23.16b, v25.16b, v21.16b
    ext v4.16b, v1.16b, v0.16b, #8
    ext v1.16b, v0.16b, v1.16b, #8
    ext v20.16b, v19.16b, v19.16b, #8
    eor v4.16b, v4.16b, v20.16b
    ext v21.16b, v18.16b, v18.16b, #4
    ext v20.16b, v6.16b, v6.16b, #4
    eor v7.16b, v7.16b, v20.16b
    shl v20.2d, v4.2d, #7
    eor v18.16b, v18.16b, v20.16b
    ushr v20.2d, v7.2d, #5
    eor3 v3.16b, v3.16b, v21.16b, v20.16b
    ext v20.16b, v23.16b, v23.16b, #8
    eor v1.16b, v1.16b, v20.16b
    ext v21.16b, v25.16b, v25.16b, #4
    ext v20.16b, v5.16b, v5.16b, #4
    eor v16.16b, v16.16b, v20.16b
    shl v20.2d, v1.2d, #7
    eor v25.16b, v25.16b, v20.16b
    ushr v20.2d, v16.2d, #5
    eor3 v2.16b, v2.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v4.16b, v4.16b, v20.16b
    eor v1.16b, v1.16b, v20.16b
    bcax v0.16b, v4.16b, v3.16b, v18.16b
    bcax v17.16b, v18.16b, v4.16b, v3.16b
    bcax v24.16b, v3.16b, v18.16b, v4.16b
    bcax v3.16b, v1.16b, v2.16b, v25.16b
    bcax v4.16b, v25.16b, v1.16b, v2.16b
    bcax v18.16b, v2.16b, v25.16b, v1.16b
    bcax v1.16b, v7.16b, v19.16b, v6.16b
    bcax v2.16b, v6.16b, v7.16b, v19.16b
    bcax v25.16b, v19.16b, v6.16b, v7.16b
    bcax v6.16b, v16.16b, v23.16b, v5.16b
    bcax v7.16b, v5.16b, v16.16b, v23.16b
    bcax v19.16b, v23.16b, v5.16b, v16.16b
    subs w1, w1, #1
    b.eq L_chime_exit5
L_chime_phase6:
    ext v22.16b, v0.16b, v0.16b, #4
    eor v17.16b, v17.16b, v2.16b
    xar v21.2d, v1.2d, v31.2d, #35
    xar v20.2d, v2.2d, v31.2d, #33
    eor3 v25.16b, v25.16b, v20.16b, v22.16b
    xar v20.2d, v1.2d, v31.2d, #51
    eor v0.16b, v0.16b, v20.16b
    eor3 v24.16b, v24.16b, v25.16b, v21.16b
    ext v22.16b, v3.16b, v3.16b, #4
    eor v4.16b, v4.16b, v7.16b
    xar v21.2d, v6.2d, v31.2d, #35
    xar v20.2d, v7.2d, v31.2d, #33
    eor3 v19.16b, v19.16b, v20.16b, v22.16b
    xar v20.2d, v6.2d, v31.2d, #51
    eor v3.16b, v3.16b, v20.16b
    eor3 v18.16b, v18.16b, v19.16b, v21.16b
    ext v5.16b, v6.16b, v1.16b, #8
    ext v6.16b, v1.16b, v6.16b, #8
    ext v20.16b, v24.16b, v24.16b, #8
    eor v5.16b, v5.16b, v20.16b
    ext v21.16b, v25.16b, v25.16b, #4
    ext v20.16b, v17.16b, v17.16b, #4
    eor v7.16b, v7.16b, v20.16b
    shl v20.2d, v5.2d, #7
    eor v25.16b, v25.16b, v20.16b
    ushr v20.2d, v7.2d, #5
    eor3 v0.16b, v0.16b, v21.16b, v20.16b
    ext v20.16b, v18.16b, v18.16b, #8
    eor v6.16b, v6.16b, v20.16b
    ext v21.16b, v19.16b, v19.16b, #4
    ext v20.16b, v4.16b, v4.16b, #4
    eor v2.16b, v2.16b, v20.16b
    shl v20.2d, v6.2d, #7
    eor v19.16b, v19.16b, v20.16b
    ushr v20.2d, v2.2d, #5
    eor3 v3.16b, v3.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v5.16b, v5.16b, v20.16b
    eor v6.16b, v6.16b, v20.16b
    bcax v1.16b, v5.16b, v24.16b, v17.16b
    bcax v16.16b, v17.16b, v5.16b, v24.16b
    bcax v23.16b, v24.16b, v17.16b, v5.16b
    bcax v5.16b, v6.16b, v18.16b, v4.16b
    bcax v17.16b, v4.16b, v6.16b, v18.16b
    bcax v24.16b, v18.16b, v4.16b, v6.16b
    bcax v4.16b, v7.16b, v0.16b, v25.16b
    bcax v6.16b, v25.16b, v7.16b, v0.16b
    bcax v18.16b, v0.16b, v25.16b, v7.16b
    bcax v0.16b, v2.16b, v3.16b, v19.16b
    bcax v7.16b, v19.16b, v2.16b, v3.16b
    bcax v25.16b, v3.16b, v19.16b, v2.16b
    subs w1, w1, #1
    b.eq L_chime_exit6
L_chime_phase7:
    ext v22.16b, v23.16b, v23.16b, #4
    eor v4.16b, v4.16b, v1.16b
    xar v21.2d, v18.2d, v31.2d, #35
    xar v20.2d, v1.2d, v31.2d, #33
    eor3 v16.16b, v16.16b, v20.16b, v22.16b
    xar v20.2d, v18.2d, v31.2d, #51
    eor v23.16b, v23.16b, v20.16b
    eor3 v6.16b, v6.16b, v16.16b, v21.16b
    ext v22.16b, v24.16b, v24.16b, #4
    eor v0.16b, v0.16b, v5.16b
    xar v21.2d, v25.2d, v31.2d, #35
    xar v20.2d, v5.2d, v31.2d, #33
    eor3 v17.16b, v17.16b, v20.16b, v22.16b
    xar v20.2d, v25.2d, v31.2d, #51
    eor v24.16b, v24.16b, v20.16b
    eor3 v7.16b, v7.16b, v17.16b, v21.16b
    ext v2.16b, v25.16b, v18.16b, #8
    ext v25.16b, v18.16b, v25.16b, #8
    ext v20.16b, v6.16b, v6.16b, #8
    eor v2.16b, v2.16b, v20.16b
    ext v21.16b, v16.16b, v16.16b, #4
    ext v20.16b, v4.16b, v4.16b, #4
    eor v5.16b, v5.16b, v20.16b
    shl v20.2d, v2.2d, #7
    eor v16.16b, v16.16b, v20.16b
    ushr v20.2d, v5.2d, #5
    eor3 v23.16b, v23.16b, v21.16b, v20.16b
    ext v20.16b, v7.16b, v7.16b, #8
    eor v25.16b, v25.16b, v20.16b
    ext v21.16b, v17.16b, v17.16b, #4
    ext v20.16b, v0.16b, v0.16b, #4
    eor v1.16b, v1.16b, v20.16b
    shl v20.2d, v25.2d, #7
    eor v17.16b, v17.16b, v20.16b
    ushr v20.2d, v1.2d, #5
    eor3 v24.16b, v24.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v2.16b, v2.16b, v20.16b
    eor v25.16b, v25.16b, v20.16b
    bcax v3.16b, v2.16b, v23.16b, v16.16b
    bcax v18.16b, v16.16b, v2.16b, v23.16b
    bcax v19.16b, v23.16b, v16.16b, v2.16b
    bcax v2.16b, v25.16b, v24.16b, v17.16b
    bcax v16.16b, v17.16b, v25.16b, v24.16b
    bcax v23.16b, v24.16b, v17.16b, v25.16b
    bcax v17.16b, v5.16b, v6.16b, v4.16b
    bcax v24.16b, v4.16b, v5.16b, v6.16b
    bcax v25.16b, v6.16b, v4.16b, v5.16b
    bcax v4.16b, v1.16b, v7.16b, v0.16b
    bcax v5.16b, v0.16b, v1.16b, v7.16b
    bcax v6.16b, v7.16b, v0.16b, v1.16b
    subs w1, w1, #1
    b.eq L_chime_exit7
L_chime_phase8:
    ext v22.16b, v25.16b, v25.16b, #4
    eor v17.16b, v17.16b, v3.16b
    xar v21.2d, v19.2d, v31.2d, #35
    xar v20.2d, v3.2d, v31.2d, #33
    eor3 v24.16b, v24.16b, v20.16b, v22.16b
    xar v20.2d, v19.2d, v31.2d, #51
    eor v25.16b, v25.16b, v20.16b
    eor3 v18.16b, v18.16b, v24.16b, v21.16b
    ext v22.16b, v6.16b, v6.16b, #4
    eor v4.16b, v4.16b, v2.16b
    xar v21.2d, v23.2d, v31.2d, #35
    xar v20.2d, v2.2d, v31.2d, #33
    eor3 v5.16b, v5.16b, v20.16b, v22.16b
    xar v20.2d, v23.2d, v31.2d, #51
    eor v6.16b, v6.16b, v20.16b
    eor3 v16.16b, v16.16b, v5.16b, v21.16b
    ext v0.16b, v23.16b, v19.16b, #8
    ext v23.16b, v19.16b, v23.16b, #8
    ext v20.16b, v18.16b, v18.16b, #8
    eor v0.16b, v0.16b, v20.16b
    ext v21.16b, v24.16b, v24.16b, #4
    ext v20.16b, v17.16b, v17.16b, #4
    eor v2.16b, v2.16b, v20.16b
    shl v20.2d, v0.2d, #7
    eor v24.16b, v24.16b, v20.16b
    ushr v20.2d, v2.2d, #5
    eor3 v25.16b, v25.16b, v21.16b, v20.16b
    ext v20.16b, v16.16b, v16.16b, #8
    eor v23.16b, v23.16b, v20.16b
    ext v21.16b, v5.16b, v5.16b, #4
    ext v20.16b, v4.16b, v4.16b, #4
    eor v3.16b, v3.16b, v20.16b
    shl v20.2d, v23.2d, #7
    eor v5.16b, v5.16b, v20.16b
    ushr v20.2d, v3.2d, #5
    eor3 v6.16b, v6.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v0.16b, v0.16b, v20.16b
    eor v23.16b, v23.16b, v20.16b
    bcax v1.16b, v0.16b, v18.16b, v17.16b
    bcax v7.16b, v17.16b, v0.16b, v18.16b
    bcax v19.16b, v18.16b, v17.16b, v0.16b
    bcax v0.16b, v23.16b, v16.16b, v4.16b
    bcax v17.16b, v4.16b, v23.16b, v16.16b
    bcax v18.16b, v16.16b, v4.16b, v23.16b
    bcax v4.16b, v2.16b, v25.16b, v24.16b
    bcax v16.16b, v24.16b, v2.16b, v25.16b
    bcax v23.16b, v25.16b, v24.16b, v2.16b
    bcax v2.16b, v3.16b, v6.16b, v5.16b
    bcax v24.16b, v5.16b, v3.16b, v6.16b
    bcax v25.16b, v6.16b, v5.16b, v3.16b
    subs w1, w1, #1
    b.eq L_chime_exit8
L_chime_phase9:
    ext v22.16b, v19.16b, v19.16b, #4
    eor v4.16b, v4.16b, v1.16b
    xar v21.2d, v23.2d, v31.2d, #35
    xar v20.2d, v1.2d, v31.2d, #33
    eor3 v7.16b, v7.16b, v20.16b, v22.16b
    xar v20.2d, v23.2d, v31.2d, #51
    eor v19.16b, v19.16b, v20.16b
    eor3 v16.16b, v16.16b, v7.16b, v21.16b
    ext v22.16b, v18.16b, v18.16b, #4
    eor v2.16b, v2.16b, v0.16b
    xar v21.2d, v25.2d, v31.2d, #35
    xar v20.2d, v0.2d, v31.2d, #33
    eor3 v17.16b, v17.16b, v20.16b, v22.16b
    xar v20.2d, v25.2d, v31.2d, #51
    eor v18.16b, v18.16b, v20.16b
    eor3 v24.16b, v24.16b, v17.16b, v21.16b
    ext v3.16b, v25.16b, v23.16b, #8
    ext v25.16b, v23.16b, v25.16b, #8
    ext v20.16b, v16.16b, v16.16b, #8
    eor v3.16b, v3.16b, v20.16b
    ext v21.16b, v7.16b, v7.16b, #4
    ext v20.16b, v4.16b, v4.16b, #4
    eor v0.16b, v0.16b, v20.16b
    shl v20.2d, v3.2d, #7
    eor v7.16b, v7.16b, v20.16b
    ushr v20.2d, v0.2d, #5
    eor3 v19.16b, v19.16b, v21.16b, v20.16b
    ext v20.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v20.16b
    ext v21.16b, v17.16b, v17.16b, #4
    ext v20.16b, v2.16b, v2.16b, #4
    eor v1.16b, v1.16b, v20.16b
    shl v20.2d, v25.2d, #7
    eor v17.16b, v17.16b, v20.16b
    ushr v20.2d, v1.2d, #5
    eor3 v18.16b, v18.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v3.16b, v3.16b, v20.16b
    eor v25.16b, v25.16b, v20.16b
    bcax v5.16b, v3.16b, v19.16b, v7.16b
    bcax v6.16b, v7.16b, v3.16b, v19.16b
    bcax v23.16b, v19.16b, v7.16b, v3.16b
    bcax v3.16b, v25.16b, v18.16b, v17.16b
    bcax v7.16b, v17.16b, v25.16b, v18.16b
    bcax v19.16b, v18.16b, v17.16b, v25.16b
    bcax v17.16b, v0.16b, v16.16b, v4.16b
    bcax v18.16b, v4.16b, v0.16b, v16.16b
    bcax v25.16b, v16.16b, v4.16b, v0.16b
    bcax v0.16b, v1.16b, v24.16b, v2.16b
    bcax v4.16b, v2.16b, v1.16b, v24.16b
    bcax v16.16b, v24.16b, v2.16b, v1.16b
    subs w1, w1, #1
    b.eq L_chime_exit9
L_chime_phase10:
    ext v22.16b, v5.16b, v5.16b, #4
    eor v6.16b, v6.16b, v18.16b
    xar v21.2d, v17.2d, v31.2d, #35
    xar v20.2d, v18.2d, v31.2d, #33
    eor3 v25.16b, v25.16b, v20.16b, v22.16b
    xar v20.2d, v17.2d, v31.2d, #51
    eor v5.16b, v5.16b, v20.16b
    eor3 v23.16b, v23.16b, v25.16b, v21.16b
    ext v22.16b, v3.16b, v3.16b, #4
    eor v7.16b, v7.16b, v4.16b
    xar v21.2d, v0.2d, v31.2d, #35
    xar v20.2d, v4.2d, v31.2d, #33
    eor3 v16.16b, v16.16b, v20.16b, v22.16b
    xar v20.2d, v0.2d, v31.2d, #51
    eor v3.16b, v3.16b, v20.16b
    eor3 v19.16b, v19.16b, v16.16b, v21.16b
    ext v1.16b, v0.16b, v17.16b, #8
    ext v0.16b, v17.16b, v0.16b, #8
    ext v20.16b, v23.16b, v23.16b, #8
    eor v1.16b, v1.16b, v20.16b
    ext v21.16b, v25.16b, v25.16b, #4
    ext v20.16b, v6.16b, v6.16b, #4
    eor v4.16b, v4.16b, v20.16b
    shl v20.2d, v1.2d, #7
    eor v25.16b, v25.16b, v20.16b
    ushr v20.2d, v4.2d, #5
    eor3 v5.16b, v5.16b, v21.16b, v20.16b
    ext v20.16b, v19.16b, v19.16b, #8
    eor v0.16b, v0.16b, v20.16b
    ext v21.16b, v16.16b, v16.16b, #4
    ext v20.16b, v7.16b, v7.16b, #4
    eor v18.16b, v18.16b, v20.16b
    shl v20.2d, v0.2d, #7
    eor v16.16b, v16.16b, v20.16b
    ushr v20.2d, v18.2d, #5
    eor3 v3.16b, v3.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v1.16b, v1.16b, v20.16b
    eor v0.16b, v0.16b, v20.16b
    bcax v2.16b, v1.16b, v23.16b, v6.16b
    bcax v17.16b, v6.16b, v1.16b, v23.16b
    bcax v24.16b, v23.16b, v6.16b, v1.16b
    bcax v1.16b, v0.16b, v19.16b, v7.16b
    bcax v6.16b, v7.16b, v0.16b, v19.16b
    bcax v23.16b, v19.16b, v7.16b, v0.16b
    bcax v0.16b, v4.16b, v5.16b, v25.16b
    bcax v7.16b, v25.16b, v4.16b, v5.16b
    bcax v19.16b, v5.16b, v25.16b, v4.16b
    bcax v4.16b, v18.16b, v3.16b, v16.16b
    bcax v5.16b, v16.16b, v18.16b, v3.16b
    bcax v25.16b, v3.16b, v16.16b, v18.16b
    subs w1, w1, #1
    b.eq L_chime_exit10
L_chime_phase11:
    ext v22.16b, v2.16b, v2.16b, #4
    eor v7.16b, v7.16b, v17.16b
    xar v21.2d, v0.2d, v31.2d, #35
    xar v20.2d, v17.2d, v31.2d, #33
    eor3 v24.16b, v24.16b, v20.16b, v22.16b
    xar v20.2d, v0.2d, v31.2d, #51
    eor v2.16b, v2.16b, v20.16b
    eor3 v19.16b, v19.16b, v24.16b, v21.16b
    ext v22.16b, v1.16b, v1.16b, #4
    eor v5.16b, v5.16b, v6.16b
    xar v21.2d, v4.2d, v31.2d, #35
    xar v20.2d, v6.2d, v31.2d, #33
    eor3 v23.16b, v23.16b, v20.16b, v22.16b
    xar v20.2d, v4.2d, v31.2d, #51
    eor v1.16b, v1.16b, v20.16b
    eor3 v25.16b, v25.16b, v23.16b, v21.16b
    ext v3.16b, v4.16b, v0.16b, #8
    ext v4.16b, v0.16b, v4.16b, #8
    ext v20.16b, v19.16b, v19.16b, #8
    eor v3.16b, v3.16b, v20.16b
    ext v21.16b, v24.16b, v24.16b, #4
    ext v20.16b, v7.16b, v7.16b, #4
    eor v6.16b, v6.16b, v20.16b
    shl v20.2d, v3.2d, #7
    eor v24.16b, v24.16b, v20.16b
    ushr v20.2d, v6.2d, #5
    eor3 v2.16b, v2.16b, v21.16b, v20.16b
    ext v20.16b, v25.16b, v25.16b, #8
    eor v4.16b, v4.16b, v20.16b
    ext v21.16b, v23.16b, v23.16b, #4
    ext v20.16b, v5.16b, v5.16b, #4
    eor v17.16b, v17.16b, v20.16b
    shl v20.2d, v4.2d, #7
    eor v23.16b, v23.16b, v20.16b
    ushr v20.2d, v17.2d, #5
    eor3 v1.16b, v1.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v3.16b, v3.16b, v20.16b
    eor v4.16b, v4.16b, v20.16b
    bcax v0.16b, v3.16b, v2.16b, v24.16b
    bcax v16.16b, v24.16b, v3.16b, v2.16b
    bcax v18.16b, v2.16b, v24.16b, v3.16b
    bcax v2.16b, v4.16b, v1.16b, v23.16b
    bcax v3.16b, v23.16b, v4.16b, v1.16b
    bcax v24.16b, v1.16b, v23.16b, v4.16b
    bcax v1.16b, v6.16b, v19.16b, v7.16b
    bcax v4.16b, v7.16b, v6.16b, v19.16b
    bcax v23.16b, v19.16b, v7.16b, v6.16b
    bcax v6.16b, v17.16b, v25.16b, v5.16b
    bcax v7.16b, v5.16b, v17.16b, v25.16b
    bcax v19.16b, v25.16b, v5.16b, v17.16b
    subs w1, w1, #1
    b.eq L_chime_exit11
L_chime_phase12:
    ext v22.16b, v0.16b, v0.16b, #4
    eor v16.16b, v16.16b, v4.16b
    xar v21.2d, v1.2d, v31.2d, #35
    xar v20.2d, v4.2d, v31.2d, #33
    eor3 v23.16b, v23.16b, v20.16b, v22.16b
    xar v20.2d, v1.2d, v31.2d, #51
    eor v0.16b, v0.16b, v20.16b
    eor3 v18.16b, v18.16b, v23.16b, v21.16b
    ext v22.16b, v2.16b, v2.16b, #4
    eor v3.16b, v3.16b, v7.16b
    xar v21.2d, v6.2d, v31.2d, #35
    xar v20.2d, v7.2d, v31.2d, #33
    eor3 v19.16b, v19.16b, v20.16b, v22.16b
    xar v20.2d, v6.2d, v31.2d, #51
    eor v2.16b, v2.16b, v20.16b
    eor3 v24.16b, v24.16b, v19.16b, v21.16b
    ext v5.16b, v6.16b, v1.16b, #8
    ext v6.16b, v1.16b, v6.16b, #8
    ext v20.16b, v18.16b, v18.16b, #8
    eor v5.16b, v5.16b, v20.16b
    ext v21.16b, v23.16b, v23.16b, #4
    ext v20.16b, v16.16b, v16.16b, #4
    eor v7.16b, v7.16b, v20.16b
    shl v20.2d, v5.2d, #7
    eor v23.16b, v23.16b, v20.16b
    ushr v20.2d, v7.2d, #5
    eor3 v0.16b, v0.16b, v21.16b, v20.16b
    ext v20.16b, v24.16b, v24.16b, #8
    eor v6.16b, v6.16b, v20.16b
    ext v21.16b, v19.16b, v19.16b, #4
    ext v20.16b, v3.16b, v3.16b, #4
    eor v4.16b, v4.16b, v20.16b
    shl v20.2d, v6.2d, #7
    eor v19.16b, v19.16b, v20.16b
    ushr v20.2d, v4.2d, #5
    eor3 v2.16b, v2.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v5.16b, v5.16b, v20.16b
    eor v6.16b, v6.16b, v20.16b
    bcax v1.16b, v5.16b, v18.16b, v16.16b
    bcax v17.16b, v16.16b, v5.16b, v18.16b
    bcax v25.16b, v18.16b, v16.16b, v5.16b
    bcax v5.16b, v6.16b, v24.16b, v3.16b
    bcax v16.16b, v3.16b, v6.16b, v24.16b
    bcax v18.16b, v24.16b, v3.16b, v6.16b
    bcax v3.16b, v7.16b, v0.16b, v23.16b
    bcax v6.16b, v23.16b, v7.16b, v0.16b
    bcax v24.16b, v0.16b, v23.16b, v7.16b
    bcax v0.16b, v4.16b, v2.16b, v19.16b
    bcax v7.16b, v19.16b, v4.16b, v2.16b
    bcax v23.16b, v2.16b, v19.16b, v4.16b
    subs w1, w1, #1
    b.eq L_chime_exit12
L_chime_phase13:
    ext v22.16b, v25.16b, v25.16b, #4
    eor v3.16b, v3.16b, v1.16b
    xar v21.2d, v24.2d, v31.2d, #35
    xar v20.2d, v1.2d, v31.2d, #33
    eor3 v17.16b, v17.16b, v20.16b, v22.16b
    xar v20.2d, v24.2d, v31.2d, #51
    eor v25.16b, v25.16b, v20.16b
    eor3 v6.16b, v6.16b, v17.16b, v21.16b
    ext v22.16b, v18.16b, v18.16b, #4
    eor v0.16b, v0.16b, v5.16b
    xar v21.2d, v23.2d, v31.2d, #35
    xar v20.2d, v5.2d, v31.2d, #33
    eor3 v16.16b, v16.16b, v20.16b, v22.16b
    xar v20.2d, v23.2d, v31.2d, #51
    eor v18.16b, v18.16b, v20.16b
    eor3 v7.16b, v7.16b, v16.16b, v21.16b
    ext v2.16b, v23.16b, v24.16b, #8
    ext v23.16b, v24.16b, v23.16b, #8
    ext v20.16b, v6.16b, v6.16b, #8
    eor v2.16b, v2.16b, v20.16b
    ext v21.16b, v17.16b, v17.16b, #4
    ext v20.16b, v3.16b, v3.16b, #4
    eor v5.16b, v5.16b, v20.16b
    shl v20.2d, v2.2d, #7
    eor v17.16b, v17.16b, v20.16b
    ushr v20.2d, v5.2d, #5
    eor3 v25.16b, v25.16b, v21.16b, v20.16b
    ext v20.16b, v7.16b, v7.16b, #8
    eor v23.16b, v23.16b, v20.16b
    ext v21.16b, v16.16b, v16.16b, #4
    ext v20.16b, v0.16b, v0.16b, #4
    eor v1.16b, v1.16b, v20.16b
    shl v20.2d, v23.2d, #7
    eor v16.16b, v16.16b, v20.16b
    ushr v20.2d, v1.2d, #5
    eor3 v18.16b, v18.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v2.16b, v2.16b, v20.16b
    eor v23.16b, v23.16b, v20.16b
    bcax v4.16b, v2.16b, v25.16b, v17.16b
    bcax v19.16b, v17.16b, v2.16b, v25.16b
    bcax v24.16b, v25.16b, v17.16b, v2.16b
    bcax v2.16b, v23.16b, v18.16b, v16.16b
    bcax v17.16b, v16.16b, v23.16b, v18.16b
    bcax v25.16b, v18.16b, v16.16b, v23.16b
    bcax v16.16b, v5.16b, v6.16b, v3.16b
    bcax v18.16b, v3.16b, v5.16b, v6.16b
    bcax v23.16b, v6.16b, v3.16b, v5.16b
    bcax v3.16b, v1.16b, v7.16b, v0.16b
    bcax v5.16b, v0.16b, v1.16b, v7.16b
    bcax v6.16b, v7.16b, v0.16b, v1.16b
    subs w1, w1, #1
    b.eq L_chime_exit13
L_chime_phase14:
    ext v22.16b, v23.16b, v23.16b, #4
    eor v16.16b, v16.16b, v4.16b
    xar v21.2d, v24.2d, v31.2d, #35
    xar v20.2d, v4.2d, v31.2d, #33
    eor3 v18.16b, v18.16b, v20.16b, v22.16b
    xar v20.2d, v24.2d, v31.2d, #51
    eor v23.16b, v23.16b, v20.16b
    eor3 v19.16b, v19.16b, v18.16b, v21.16b
    ext v22.16b, v6.16b, v6.16b, #4
    eor v3.16b, v3.16b, v2.16b
    xar v21.2d, v25.2d, v31.2d, #35
    xar v20.2d, v2.2d, v31.2d, #33
    eor3 v5.16b, v5.16b, v20.16b, v22.16b
    xar v20.2d, v25.2d, v31.2d, #51
    eor v6.16b, v6.16b, v20.16b
    eor3 v17.16b, v17.16b, v5.16b, v21.16b
    ext v0.16b, v25.16b, v24.16b, #8
    ext v25.16b, v24.16b, v25.16b, #8
    ext v20.16b, v19.16b, v19.16b, #8
    eor v0.16b, v0.16b, v20.16b
    ext v21.16b, v18.16b, v18.16b, #4
    ext v20.16b, v16.16b, v16.16b, #4
    eor v2.16b, v2.16b, v20.16b
    shl v20.2d, v0.2d, #7
    eor v18.16b, v18.16b, v20.16b
    ushr v20.2d, v2.2d, #5
    eor3 v23.16b, v23.16b, v21.16b, v20.16b
    ext v20.16b, v17.16b, v17.16b, #8
    eor v25.16b, v25.16b, v20.16b
    ext v21.16b, v5.16b, v5.16b, #4
    ext v20.16b, v3.16b, v3.16b, #4
    eor v4.16b, v4.16b, v20.16b
    shl v20.2d, v25.2d, #7
    eor v5.16b, v5.16b, v20.16b
    ushr v20.2d, v4.2d, #5
    eor3 v6.16b, v6.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v0.16b, v0.16b, v20.16b
    eor v25.16b, v25.16b, v20.16b
    bcax v1.16b, v0.16b, v19.16b, v16.16b
    bcax v7.16b, v16.16b, v0.16b, v19.16b
    bcax v24.16b, v19.16b, v16.16b, v0.16b
    bcax v0.16b, v25.16b, v17.16b, v3.16b
    bcax v16.16b, v3.16b, v25.16b, v17.16b
    bcax v19.16b, v17.16b, v3.16b, v25.16b
    bcax v3.16b, v2.16b, v23.16b, v18.16b
    bcax v17.16b, v18.16b, v2.16b, v23.16b
    bcax v25.16b, v23.16b, v18.16b, v2.16b
    bcax v2.16b, v4.16b, v6.16b, v5.16b
    bcax v18.16b, v5.16b, v4.16b, v6.16b
    bcax v23.16b, v6.16b, v5.16b, v4.16b
    subs w1, w1, #1
    b.eq L_chime_exit14
L_chime_phase15:
    ext v22.16b, v24.16b, v24.16b, #4
    eor v3.16b, v3.16b, v1.16b
    xar v21.2d, v25.2d, v31.2d, #35
    xar v20.2d, v1.2d, v31.2d, #33
    eor3 v7.16b, v7.16b, v20.16b, v22.16b
    xar v20.2d, v25.2d, v31.2d, #51
    eor v24.16b, v24.16b, v20.16b
    eor3 v17.16b, v17.16b, v7.16b, v21.16b
    ext v22.16b, v19.16b, v19.16b, #4
    eor v2.16b, v2.16b, v0.16b
    xar v21.2d, v23.2d, v31.2d, #35
    xar v20.2d, v0.2d, v31.2d, #33
    eor3 v16.16b, v16.16b, v20.16b, v22.16b
    xar v20.2d, v23.2d, v31.2d, #51
    eor v19.16b, v19.16b, v20.16b
    eor3 v18.16b, v18.16b, v16.16b, v21.16b
    ext v4.16b, v23.16b, v25.16b, #8
    ext v23.16b, v25.16b, v23.16b, #8
    ext v20.16b, v17.16b, v17.16b, #8
    eor v4.16b, v4.16b, v20.16b
    ext v21.16b, v7.16b, v7.16b, #4
    ext v20.16b, v3.16b, v3.16b, #4
    eor v0.16b, v0.16b, v20.16b
    shl v20.2d, v4.2d, #7
    eor v7.16b, v7.16b, v20.16b
    ushr v20.2d, v0.2d, #5
    eor3 v24.16b, v24.16b, v21.16b, v20.16b
    ext v20.16b, v18.16b, v18.16b, #8
    eor v23.16b, v23.16b, v20.16b
    ext v21.16b, v16.16b, v16.16b, #4
    ext v20.16b, v2.16b, v2.16b, #4
    eor v1.16b, v1.16b, v20.16b
    shl v20.2d, v23.2d, #7
    eor v16.16b, v16.16b, v20.16b
    ushr v20.2d, v1.2d, #5
    eor3 v19.16b, v19.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v4.16b, v4.16b, v20.16b
    eor v23.16b, v23.16b, v20.16b
    bcax v5.16b, v4.16b, v24.16b, v7.16b
    bcax v6.16b, v7.16b, v4.16b, v24.16b
    bcax v25.16b, v24.16b, v7.16b, v4.16b
    bcax v4.16b, v23.16b, v19.16b, v16.16b
    bcax v7.16b, v16.16b, v23.16b, v19.16b
    bcax v24.16b, v19.16b, v16.16b, v23.16b
    bcax v16.16b, v0.16b, v17.16b, v3.16b
    bcax v19.16b, v3.16b, v0.16b, v17.16b
    bcax v23.16b, v17.16b, v3.16b, v0.16b
    bcax v0.16b, v1.16b, v18.16b, v2.16b
    bcax v3.16b, v2.16b, v1.16b, v18.16b
    bcax v17.16b, v18.16b, v2.16b, v1.16b
    subs w1, w1, #1
    b.eq L_chime_exit15
L_chime_phase16:
    ext v22.16b, v5.16b, v5.16b, #4
    eor v6.16b, v6.16b, v19.16b
    xar v21.2d, v16.2d, v31.2d, #35
    xar v20.2d, v19.2d, v31.2d, #33
    eor3 v23.16b, v23.16b, v20.16b, v22.16b
    xar v20.2d, v16.2d, v31.2d, #51
    eor v5.16b, v5.16b, v20.16b
    eor3 v25.16b, v25.16b, v23.16b, v21.16b
    ext v22.16b, v4.16b, v4.16b, #4
    eor v7.16b, v7.16b, v3.16b
    xar v21.2d, v0.2d, v31.2d, #35
    xar v20.2d, v3.2d, v31.2d, #33
    eor3 v17.16b, v17.16b, v20.16b, v22.16b
    xar v20.2d, v0.2d, v31.2d, #51
    eor v4.16b, v4.16b, v20.16b
    eor3 v24.16b, v24.16b, v17.16b, v21.16b
    ext v1.16b, v0.16b, v16.16b, #8
    ext v0.16b, v16.16b, v0.16b, #8
    ext v20.16b, v25.16b, v25.16b, #8
    eor v1.16b, v1.16b, v20.16b
    ext v21.16b, v23.16b, v23.16b, #4
    ext v20.16b, v6.16b, v6.16b, #4
    eor v3.16b, v3.16b, v20.16b
    shl v20.2d, v1.2d, #7
    eor v23.16b, v23.16b, v20.16b
    ushr v20.2d, v3.2d, #5
    eor3 v5.16b, v5.16b, v21.16b, v20.16b
    ext v20.16b, v24.16b, v24.16b, #8
    eor v0.16b, v0.16b, v20.16b
    ext v21.16b, v17.16b, v17.16b, #4
    ext v20.16b, v7.16b, v7.16b, #4
    eor v19.16b, v19.16b, v20.16b
    shl v20.2d, v0.2d, #7
    eor v17.16b, v17.16b, v20.16b
    ushr v20.2d, v19.2d, #5
    eor3 v4.16b, v4.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v1.16b, v1.16b, v20.16b
    eor v0.16b, v0.16b, v20.16b
    bcax v2.16b, v1.16b, v25.16b, v6.16b
    bcax v16.16b, v6.16b, v1.16b, v25.16b
    bcax v18.16b, v25.16b, v6.16b, v1.16b
    bcax v1.16b, v0.16b, v24.16b, v7.16b
    bcax v6.16b, v7.16b, v0.16b, v24.16b
    bcax v25.16b, v24.16b, v7.16b, v0.16b
    bcax v0.16b, v3.16b, v5.16b, v23.16b
    bcax v7.16b, v23.16b, v3.16b, v5.16b
    bcax v24.16b, v5.16b, v23.16b, v3.16b
    bcax v3.16b, v19.16b, v4.16b, v17.16b
    bcax v5.16b, v17.16b, v19.16b, v4.16b
    bcax v23.16b, v4.16b, v17.16b, v19.16b
    subs w1, w1, #1
    b.eq L_chime_exit16
L_chime_phase17:
    ext v22.16b, v2.16b, v2.16b, #4
    eor v7.16b, v7.16b, v16.16b
    xar v21.2d, v0.2d, v31.2d, #35
    xar v20.2d, v16.2d, v31.2d, #33
    eor3 v18.16b, v18.16b, v20.16b, v22.16b
    xar v20.2d, v0.2d, v31.2d, #51
    eor v2.16b, v2.16b, v20.16b
    eor3 v24.16b, v24.16b, v18.16b, v21.16b
    ext v22.16b, v1.16b, v1.16b, #4
    eor v5.16b, v5.16b, v6.16b
    xar v21.2d, v3.2d, v31.2d, #35
    xar v20.2d, v6.2d, v31.2d, #33
    eor3 v25.16b, v25.16b, v20.16b, v22.16b
    xar v20.2d, v3.2d, v31.2d, #51
    eor v1.16b, v1.16b, v20.16b
    eor3 v23.16b, v23.16b, v25.16b, v21.16b
    ext v4.16b, v3.16b, v0.16b, #8
    ext v3.16b, v0.16b, v3.16b, #8
    ext v20.16b, v24.16b, v24.16b, #8
    eor v4.16b, v4.16b, v20.16b
    ext v21.16b, v18.16b, v18.16b, #4
    ext v20.16b, v7.16b, v7.16b, #4
    eor v6.16b, v6.16b, v20.16b
    shl v20.2d, v4.2d, #7
    eor v18.16b, v18.16b, v20.16b
    ushr v20.2d, v6.2d, #5
    eor3 v2.16b, v2.16b, v21.16b, v20.16b
    ext v20.16b, v23.16b, v23.16b, #8
    eor v3.16b, v3.16b, v20.16b
    ext v21.16b, v25.16b, v25.16b, #4
    ext v20.16b, v5.16b, v5.16b, #4
    eor v16.16b, v16.16b, v20.16b
    shl v20.2d, v3.2d, #7
    eor v25.16b, v25.16b, v20.16b
    ushr v20.2d, v16.2d, #5
    eor3 v1.16b, v1.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v4.16b, v4.16b, v20.16b
    eor v3.16b, v3.16b, v20.16b
    bcax v0.16b, v4.16b, v2.16b, v18.16b
    bcax v17.16b, v18.16b, v4.16b, v2.16b
    bcax v19.16b, v2.16b, v18.16b, v4.16b
    bcax v2.16b, v3.16b, v1.16b, v25.16b
    bcax v4.16b, v25.16b, v3.16b, v1.16b
    bcax v18.16b, v1.16b, v25.16b, v3.16b
    bcax v1.16b, v6.16b, v24.16b, v7.16b
    bcax v3.16b, v7.16b, v6.16b, v24.16b
    bcax v25.16b, v24.16b, v7.16b, v6.16b
    bcax v6.16b, v16.16b, v23.16b, v5.16b
    bcax v7.16b, v5.16b, v16.16b, v23.16b
    bcax v24.16b, v23.16b, v5.16b, v16.16b
    subs w1, w1, #1
    b.eq L_chime_exit17
L_chime_phase18:
    ext v22.16b, v0.16b, v0.16b, #4
    eor v17.16b, v17.16b, v3.16b
    xar v21.2d, v1.2d, v31.2d, #35
    xar v20.2d, v3.2d, v31.2d, #33
    eor3 v25.16b, v25.16b, v20.16b, v22.16b
    xar v20.2d, v1.2d, v31.2d, #51
    eor v0.16b, v0.16b, v20.16b
    eor3 v19.16b, v19.16b, v25.16b, v21.16b
    ext v22.16b, v2.16b, v2.16b, #4
    eor v4.16b, v4.16b, v7.16b
    xar v21.2d, v6.2d, v31.2d, #35
    xar v20.2d, v7.2d, v31.2d, #33
    eor3 v24.16b, v24.16b, v20.16b, v22.16b
    xar v20.2d, v6.2d, v31.2d, #51
    eor v2.16b, v2.16b, v20.16b
    eor3 v18.16b, v18.16b, v24.16b, v21.16b
    ext v5.16b, v6.16b, v1.16b, #8
    ext v6.16b, v1.16b, v6.16b, #8
    ext v20.16b, v19.16b, v19.16b, #8
    eor v5.16b, v5.16b, v20.16b
    ext v21.16b, v25.16b, v25.16b, #4
    ext v20.16b, v17.16b, v17.16b, #4
    eor v7.16b, v7.16b, v20.16b
    shl v20.2d, v5.2d, #7
    eor v25.16b, v25.16b, v20.16b
    ushr v20.2d, v7.2d, #5
    eor3 v0.16b, v0.16b, v21.16b, v20.16b
    ext v20.16b, v18.16b, v18.16b, #8
    eor v6.16b, v6.16b, v20.16b
    ext v21.16b, v24.16b, v24.16b, #4
    ext v20.16b, v4.16b, v4.16b, #4
    eor v3.16b, v3.16b, v20.16b
    shl v20.2d, v6.2d, #7
    eor v24.16b, v24.16b, v20.16b
    ushr v20.2d, v3.2d, #5
    eor3 v2.16b, v2.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v5.16b, v5.16b, v20.16b
    eor v6.16b, v6.16b, v20.16b
    bcax v1.16b, v5.16b, v19.16b, v17.16b
    bcax v16.16b, v17.16b, v5.16b, v19.16b
    bcax v23.16b, v19.16b, v17.16b, v5.16b
    bcax v5.16b, v6.16b, v18.16b, v4.16b
    bcax v17.16b, v4.16b, v6.16b, v18.16b
    bcax v19.16b, v18.16b, v4.16b, v6.16b
    bcax v4.16b, v7.16b, v0.16b, v25.16b
    bcax v6.16b, v25.16b, v7.16b, v0.16b
    bcax v18.16b, v0.16b, v25.16b, v7.16b
    bcax v0.16b, v3.16b, v2.16b, v24.16b
    bcax v7.16b, v24.16b, v3.16b, v2.16b
    bcax v25.16b, v2.16b, v24.16b, v3.16b
    subs w1, w1, #1
    b.eq L_chime_exit18
L_chime_phase19:
    ext v22.16b, v23.16b, v23.16b, #4
    eor v4.16b, v4.16b, v1.16b
    xar v21.2d, v18.2d, v31.2d, #35
    xar v20.2d, v1.2d, v31.2d, #33
    eor3 v16.16b, v16.16b, v20.16b, v22.16b
    xar v20.2d, v18.2d, v31.2d, #51
    eor v23.16b, v23.16b, v20.16b
    eor3 v6.16b, v6.16b, v16.16b, v21.16b
    ext v22.16b, v19.16b, v19.16b, #4
    eor v0.16b, v0.16b, v5.16b
    xar v21.2d, v25.2d, v31.2d, #35
    xar v20.2d, v5.2d, v31.2d, #33
    eor3 v17.16b, v17.16b, v20.16b, v22.16b
    xar v20.2d, v25.2d, v31.2d, #51
    eor v19.16b, v19.16b, v20.16b
    eor3 v7.16b, v7.16b, v17.16b, v21.16b
    ext v2.16b, v25.16b, v18.16b, #8
    ext v25.16b, v18.16b, v25.16b, #8
    ext v20.16b, v6.16b, v6.16b, #8
    eor v2.16b, v2.16b, v20.16b
    ext v21.16b, v16.16b, v16.16b, #4
    ext v20.16b, v4.16b, v4.16b, #4
    eor v5.16b, v5.16b, v20.16b
    shl v20.2d, v2.2d, #7
    eor v16.16b, v16.16b, v20.16b
    ushr v20.2d, v5.2d, #5
    eor3 v23.16b, v23.16b, v21.16b, v20.16b
    ext v20.16b, v7.16b, v7.16b, #8
    eor v25.16b, v25.16b, v20.16b
    ext v21.16b, v17.16b, v17.16b, #4
    ext v20.16b, v0.16b, v0.16b, #4
    eor v1.16b, v1.16b, v20.16b
    shl v20.2d, v25.2d, #7
    eor v17.16b, v17.16b, v20.16b
    ushr v20.2d, v1.2d, #5
    eor3 v19.16b, v19.16b, v21.16b, v20.16b
    ld1r {v20.2d}, [x4], #8
    eor v2.16b, v2.16b, v20.16b
    eor v25.16b, v25.16b, v20.16b
    bcax v3.16b, v2.16b, v23.16b, v16.16b
    bcax v18.16b, v16.16b, v2.16b, v23.16b
    bcax v24.16b, v23.16b, v16.16b, v2.16b
    bcax v2.16b, v25.16b, v19.16b, v17.16b
    bcax v16.16b, v17.16b, v25.16b, v19.16b
    bcax v23.16b, v19.16b, v17.16b, v25.16b
    bcax v17.16b, v5.16b, v6.16b, v4.16b
    bcax v19.16b, v4.16b, v5.16b, v6.16b
    bcax v25.16b, v6.16b, v4.16b, v5.16b
    bcax v4.16b, v1.16b, v7.16b, v0.16b
    bcax v5.16b, v0.16b, v1.16b, v7.16b
    bcax v6.16b, v7.16b, v0.16b, v1.16b
    subs w1, w1, #1
    b.eq L_chime_exit19
    b L_chime_exit19
L_chime_exit0:
    stp q17, q18, [x0, #0]
    stp q0, q4, [x0, #32]
    stp q1, q3, [x0, #64]
    stp q24, q16, [x0, #96]
    stp q5, q6, [x0, #128]
    stp q25, q23, [x0, #160]
    ret
L_chime_exit1:
    stp q19, q25, [x0, #0]
    stp q7, q2, [x0, #32]
    stp q16, q1, [x0, #64]
    stp q18, q4, [x0, #96]
    stp q17, q24, [x0, #128]
    stp q23, q5, [x0, #160]
    ret
L_chime_exit2:
    stp q25, q23, [x0, #0]
    stp q3, q0, [x0, #32]
    stp q1, q2, [x0, #64]
    stp q6, q16, [x0, #96]
    stp q24, q18, [x0, #128]
    stp q19, q17, [x0, #160]
    ret
L_chime_exit3:
    stp q16, q0, [x0, #0]
    stp q17, q1, [x0, #32]
    stp q7, q6, [x0, #64]
    stp q23, q24, [x0, #96]
    stp q25, q19, [x0, #128]
    stp q5, q4, [x0, #160]
    ret
L_chime_exit4:
    stp q0, q1, [x0, #0]
    stp q16, q7, [x0, #32]
    stp q6, q5, [x0, #64]
    stp q18, q25, [x0, #96]
    stp q19, q23, [x0, #128]
    stp q3, q2, [x0, #160]
    ret
L_chime_exit5:
    stp q1, q6, [x0, #0]
    stp q2, q7, [x0, #32]
    stp q17, q4, [x0, #64]
    stp q25, q19, [x0, #96]
    stp q24, q18, [x0, #128]
    stp q0, q3, [x0, #160]
    ret
L_chime_exit6:
    stp q18, q25, [x0, #0]
    stp q1, q5, [x0, #32]
    stp q4, q0, [x0, #64]
    stp q16, q17, [x0, #96]
    stp q6, q7, [x0, #128]
    stp q23, q24, [x0, #160]
    ret
L_chime_exit7:
    stp q19, q23, [x0, #0]
    stp q3, q2, [x0, #32]
    stp q17, q4, [x0, #64]
    stp q24, q5, [x0, #96]
    stp q18, q16, [x0, #128]
    stp q25, q6, [x0, #160]
    ret
L_chime_exit8:
    stp q23, q25, [x0, #0]
    stp q1, q0, [x0, #32]
    stp q4, q2, [x0, #64]
    stp q7, q17, [x0, #96]
    stp q16, q24, [x0, #128]
    stp q19, q18, [x0, #160]
    ret
L_chime_exit9:
    stp q17, q0, [x0, #0]
    stp q18, q4, [x0, #32]
    stp q6, q7, [x0, #64]
    stp q25, q16, [x0, #96]
    stp q23, q19, [x0, #128]
    stp q5, q3, [x0, #160]
    ret
L_chime_exit10:
    stp q0, q4, [x0, #0]
    stp q17, q6, [x0, #32]
    stp q7, q5, [x0, #64]
    stp q24, q23, [x0, #96]
    stp q19, q25, [x0, #128]
    stp q2, q1, [x0, #160]
    ret
L_chime_exit11:
    stp q1, q6, [x0, #0]
    stp q4, q7, [x0, #32]
    stp q16, q3, [x0, #64]
    stp q23, q19, [x0, #96]
    stp q18, q24, [x0, #128]
    stp q0, q2, [x0, #160]
    ret
L_chime_exit12:
    stp q24, q23, [x0, #0]
    stp q1, q5, [x0, #32]
    stp q3, q0, [x0, #64]
    stp q17, q16, [x0, #96]
    stp q6, q7, [x0, #128]
    stp q25, q18, [x0, #160]
    ret
L_chime_exit13:
    stp q24, q25, [x0, #0]
    stp q4, q2, [x0, #32]
    stp q16, q3, [x0, #64]
    stp q18, q5, [x0, #96]
    stp q19, q17, [x0, #128]
    stp q23, q6, [x0, #160]
    ret
L_chime_exit14:
    stp q25, q23, [x0, #0]
    stp q1, q0, [x0, #32]
    stp q3, q2, [x0, #64]
    stp q7, q16, [x0, #96]
    stp q17, q18, [x0, #128]
    stp q24, q19, [x0, #160]
    ret
L_chime_exit15:
    stp q16, q0, [x0, #0]
    stp q19, q3, [x0, #32]
    stp q6, q7, [x0, #64]
    stp q23, q17, [x0, #96]
    stp q25, q24, [x0, #128]
    stp q5, q4, [x0, #160]
    ret
L_chime_exit16:
    stp q0, q3, [x0, #0]
    stp q16, q6, [x0, #32]
    stp q7, q5, [x0, #64]
    stp q18, q25, [x0, #96]
    stp q24, q23, [x0, #128]
    stp q2, q1, [x0, #160]
    ret
L_chime_exit17:
    stp q1, q6, [x0, #0]
    stp q3, q7, [x0, #32]
    stp q17, q4, [x0, #64]
    stp q25, q24, [x0, #96]
    stp q19, q18, [x0, #128]
    stp q0, q2, [x0, #160]
    ret
L_chime_exit18:
    stp q18, q25, [x0, #0]
    stp q1, q5, [x0, #32]
    stp q4, q0, [x0, #64]
    stp q16, q17, [x0, #96]
    stp q6, q7, [x0, #128]
    stp q23, q19, [x0, #160]
    ret
L_chime_exit19:
    stp q24, q23, [x0, #0]
    stp q3, q2, [x0, #32]
    stp q17, q4, [x0, #64]
    stp q19, q5, [x0, #96]
    stp q18, q16, [x0, #128]
    stp q25, q6, [x0, #160]
    ret
L_chime_ret:
    ret
.p2align 3
L_chime_rc:
    .quad 0x409ac7567f4a7c15
    .quad 0xe2c34d9dfe94f82b
    .quad 0x40bd3c37ddf743d
    .quad 0xa670580afd29f057
    .quad 0xc9b8de707c746c6d
    .quad 0x6be164b7fbbee87b
    .quad 0x8d29eafd7b096495
    .quad 0x2f167324fa53e0af
    .quad 0x515ef96a799e5cb5
    .quad 0xf0877fd1f8e8d8db
    .quad 0x12cf8417783354ed
    .quad 0xb4340a5ef77dd0f7
    .quad 0xd67c908476c84d1d
    .quad 0x79a516cbf612c92b
    .quad 0x9bed9f31755d4535
    .quad 0x3dda2578f4a7c15f
    .quad 0x5f02abbe73f23d75
    .quad 0xc14b31e5f33cb96b
    .quad 0x60b3b62b7287359d
    .quad 0x82f83c92f1d1b1b7
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
