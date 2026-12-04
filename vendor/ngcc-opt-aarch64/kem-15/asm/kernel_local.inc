/* PQForge SM3: no SM3 hardware instructions. Four independent NEON lanes.
 * x0: eight transposed state vectors; x1: sixteen transposed input vectors.
 * The default register ring saves d8-d15; the stack comparison kernel uses
 * only caller-saved SIMD registers. */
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
.p2align 4
.macro rol dst, src, n, tmp
    shl \dst\().4s, \src\().4s, #\n
    usra \dst\().4s, \src\().4s, #(32-\n)
.endm
#ifdef PQF_SM3_STACK_KERNEL
.globl SYM(pqf_sm3_compress4)
SYM(pqf_sm3_compress4):
    trace_call SYM(pqf_sm3_vector_calls)
    sub sp, sp, #1088
    mov x2, sp
    mov x3, #16
1:
    ldr q16, [x1], #16
    str q16, [x2], #16
    subs x3, x3, #1
    b.ne 1b
    mov x3, #52
2:
    ldr q16, [x2, #-48]
    rol v17, v16, 15, v18
    ldr q19, [x2, #-256]
    ldr q20, [x2, #-144]
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    rol v19, v17, 15, v18
    rol v20, v17, 23, v18
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    ldr q16, [x2, #-208]
    rol v19, v16, 7, v18
    ldr q20, [x2, #-96]
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    str q17, [x2], #16
    subs x3, x3, #1
    b.ne 2b
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    /* Rotate register roles instead of copying six state vectors each round.
     * Four rounds restore the physical register ordering. */
    .macro round a, b, c, d, e, f, g, h
    .if j < 16
        .set t, 0x79cc4519
    .else
        .set t, 0x7a879d8a
    .endif
    .set tj, ((t << (j%32)) | (t >> ((32-(j%32))%32))) & 0xffffffff
    movz w4, #(tj & 65535)
    movk w4, #((tj >> 16) & 65535), lsl #16
    dup v16.4s, w4
    rol v17, \a, 12, v18
    add v16.4s, v16.4s, v17.4s
    add v16.4s, v16.4s, \e\().4s
    rol v19, v16, 7, v18
    eor v17.16b, v17.16b, v19.16b
    .if j < 16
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
    ldr q22, [sp, #(j*16)]
    ldr q23, [sp, #((j+4)*16)]
    eor v23.16b, v23.16b, v22.16b
    add v20.4s, v20.4s, \d\().4s
    add v20.4s, v20.4s, v17.4s
    add \d\().4s, v20.4s, v23.4s
    add v21.4s, v21.4s, \h\().4s
    add v21.4s, v21.4s, v19.4s
    add v21.4s, v21.4s, v22.4s
    rol v16, \b, 9, v18
    mov \b\().16b, v16.16b
    rol v16, \f, 19, v18
    mov \f\().16b, v16.16b
    rol v16, v21, 9, v18
    rol v17, v21, 17, v18
    eor3 \h\().16b, v21.16b, v16.16b, v17.16b
    .set j, j+1
    .endm
    .set j, 0
    .rept 16
        round v0, v1, v2, v3, v4, v5, v6, v7
        round v3, v0, v1, v2, v7, v4, v5, v6
        round v2, v3, v0, v1, v6, v7, v4, v5
        round v1, v2, v3, v0, v5, v6, v7, v4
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
    add sp, sp, #1088
    ret

#else
#include "../../_shared/sm3/ring.inc"
#endif
/* Single-stream scalar integer rounds, used for prefixes and helper hashes.
 * x0: state, x1: byte input, x2: block count. */
.p2align 4
.globl SYM(pqf_sm3_compress)
SYM(pqf_sm3_compress):
    trace_call SYM(pqf_sm3_scalar_calls)
    cbz x2, 12f
    stp x19, x20, [sp, #-32]!
    stp x21, x22, [sp, #16]
    sub sp, sp, #272
#ifdef __APPLE__
    adrp x21, Ltj_table@PAGE
    add x21, x21, Ltj_table@PAGEOFF
#else
    adrp x21, Ltj_table
    add x21, x21, :lo12:Ltj_table
#endif
7:
    mov x3, sp
    mov w4, #4
8:
    ldr q0, [x1], #16
    rev32 v0.16b, v0.16b
    str q0, [x3], #16
    subs w4, w4, #1
    b.ne 8b
    mov w4, #52
9:
    ldr w5, [x3, #-12]
    ldr w6, [x3, #-64]
    ldr w7, [x3, #-36]
    eor w5, w6, w5, ror #17
    eor w5, w5, w7
    eor w6, w5, w5, ror #17
    eor w6, w6, w5, ror #9
    ldr w5, [x3, #-52]
    ldr w7, [x3, #-24]
    eor w6, w6, w5, ror #25
    eor w6, w6, w7
    str w6, [x3], #4
    subs w4, w4, #1
    b.ne 9b
    ldp w5, w6, [x0]
    ldp w7, w8, [x0, #8]
    ldp w9, w10, [x0, #16]
    ldp w11, w12, [x0, #24]
    .macro scalar_round a,b,c,d,e,f,g,h
    .if sj < 16
        .set st, 0x79cc4519
    .else
        .set st, 0x7a879d8a
    .endif
    .set stj, ((st << (sj%32)) | (st >> ((32-(sj%32))%32))) & 0xffffffff
    ldr w13, [x21, #(sj*4)]
    ror w14, \a, #20
    add w15, w14, \e
    add w15, w15, w13
    ror w15, w15, #25
    eor w14, w14, w15
    .if sj < 16
    eor w16, \a, \b
    eor w16, w16, \c
    eor w17, \e, \f
    eor w17, w17, \g
    .else
    and w16, \a, \b
    orr w19, \a, \b
    and w19, w19, \c
    orr w16, w16, w19
    eor w17, \f, \g
    and w17, w17, \e
    eor w17, w17, \g
    .endif
    ldr w19, [sp, #(sj*4)]
    ldr w20, [sp, #((sj+4)*4)]
    eor w20, w20, w19
    add w16, w16, \d
    add w16, w16, w14
    add \d, w16, w20
    add w17, w17, \h
    add w17, w17, w15
    add w17, w17, w19
    ror \b, \b, #23
    ror \f, \f, #13
    eor \h, w17, w17, ror #23
    eor \h, \h, w17, ror #15
    .set sj, sj+1
    .endm
    .set sj, 0
    .rept 16
        scalar_round w5,w6,w7,w8,w9,w10,w11,w12
        scalar_round w8,w5,w6,w7,w12,w9,w10,w11
        scalar_round w7,w8,w5,w6,w11,w12,w9,w10
        scalar_round w6,w7,w8,w5,w10,w11,w12,w9
    .endr
    ldp w13, w14, [x0]
    eor w5, w5, w13
    eor w6, w6, w14
    stp w5, w6, [x0]
    ldp w13, w14, [x0, #8]
    eor w7, w7, w13
    eor w8, w8, w14
    stp w7, w8, [x0, #8]
    ldp w13, w14, [x0, #16]
    eor w9, w9, w13
    eor w10, w10, w14
    stp w9, w10, [x0, #16]
    ldp w13, w14, [x0, #24]
    eor w11, w11, w13
    eor w12, w12, w14
    stp w11, w12, [x0, #24]
    subs x2, x2, #1
    b.ne 7b
    add sp, sp, #272
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #32
12:
    ret

/* Tj = rol(T, j mod 32), hoisted out of the round loop. */
#ifdef __APPLE__
.section __TEXT,__const
#else
.section .rodata
#endif
.p2align 4
Ltj_table:
.set tj_i, 0
.rept 64
    .if tj_i < 16
        .set tj_t, 0x79cc4519
    .else
        .set tj_t, 0x7a879d8a
    .endif
    .set tj_v, ((tj_t << (tj_i%32)) | (tj_t >> ((32-(tj_i%32))%32))) & 0xffffffff
    .word tj_v
    .set tj_i, tj_i+1
.endr
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
