/* PQForge SM3 for AArch64 (Apple M4 / armv8.4-a+crypto+sha3, no FEAT_SM3).
 *
 * pqf_sm3_compress4: four independent streams in four NEON lanes.  Kept
 *   byte-for-byte equivalent in semantics to the shared kernel used by the
 *   other candidates (same ABI: transposed state[8][4], words[16][4]).
 *
 * pqf_sm3_compress: single stream, used by sm3hash()/sm3_bit() and by the
 *   DRNG.  This is the hot path for Flextree-160/256, where every thash is
 *   Trunc_n(SM3(...)) over two 64-byte blocks and pseudoXOF is negligible.
 *   Design:
 *     - sixteen message words are loaded with one NEON byteswap/store pass;
 *     - W[16..67] are expanded four words at a time: W[j] scalar (its top
 *       lane is self-referential), W[j+1..j+3] with vector EOR3, 31 insns
 *       per four words;
 *     - the schedule is interleaved between four-round groups so its issue
 *       cost is hidden behind the round latency;
 *     - 64 rounds are fully unrolled and the eight state roles rotate every
 *       round, so no state moves are emitted;
 *     - Tj is kept in one register and rotated in place (reset at 16/32/48);
 *     - FF/GG use the fewest two-input forms (FF2 needs four insns, GG2
 *       three) and P0 is two rotates plus two XORs.
 *   The A side is (rol12(A)+Tj)+E -> SS1 and the E side keeps GG+H+W
 *   pre-summed, so the loop runs at the seven-cycle E recurrence.
 */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text

.macro trace_call name
#ifdef PQF_SM3_TRACE
#ifdef __APPLE__
    adrp x3, \name@PAGE
    add x3, x3, \name@PAGEOFF
#else
    adrp x3, \name
    add x3, x3, :lo12:\name
#endif
    ldr x4, [x3]
    add x4, x4, #1
    str x4, [x3]
#endif
.endm

/* ------------------------------------------------------------------ */
/* Four-lane kernel (unchanged semantics).                            */
/* ------------------------------------------------------------------ */
.p2align 4
.macro rol dst, src, n, tmp
    shl \dst\().4s, \src\().4s, #\n
    usra \dst\().4s, \src\().4s, #(32-\n)
.endm

.p2align 4
.globl SYM(pqf_sm3_compress4)
SYM(pqf_sm3_compress4):
    trace_call SYM(pqf_sm3_vector_calls)
    sub sp, sp, #64
    stp d8, d9, [sp]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp q8, q9, [x1]
    ldp q10, q11, [x1, #32]
    ldp q12, q13, [x1, #64]
    ldp q14, q15, [x1, #96]
    ldp q24, q25, [x1, #128]
    ldp q26, q27, [x1, #160]
    ldp q28, q29, [x1, #192]
    ldp q30, q31, [x1, #224]
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
#ifdef __APPLE__
    adrp x2, Lpqf_sm3_t4@PAGE
    add x2, x2, Lpqf_sm3_t4@PAGEOFF
#else
    adrp x2, Lpqf_sm3_t4
    add x2, x2, :lo12:Lpqf_sm3_t4
#endif
    .macro ring_round a,b,c,d,e,f,g,h,w,w4,x9,x3,x13,x6
    .if rj >= 12
        rol v16, \x3, 15, v18
        eor3 v16.16b, v16.16b, \w4\().16b, \x9\().16b
        rol v17, v16, 15, v18
        rol v19, v16, 23, v18
        eor3 v16.16b, v16.16b, v17.16b, v19.16b
        rol v17, \x13, 7, v18
        eor3 \w4\().16b, v16.16b, v17.16b, \x6\().16b
    .endif
    .if rj < 16
        .set rt, 0x79cc4519
    .else
        .set rt, 0x7a879d8a
    .endif
    .set rtj, ((rt << (rj%32)) | (rt >> ((32-(rj%32))%32))) & 0xffffffff
    ldr q16, [x2, #(rj*16)]
    rol v17, \a, 12, v18
    add v16.4s, v16.4s, v17.4s
    add v16.4s, v16.4s, \e\().4s
    rol v19, v16, 7, v18
    eor v17.16b, v17.16b, v19.16b
    .if rj < 16
        eor3 v20.16b, \a\().16b, \b\().16b, \c\().16b
        eor3 v21.16b, \e\().16b, \f\().16b, \g\().16b
    .else
        eor v20.16b, \b\().16b, \c\().16b
        and v20.16b, v20.16b, \a\().16b
        and v22.16b, \b\().16b, \c\().16b
        eor v20.16b, v20.16b, v22.16b
        eor v21.16b, \f\().16b, \g\().16b
        and v21.16b, v21.16b, \e\().16b
        eor v21.16b, v21.16b, \g\().16b
    .endif
    eor v23.16b, \w\().16b, \w4\().16b
    add v22.4s, \d\().4s, v23.4s
    add v20.4s, v20.4s, v17.4s
    add \d\().4s, v20.4s, v22.4s
    add v22.4s, \h\().4s, \w\().4s
    add v21.4s, v21.4s, v19.4s
    add v21.4s, v21.4s, v22.4s
    rol v16, \b, 9, v18
    mov \b\().16b, v16.16b
    rol v16, \f, 19, v18
    mov \f\().16b, v16.16b
    rol v16, v21, 9, v18
    rol v17, v21, 17, v18
    eor3 \h\().16b, v21.16b, v16.16b, v17.16b
    .set rj, rj+1
    .endm
    .set rj, 0
    .rept 4
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v8,v12,v27,v9,v15,v30
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v9,v13,v28,v10,v24,v31
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v10,v14,v29,v11,v25,v8
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v11,v15,v30,v12,v26,v9
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v12,v24,v31,v13,v27,v10
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v13,v25,v8,v14,v28,v11
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v14,v26,v9,v15,v29,v12
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v15,v27,v10,v24,v30,v13
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v24,v28,v11,v25,v31,v14
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v25,v29,v12,v26,v8,v15
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v26,v30,v13,v27,v9,v24
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v27,v31,v14,v28,v10,v25
        ring_round v0,v1,v2,v3,v4,v5,v6,v7,v28,v8,v15,v29,v11,v26
        ring_round v3,v0,v1,v2,v7,v4,v5,v6,v29,v9,v24,v30,v12,v27
        ring_round v2,v3,v0,v1,v6,v7,v4,v5,v30,v10,v25,v31,v13,v28
        ring_round v1,v2,v3,v0,v5,v6,v7,v4,v31,v11,v26,v8,v14,v29
    .endr
    ldp q16, q17, [x0]
    eor v0.16b, v0.16b, v16.16b
    eor v1.16b, v1.16b, v17.16b
    stp q0, q1, [x0]
    ldp q16, q17, [x0, #32]
    eor v2.16b, v2.16b, v16.16b
    eor v3.16b, v3.16b, v17.16b
    stp q2, q3, [x0, #32]
    ldp q16, q17, [x0, #64]
    eor v4.16b, v4.16b, v16.16b
    eor v5.16b, v5.16b, v17.16b
    stp q4, q5, [x0, #64]
    ldp q16, q17, [x0, #96]
    eor v6.16b, v6.16b, v16.16b
    eor v7.16b, v7.16b, v17.16b
    stp q6, q7, [x0, #96]
    ldp d8, d9, [sp]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret

.p2align 4
Lpqf_sm3_t4:
    .set tj4, 0
    .rept 64
        .if tj4 < 16
            .set tv4, 0x79cc4519
        .else
            .set tv4, 0x7a879d8a
        .endif
        .set tr4, ((tv4 << (tj4%32)) | (tv4 >> ((32-(tj4%32))%32))) & 0xffffffff
        .long tr4, tr4, tr4, tr4
        .set tj4, tj4+1
    .endr

/* ------------------------------------------------------------------ */
/* Single-stream kernel.                                              */
/* ------------------------------------------------------------------ */
/* Expand W[j..j+3].  W[j] is computed scalar because the vector term
 * rol15(W[j-3..j]) is self-referential in its top lane; the other three
 * words come from one four-lane pass with vector EOR3.  All five inputs
 * are lane-aligned slices of the schedule, so the arithmetic is
 * elementwise: 31 instructions per four words instead of 64. */
.macro sm3_expand4 jw
    ldr  w11, [sp, #((\jw-16)*4)]
    ldr  w12, [sp, #((\jw-9)*4)]
    ldr  w13, [sp, #((\jw-3)*4)]
    ror  w13, w13, #17
    eor  w11, w11, w12
    eor  w11, w11, w13
    ror  w12, w11, #17
    ror  w13, w11, #9
    eor  w11, w11, w12
    eor  w11, w11, w13
    ldr  w12, [sp, #((\jw-13)*4)]
    ldr  w13, [sp, #((\jw-6)*4)]
    ror  w12, w12, #25
    eor  w11, w11, w12
    eor  w11, w11, w13
    ldur q0, [sp, #((\jw-3)*4)]
    ins  v0.s[3], w11
    ldur q2, [sp, #((\jw-9)*4)]
    ldur q3, [sp, #((\jw-13)*4)]
    ldur q4, [sp, #((\jw-6)*4)]
    ldr  q1, [sp, #((\jw-16)*4)]
    shl  v5.4s, v0.4s, #15
    usra v5.4s, v0.4s, #17
    eor3 v1.16b, v1.16b, v2.16b, v5.16b
    shl  v5.4s, v1.4s, #15
    usra v5.4s, v1.4s, #17
    shl  v6.4s, v1.4s, #23
    usra v6.4s, v1.4s, #9
    eor3 v1.16b, v1.16b, v5.16b, v6.16b
    shl  v5.4s, v3.4s, #7
    usra v5.4s, v3.4s, #25
    eor3 v1.16b, v1.16b, v5.16b, v4.16b
    str  q1, [sp, #(\jw*4)]
.endm

/* One round.  State roles rotate: the caller renames the eight registers
 * every round, exactly as the four-lane ring does.  w0 holds Tj, w11-w17
 * are scratch.  \d receives TT1, \h receives P0(TT2). */
.macro sm3_round a, b, c, d, e, f, g, h
    .if rj == 16
    movz w0, #0x7a87
    movk w0, #0x9d8a, lsl #16
    .endif
    .if rj == 32
    movz w0, #0x9d8a
    movk w0, #0x7a87, lsl #16
    .endif
    .if rj == 48
    movz w0, #0x7a87
    movk w0, #0x9d8a, lsl #16
    .endif
    ldr  w11, [sp, #(rj*4)]
    ldr  w12, [sp, #((rj+4)*4)]
    ror  w13, \a, #20
    .if rj < 16
    eor  w14, \b, \c
    eor  w14, w14, \a
    eor  w15, \f, \g
    eor  w15, w15, \e
    .else
    orr  w14, \b, \c
    and  w14, w14, \a
    and  w16, \b, \c
    orr  w14, w14, w16
    eor  w15, \f, \g
    and  w15, w15, \e
    eor  w15, w15, \g
    .endif
    add  w16, \e, w0
    add  w16, w16, w13
    ror  w16, w16, #25
    eor  w17, w16, w13
    eor  w13, w11, w12
    add  w14, w14, w13
    add  \d, \d, w14
    add  \d, \d, w17
    add  w15, w15, \h
    add  w15, w15, w11
    add  w15, w15, w16
    ror  w11, w15, #23
    ror  w12, w15, #15
    eor  \h, w15, w11
    eor  \h, \h, w12
    ror  \b, \b, #23
    ror  \f, \f, #13
    ror  w0, w0, #31
    .set rj, rj+1
.endm

.p2align 4
.globl SYM(pqf_sm3_compress)
SYM(pqf_sm3_compress):
    trace_call SYM(pqf_sm3_scalar_calls)
    cbz x2, 99f
    str x19, [sp, #-16]!
    mov x19, x0
    sub sp, sp, #272
88:
    ldr q0, [x1]
    ldr q1, [x1, #16]
    ldr q2, [x1, #32]
    ldr q3, [x1, #48]
    rev32 v0.16b, v0.16b
    rev32 v1.16b, v1.16b
    rev32 v2.16b, v2.16b
    rev32 v3.16b, v3.16b
    str q0, [sp]
    str q1, [sp, #16]
    str q2, [sp, #32]
    str q3, [sp, #48]
    ldp w3, w4, [x19]
    ldp w5, w6, [x19, #8]
    ldp w7, w8, [x19, #16]
    ldp w9, w10, [x19, #24]
    movz w0, #0x4519
    movk w0, #0x79cc, lsl #16
    .set rj, 0
    .set ej, 16
    .rept 16
        sm3_round w3, w4, w5, w6, w7, w8, w9, w10
        sm3_round w6, w3, w4, w5, w10, w7, w8, w9
        sm3_round w5, w6, w3, w4, w9, w10, w7, w8
        sm3_round w4, w5, w6, w3, w8, w9, w10, w7
        /* One four-word schedule group per four rounds: W[16..19] lands
         * before round 12 uses it and the last group (at rj == 52)
         * covers W[64..67] before round 60. */
        .if rj <= 52
        sm3_expand4 ej
        .set ej, ej+4
        .endif
    .endr
    ldp w11, w12, [x19]
    eor w3, w3, w11
    eor w4, w4, w12
    stp w3, w4, [x19]
    ldp w11, w12, [x19, #8]
    eor w5, w5, w11
    eor w6, w6, w12
    stp w5, w6, [x19, #8]
    ldp w11, w12, [x19, #16]
    eor w7, w7, w11
    eor w8, w8, w12
    stp w7, w8, [x19, #16]
    ldp w11, w12, [x19, #24]
    eor w9, w9, w11
    eor w10, w10, w12
    stp w9, w10, [x19, #24]
    add x1, x1, #64
    subs x2, x2, #1
    b.ne 88b
    add sp, sp, #272
    ldr x19, [sp], #16
99:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
