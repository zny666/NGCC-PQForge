/* Full 1536-bit state, alternating banks for CrossMixs.
 * SHA3 fusion is compile-time guarded; the default needs only AdvSIMD.
 */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text

.macro XOR3 d, a, b, c
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MCUBE_FORCE_NEON)
    eor3 \d\().16b, \a\().16b, \b\().16b, \c\().16b
#else
    eor \d\().16b, \a\().16b, \b\().16b
    eor \d\().16b, \d\().16b, \c\().16b
#endif
.endm

/* Inputs and outputs must be disjoint banks. Swaps are argument renames. */
.macro CROSS s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11
    XOR3 \d0, \s0, \s2, \s8
    XOR3 \d1, \s1, \s3, \s9
    XOR3 \d2, \s2, \s4, \s10
    XOR3 \d3, \s3, \s5, \s11
    XOR3 \d4, \s4, \s6, \s0
    XOR3 \d5, \s5, \s7, \s1
    XOR3 \d6, \s6, \s8, \s2
    XOR3 \d7, \s7, \s9, \s3
    XOR3 \d8, \s8, \s10, \s4
    XOR3 \d9, \s9, \s11, \s5
    XOR3 \d10, \s10, \s0, \s6
    XOR3 \d11, \s11, \s1, \s7
.endm

.macro ROR16 d, s, n
    .if \n == 0
        mov \d\().16b, \s\().16b
    .elseif \n == 8
        rev16 \d\().16b, \s\().16b
    .else
        ushr \d\().8h, \s\().8h, #\n
        sli \d\().8h, \s\().8h, #(16-\n)
    .endif
.endm

/* Two independent rows share a schedule, not scratch registers. */
.macro MAND2 s0,d0,s1,d1,a,b,c
    .if \a != 0
        ROR16 v24, \s0, \a
        ROR16 v27, \s1, \a
    .endif
    ROR16 v25, \s0, \b
    ROR16 v28, \s1, \b
    .if \a == 0
        and v24.16b, \s0\().16b, v25.16b
        and v27.16b, \s1\().16b, v28.16b
    .else
        and v24.16b, v24.16b, v25.16b
        and v27.16b, v27.16b, v28.16b
    .endif
    .if \c == 0
        XOR3 \d0, \d0, v24, \s0
        XOR3 \d1, \d1, v27, \s1
    .else
        ROR16 v26, \s0, \c
        ROR16 v29, \s1, \c
        XOR3 \d0, \d0, v24, v26
        XOR3 \d1, \d1, v27, v29
    .endif
.endm

/* v0..v11 are dead between the two CROSS bank transfers. */
.macro MAND6 s0,s1,s2,s3,s4,s5,d0,d1,d2,d3,d4,d5,a,b,c
    .if \a != 0
        ROR16 v0, \s0, \a
        ROR16 v1, \s1, \a
        ROR16 v2, \s2, \a
        ROR16 v3, \s3, \a
        ROR16 v4, \s4, \a
        ROR16 v5, \s5, \a
    .endif
    ROR16 v6, \s0, \b
    ROR16 v7, \s1, \b
    ROR16 v8, \s2, \b
    ROR16 v9, \s3, \b
    ROR16 v10, \s4, \b
    ROR16 v11, \s5, \b
    .if \a == 0
        and v0.16b, \s0\().16b, v6.16b
        and v1.16b, \s1\().16b, v7.16b
        and v2.16b, \s2\().16b, v8.16b
        and v3.16b, \s3\().16b, v9.16b
        and v4.16b, \s4\().16b, v10.16b
        and v5.16b, \s5\().16b, v11.16b
    .else
        and v0.16b, v0.16b, v6.16b
        and v1.16b, v1.16b, v7.16b
        and v2.16b, v2.16b, v8.16b
        and v3.16b, v3.16b, v9.16b
        and v4.16b, v4.16b, v10.16b
        and v5.16b, v5.16b, v11.16b
    .endif
    .if \c == 0
        XOR3 \d0, \d0, v0, \s0
        XOR3 \d1, \d1, v1, \s1
        XOR3 \d2, \d2, v2, \s2
        XOR3 \d3, \d3, v3, \s3
        XOR3 \d4, \d4, v4, \s4
        XOR3 \d5, \d5, v5, \s5
    .else
        ROR16 v24, \s0, \c
        ROR16 v25, \s1, \c
        ROR16 v26, \s2, \c
        ROR16 v27, \s3, \c
        ROR16 v28, \s4, \c
        ROR16 v29, \s5, \c
        XOR3 \d0, \d0, v0, v24
        XOR3 \d1, \d1, v1, v25
        XOR3 \d2, \d2, v2, v26
        XOR3 \d3, \d3, v3, v27
        XOR3 \d4, \d4, v4, v28
        XOR3 \d5, \d5, v5, v29
    .endif
.endm

.macro LEFT a,b,c
    MAND6 v12,v13,v14,v15,v16,v17,v18,v19,v20,v21,v22,v23,\a,\b,\c
.endm
.macro RIGHT a,b,c
    MAND6 v18,v19,v20,v21,v22,v23,v12,v13,v14,v15,v16,v17,\a,\b,\c
.endm

/* (a,b,c) -> (b^c,a^c,a^b^c); only one register copy. */
.macro COLUMN a,b,c
    eor v24.16b, \a\().16b, \c\().16b
    eor \a\().16b, \b\().16b, \c\().16b
    eor \c\().16b, \b\().16b, v24.16b
    mov \b\().16b, v24.16b
.endm

.macro COLUMN_RIGHT a,b,c
    eor v24.16b, \a\().16b, \c\().16b
    eor \b\().16b, \b\().16b, \c\().16b
    eor \c\().16b, \a\().16b, \b\().16b
    mov \a\().16b, v24.16b
.endm

.macro SHIFT l0,l1,l2,l3,l4,l5,r0,r1,r2,r3,r4,r5
    ext \l1\().16b, \l1\().16b, \l1\().16b, #2
    ext \r1\().16b, \r1\().16b, \r1\().16b, #14
    ext \l2\().16b, \l2\().16b, \l2\().16b, #4
    ext \r2\().16b, \r2\().16b, \r2\().16b, #12
    ext \l3\().16b, \l3\().16b, \l3\().16b, #6
    ext \r3\().16b, \r3\().16b, \r3\().16b, #10
    ext \l4\().16b, \l4\().16b, \l4\().16b, #8
    ext \r4\().16b, \r4\().16b, \r4\().16b, #8
    ext \l5\().16b, \l5\().16b, \l5\().16b, #10
    ext \r5\().16b, \r5\().16b, \r5\().16b, #6
.endm

.macro MIX2 a,b
    ext v24.16b, \a\().16b, \a\().16b, #12
    ext v27.16b, \b\().16b, \b\().16b, #12
    ext v25.16b, \a\().16b, \a\().16b, #4
    ext v28.16b, \b\().16b, \b\().16b, #4
    XOR3 \a, \a, v24, v25
    XOR3 \b, \b, v27, v28
.endm
.macro MIXROWS
    MIX2 v0,v1
    MIX2 v2,v3
    MIX2 v4,v5
    MIX2 v6,v7
    MIX2 v8,v9
    MIX2 v10,v11
.endm

.macro ENTER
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
    ldp q0, q1, [x0, #0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q8, q9, [x0, #128]
    ldp q10, q11, [x0, #160]
.endm
.macro LEAVE
    stp q0, q1, [x0, #0]
    stp q2, q3, [x0, #32]
    stp q4, q5, [x0, #64]
    stp q6, q7, [x0, #96]
    stp q8, q9, [x0, #128]
    stp q10, q11, [x0, #160]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.endm

.p2align 4
.globl FN(pqf_mcube_forward)
FN(pqf_mcube_forward):
    /* Match the signed C round loop, including nonpositive round counts. */
    cmp w1, #0
    b.le .Lmc_forward_return
    ENTER
    mov w2, #0
.Lmc_forward_round:
    CROSS v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12,v13,v14,v15,v16,v17,v19,v18,v21,v20,v23,v22
    LEFT 0,1,8
    RIGHT 14,5,0
    LEFT 9,12,8
    RIGHT 14,5,0
    LEFT 0,1,8
    RIGHT 8,9,0
    CROSS v12,v13,v14,v15,v16,v17,v18,v19,v20,v21,v22,v23,v0,v1,v2,v3,v4,v5,v7,v6,v9,v8,v11,v10
    COLUMN v0,v2,v4
    COLUMN v1,v3,v5
    COLUMN_RIGHT v6,v8,v10
    COLUMN_RIGHT v7,v9,v11
    SHIFT v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11
    MIXROWS
    dup v24.8h, w2
    XOR3 v0,v0,v24,v30
    add w2, w2, #1
    cmp w2, w1
    b.lt .Lmc_forward_round
    LEAVE
.Lmc_forward_return:
    ret

.p2align 4
.globl FN(pqf_mcube_inverse)
FN(pqf_mcube_inverse):
    cmp w1, #0
    b.le .Lmc_inverse_return
    ENTER
    sub w2, w1, #1
.Lmc_inverse_round:
    /* Frozen oracle deliberately uses i+9, not the forward round index. */
    add w3, w2, #9
    dup v24.8h, w3
    XOR3 v0,v0,v24,v30
    MIXROWS
    /* Swap halves around ShiftRows/MixColumns by argument renaming. */
    SHIFT v6,v7,v8,v9,v10,v11,v0,v1,v2,v3,v4,v5
    COLUMN v6,v8,v10
    COLUMN v7,v9,v11
    COLUMN_RIGHT v0,v2,v4
    COLUMN_RIGHT v1,v3,v5
    CROSS v0,v1,v2,v3,v4,v5,v7,v6,v9,v8,v11,v10,v12,v13,v14,v15,v16,v17,v18,v19,v20,v21,v22,v23
    RIGHT 8,9,0
    LEFT 0,1,8
    RIGHT 14,5,0
    LEFT 9,12,8
    RIGHT 14,5,0
    LEFT 0,1,8
    CROSS v12,v13,v14,v15,v16,v17,v19,v18,v21,v20,v23,v22,v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11
    subs w2, w2, #1
    b.ge .Lmc_inverse_round
    LEAVE
.Lmc_inverse_return:
    ret

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
