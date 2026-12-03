/* Full SM3 compression paths. Only integer AArch64 and baseline AdvSIMD. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_sm3_compress)
SYM(pqf_sm3_compress):
    cbz x2, 9f
    sub sp, sp, #288
1:
    .set j, 0
    .rept 16
        ldr w3, [x1, #(j*4)]
        rev w3, w3
        str w3, [sp, #(j*4)]
        .set j, j+1
    .endr
    .set j, 16
    .rept 52
        ldr w3, [sp, #((j-16)*4)]
        ldr w4, [sp, #((j-9)*4)]
        ldr w5, [sp, #((j-3)*4)]
        eor w3, w3, w4
        eor w3, w3, w5, ror #17
        eor w4, w3, w3, ror #17
        eor w4, w4, w3, ror #9
        ldr w5, [sp, #((j-13)*4)]
        ldr w6, [sp, #((j-6)*4)]
        eor w4, w4, w5, ror #25
        eor w4, w4, w6
        str w4, [sp, #(j*4)]
        .set j, j+1
    .endr
    ldp w3, w4, [x0]
    ldp w5, w6, [x0, #8]
    ldp w7, w8, [x0, #16]
    ldp w9, w10, [x0, #24]
    .set j, 0
    .rept 64
        .if j < 16
            .set t, 0x79cc4519
        .else
            .set t, 0x7a879d8a
        .endif
        .set tj, ((t << (j%32)) | (t >> ((32-(j%32))%32))) & 0xffffffff
        movz w17, #(tj & 65535)
        movk w17, #((tj >> 16) & 65535), lsl #16
        ror w11, w3, #20
        add w12, w11, w7
        add w12, w12, w17
        ror w12, w12, #25
        eor w13, w12, w11
        .if j < 16
            eor w14, w3, w4
            eor w14, w14, w5
            eor w15, w7, w8
            eor w15, w15, w9
        .else
            eor w14, w4, w5
            and w14, w14, w3
            and w17, w4, w5
            eor w14, w14, w17
            eor w15, w8, w9
            and w15, w15, w7
            eor w15, w15, w9
        .endif
        add w14, w14, w6
        add w14, w14, w13
        ldr w16, [sp, #(j*4)]
        ldr w17, [sp, #((j+4)*4)]
        eor w17, w17, w16
        add w14, w14, w17
        add w15, w15, w10
        add w15, w15, w12
        add w15, w15, w16
        mov w6, w5
        ror w5, w4, #23
        mov w4, w3
        mov w3, w14
        mov w10, w9
        ror w9, w8, #13
        mov w8, w7
        eor w7, w15, w15, ror #23
        eor w7, w7, w15, ror #15
        .set j, j+1
    .endr
    ldp w11, w12, [x0]
    eor w3, w3, w11
    eor w4, w4, w12
    stp w3, w4, [x0]
    ldp w11, w12, [x0, #8]
    eor w5, w5, w11
    eor w6, w6, w12
    stp w5, w6, [x0, #8]
    ldp w11, w12, [x0, #16]
    eor w7, w7, w11
    eor w8, w8, w12
    stp w7, w8, [x0, #16]
    ldp w11, w12, [x0, #24]
    eor w9, w9, w11
    eor w10, w10, w12
    stp w9, w10, [x0, #24]
    add x1, x1, #64
    subs x2, x2, #1
    b.ne 1b
    add sp, sp, #288
9:
    ret

#ifndef PQF_SM3_RING
/* v8-v15 are untouched, so no callee-saved SIMD spills are needed. */
.macro rol dst, src, n
    shl \dst\().4s, \src\().4s, #\n
    usra \dst\().4s, \src\().4s, #(32-\n)
.endm
.p2align 4
.globl SYM(pqf_sm3_compress4)
SYM(pqf_sm3_compress4):
    sub sp, sp, #1088
    .set j, 0
    .rept 16
        ldr q16, [x1, #(j*16)]
        str q16, [sp, #(j*16)]
        .set j, j+1
    .endr
    .set j, 16
    .rept 52
        ldr q16, [sp, #((j-16)*16)]
        ldr q17, [sp, #((j-9)*16)]
        ldr q18, [sp, #((j-3)*16)]
        eor v16.16b, v16.16b, v17.16b
        rol v19, v18, 15
        eor v16.16b, v16.16b, v19.16b
        rol v17, v16, 15
        rol v18, v16, 23
        eor v17.16b, v17.16b, v16.16b
        eor v17.16b, v17.16b, v18.16b
        ldr q18, [sp, #((j-13)*16)]
        ldr q19, [sp, #((j-6)*16)]
        rol v20, v18, 7
        eor v17.16b, v17.16b, v20.16b
        eor v17.16b, v17.16b, v19.16b
        str q17, [sp, #(j*16)]
        .set j, j+1
    .endr
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    .set j, 0
    .rept 64
        .if j < 16
            .set t, 0x79cc4519
        .else
            .set t, 0x7a879d8a
        .endif
        .set tj, ((t << (j%32)) | (t >> ((32-(j%32))%32))) & 0xffffffff
        movz w2, #(tj & 65535)
        movk w2, #((tj >> 16) & 65535), lsl #16
        dup v23.4s, w2
        rol v16, v0, 12
        add v17.4s, v16.4s, v4.4s
        add v17.4s, v17.4s, v23.4s
        rol v18, v17, 7
        eor v19.16b, v18.16b, v16.16b
        .if j < 16
            eor v20.16b, v0.16b, v1.16b
            eor v20.16b, v20.16b, v2.16b
            eor v21.16b, v4.16b, v5.16b
            eor v21.16b, v21.16b, v6.16b
        .else
            eor v20.16b, v1.16b, v2.16b
            and v20.16b, v20.16b, v0.16b
            and v22.16b, v1.16b, v2.16b
            eor v20.16b, v20.16b, v22.16b
            eor v21.16b, v5.16b, v6.16b
            and v21.16b, v21.16b, v4.16b
            eor v21.16b, v21.16b, v6.16b
        .endif
        add v20.4s, v20.4s, v3.4s
        add v20.4s, v20.4s, v19.4s
        ldr q22, [sp, #(j*16)]
        ldr q23, [sp, #((j+4)*16)]
        eor v23.16b, v23.16b, v22.16b
        add v20.4s, v20.4s, v23.4s
        add v21.4s, v21.4s, v7.4s
        add v21.4s, v21.4s, v18.4s
        add v21.4s, v21.4s, v22.4s
        mov v3.16b, v2.16b
        rol v2, v1, 9
        mov v1.16b, v0.16b
        mov v0.16b, v20.16b
        mov v7.16b, v6.16b
        rol v6, v5, 19
        mov v5.16b, v4.16b
        rol v16, v21, 9
        rol v17, v21, 17
        eor v4.16b, v21.16b, v16.16b
        eor v4.16b, v4.16b, v17.16b
        .set j, j+1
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
#include "sm3_ring.inc"
#endif
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
