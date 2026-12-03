/* PQForge SM3: no SM3 hardware instructions. Four independent NEON lanes.
 * x0: eight transposed state vectors; x1: sixteen transposed input vectors.
 * Only caller-saved SIMD registers are used. */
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
    ushr \dst\().4s, \src\().4s, #(32-\n)
    sli \dst\().4s, \src\().4s, #\n
.endm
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
    .set wi, 16
    .rept 52
    ldr q16, [sp, #((wi-3)*16)]
    rol v17, v16, 15, v18
    ldr q19, [sp, #((wi-16)*16)]
    ldr q20, [sp, #((wi-9)*16)]
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    rol v19, v17, 15, v18
    rol v20, v17, 23, v18
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    ldr q16, [sp, #((wi-13)*16)]
    rol v19, v16, 7, v18
    ldr q20, [sp, #((wi-6)*16)]
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    str q17, [sp, #(wi*16)]
    .set wi, wi+1
    .endr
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
    ldr q16, Lsm3_constants + j*16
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
        bsl v20.16b, \a\().16b, \b\().16b
        mov v21.16b, \e\().16b
        bsl v21.16b, \f\().16b, \g\().16b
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

/* Two independent four-lane chains. The interleaved input layout is [word][8].
 * Save the ABI-preserved low halves of v8-v15 before using the second chain. */
.p2align 4
.globl SYM(pqf_sm3_compress8)
SYM(pqf_sm3_compress8):
    sub sp, sp, #2240
    add x3, sp, #2176
    stp d8, d9, [x3]
    stp d10, d11, [x3, #16]
    stp d12, d13, [x3, #32]
    stp d14, d15, [x3, #48]
    mov x2, sp
    mov x3, #16
20:
    ldp q16, q17, [x1], #32
    stp q16, q17, [x2], #32
    subs x3, x3, #1
    b.ne 20b
    .macro expand8
    .set wi, j+4
    .irp off, 0, 16
    ldr q16, [sp, #((wi-3)*32+\off)]
    rol v17, v16, 15, v18
    ldr q19, [sp, #((wi-16)*32+\off)]
    ldr q20, [sp, #((wi-9)*32+\off)]
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    rol v19, v17, 15, v18
    rol v20, v17, 23, v18
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    ldr q16, [sp, #((wi-13)*32+\off)]
    rol v19, v16, 7, v18
    ldr q20, [sp, #((wi-6)*32+\off)]
    eor3 v17.16b, v17.16b, v19.16b, v20.16b
    str q17, [sp, #(wi*32+\off)]
    .endr
    .endm
    .set si, 0
    .irp r, 0,1,2,3,4,5,6,7
    ldr q\r, [x0, #(si*32)]
    .set si, si+1
    .endr
    .set si, 0
    .irp r, 8,9,10,11,12,13,14,15
    ldr q\r, [x0, #(si*32+16)]
    .set si, si+1
    .endr
    .macro round8 a,b,c,d,e,f,g,h,off
    .if \off == 0
    .if j >= 12
        expand8
    .endif
    .endif
    .if j < 16
        .set t, 0x79cc4519
    .else
        .set t, 0x7a879d8a
    .endif
    .set tj, ((t << (j%32)) | (t >> ((32-(j%32))%32))) & 0xffffffff
    ldr q16, Lsm3_constants + j*16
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
        bsl v20.16b, \a\().16b, \b\().16b
        mov v21.16b, \e\().16b
        bsl v21.16b, \f\().16b, \g\().16b
    .endif
    ldr q22, [sp, #(j*32+\off)]
    ldr q23, [sp, #((j+4)*32+\off)]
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
    .endm
    .set j, 0
    .rept 16
    round8 v0,v1,v2,v3,v4,v5,v6,v7,0
    round8 v8,v9,v10,v11,v12,v13,v14,v15,16
    .set j, j+1
    round8 v3,v0,v1,v2,v7,v4,v5,v6,0
    round8 v11,v8,v9,v10,v15,v12,v13,v14,16
    .set j, j+1
    round8 v2,v3,v0,v1,v6,v7,v4,v5,0
    round8 v10,v11,v8,v9,v14,v15,v12,v13,16
    .set j, j+1
    round8 v1,v2,v3,v0,v5,v6,v7,v4,0
    round8 v9,v10,v11,v8,v13,v14,v15,v12,16
    .set j, j+1
    .endr
    .set si, 0
    .irp r, 0,1,2,3,4,5,6,7
    ldr q16, [x0, #(si*32)]
    eor v\r\().16b, v\r\().16b, v16.16b
    str q\r, [x0, #(si*32)]
    .set si, si+1
    .endr
    .set si, 0
    .irp r, 8,9,10,11,12,13,14,15
    ldr q16, [x0, #(si*32+16)]
    eor v\r\().16b, v\r\().16b, v16.16b
    str q\r, [x0, #(si*32+16)]
    .set si, si+1
    .endr
    add x3, sp, #2176
    ldp d8, d9, [x3]
    ldp d10, d11, [x3, #16]
    ldp d12, d13, [x3, #32]
    ldp d14, d15, [x3, #48]
    add sp, sp, #2240
    ret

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
7:
    .set sw, 0
    .rept 4
    ldr q16, [x1, #(sw*16)]
    rev32 v16.16b, v16.16b
    str q16, [sp, #(sw*16)]
    .set sw, sw+1
    .endr
    add x1, x1, #64
    .set sw, 16
    .rept 52
    ldr w5, [sp, #((sw-3)*4)]
    ldr w6, [sp, #((sw-16)*4)]
    ldr w7, [sp, #((sw-9)*4)]
    eor w5, w6, w5, ror #17
    eor w5, w5, w7
    eor w6, w5, w5, ror #17
    eor w6, w6, w5, ror #9
    ldr w5, [sp, #((sw-13)*4)]
    ldr w7, [sp, #((sw-6)*4)]
    eor w6, w6, w5, ror #25
    eor w6, w6, w7
    str w6, [sp, #(sw*4)]
    .set sw, sw+1
    .endr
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
    ldr w13, Lsm3_constants + sj*16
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
.p2align 4
Lsm3_constants:
    .set cj, 0
    .rept 64
    .if cj < 16
        .set ct, 0x79cc4519
    .else
        .set ct, 0x7a879d8a
    .endif
    .set cv, ((ct << (cj%32)) | (ct >> ((32-(cj%32))%32))) & 0xffffffff
    .long cv, cv, cv, cv
    .set cj, cj+1
    .endr
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
