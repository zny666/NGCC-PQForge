/* kem-23 private scalar SM3 compression.
 *
 * The 16-word message schedule is kept in a stack ring and W[j+16] is
 * expanded immediately before round j, so the expansion arithmetic overlaps
 * the serial round chain instead of running as a separate pass.
 *
 * x0: state (8 host-order words), x1: message, x2: block count. */
.p2align 4
.globl SYM(pqf_sm3_compress)
SYM(pqf_sm3_compress):
#ifdef PQF_SM3_TRACE
    trace_call SYM(pqf_sm3_scalar_calls)
#endif
    cbz x2, 9f
    stp x19, x20, [sp, #-16]!
    sub sp, sp, #64
    mov x19, x0
7:
    .set wi, 0
    .rept 16
        ldr w12, [x1, #(wi*4)]
        rev w12, w12
        str w12, [sp, #(wi*4)]
        .set wi, wi+1
    .endr
    add x1, x1, #64
    ldp w4, w5, [x19]
    ldp w6, w7, [x19, #8]
    ldp w8, w9, [x19, #16]
    ldp w10, w11, [x19, #24]
    .macro sround a,b,c,d,e,f,g,h,j
    .if j < 52
        ldr w12, [sp, #((j & 15)*4)]
        ldr w13, [sp, #(((j+4) & 15)*4)]
        ldr w14, [sp, #(((j+13) & 15)*4)]
        ror w15, w14, #17
        ldr w16, [sp, #(((j+7) & 15)*4)]
        eor w14, w12, w16
        eor w14, w14, w15
        ror w15, w14, #17
        ror w16, w14, #9
        eor w14, w14, w15
        eor w14, w14, w16
        ldr w15, [sp, #(((j+3) & 15)*4)]
        ror w15, w15, #25
        eor w14, w14, w15
        ldr w16, [sp, #(((j+10) & 15)*4)]
        eor w14, w14, w16
        str w14, [sp, #((j & 15)*4)]
    .else
        ldr w12, [sp, #((j & 15)*4)]
        ldr w13, [sp, #(((j+4) & 15)*4)]
    .endif
    .if j < 16
        .set t, 0x79cc4519
    .else
        .set t, 0x7a879d8a
    .endif
    .set tj, ((t << (j%32)) | (t >> ((32-(j%32))%32))) & 0xffffffff
    movz w15, #(tj & 65535)
    movk w15, #((tj >> 16) & 65535), lsl #16
    ror w14, \a, #20
    add w0, w14, \e
    add w0, w0, w15
    ror w0, w0, #25
    eor w14, w14, w0
    .if j < 16
        eor w15, \a, \b
        eor w15, w15, \c
        eor w16, \e, \f
        eor w16, w16, \g
    .else
        and w15, \a, \b
        orr w17, \a, \b
        and w17, w17, \c
        orr w15, w15, w17
        eor w16, \f, \g
        and w16, w16, \e
        eor w16, w16, \g
    .endif
    add w15, w15, \d
    add w15, w15, w14
    eor w17, w12, w13
    add \d, w15, w17
    add w16, w16, \h
    add w16, w16, w0
    add w16, w16, w12
    ror \b, \b, #23
    ror \f, \f, #13
    eor \h, w16, w16, ror #23
    eor \h, \h, w16, ror #15
    .set j, j+1
    .endm
    .set j, 0
    .rept 16
        sround w4, w5, w6, w7, w8, w9, w10, w11
        sround w7, w4, w5, w6, w11, w8, w9, w10
        sround w6, w7, w4, w5, w10, w11, w8, w9
        sround w5, w6, w7, w4, w9, w10, w11, w8
    .endr
    ldp w12, w13, [x19]
    eor w4, w4, w12
    eor w5, w5, w13
    ldp w12, w13, [x19, #8]
    eor w6, w6, w12
    eor w7, w7, w13
    ldp w12, w13, [x19, #16]
    eor w8, w8, w12
    eor w9, w9, w13
    ldp w12, w13, [x19, #24]
    eor w10, w10, w12
    eor w11, w11, w13
    stp w4, w5, [x19]
    stp w6, w7, [x19, #8]
    stp w8, w9, [x19, #16]
    stp w10, w11, [x19, #24]
    subs x2, x2, #1
    b.ne 7b
    add sp, sp, #64
    ldp x19, x20, [sp], #16
9:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
