/* Neulaser: wrap32 nonlinear F and reduction modulo 2^32-5.
 * Leaf ABI: x0-x17 only; no platform register or callee-saved registers.
 */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_nl_red64)
SYM(pqf_nl_red64):
    lsr x1, x0, #32
    mov w0, w0
    add x1, x1, x1, lsl #2
    add x0, x0, x1
    lsr x1, x0, #32
    mov w0, w0
    add x1, x1, x1, lsl #2
    add x0, x0, x1
    mov w2, #0xfffffffb
    subs x1, x0, x2
    csel x0, x1, x0, hs
    ret

.p2align 4
.globl SYM(pqf_nl_linear)
SYM(pqf_nl_linear):
    ldr w1, [x0]
    ldr w2, [x0, #16]
    ldr w3, [x0, #36]
    ldr w4, [x0, #52]
    ldr w5, [x0, #60]
    add x1, x1, x1, lsl #13
    add x2, x2, x2, lsl #24
    add x4, x4, x4, lsl #3
    add x1, x1, x2
    add x1, x1, x3, lsl #22
    add x1, x1, x4
    add x0, x1, x5, lsl #19
    b SYM(pqf_nl_red64)

.macro SUBWORD dst, src
    ubfx w11, \src, #24, #8
    ldrb \dst, [x4, w11, uxtw]
    ubfx w11, \src, #16, #8
    ldrb w12, [x4, w11, uxtw]
    orr \dst, w12, \dst, lsl #8
    ubfx w11, \src, #8, #8
    ldrb w12, [x4, w11, uxtw]
    orr \dst, w12, \dst, lsl #8
    and w11, \src, #255
    ldrb w12, [x4, w11, uxtw]
    orr \dst, w12, \dst, lsl #8
.endm
.p2align 4
.globl SYM(pqf_nl_sbox_word)
SYM(pqf_nl_sbox_word):
#ifdef __APPLE__
    adrp x4, L_nl_sbox@PAGE
    add x4, x4, L_nl_sbox@PAGEOFF
#else
    adrp x4, L_nl_sbox
    add x4, x4, :lo12:L_nl_sbox
#endif
    SUBWORD w9, w0
    mov w0, w9
    ret
.p2align 4
.globl SYM(pqf_nl_f)
SYM(pqf_nl_f):
#ifdef __APPLE__
    adrp x4, L_nl_sbox@PAGE
    add x4, x4, L_nl_sbox@PAGEOFF
#else
    adrp x4, L_nl_sbox
    add x4, x4, :lo12:L_nl_sbox
#endif
    add w5, w0, w1
    eor w6, w2, w3
    lsl w7, w5, #16
    orr w7, w7, w6, lsr #16
    lsl w8, w6, #16
    orr w8, w8, w5, lsr #16
    eor w5, w7, w7, ror #30
    eor w5, w5, w7, ror #22
    eor w5, w5, w7, ror #14
    eor w5, w5, w7, ror #8
    eor w6, w8, w8, ror #24
    eor w6, w6, w8, ror #18
    eor w6, w6, w8, ror #10
    eor w6, w6, w8, ror #2
    SUBWORD w9, w5
    SUBWORD w10, w6
    eor w9, w9, w1, ror #24
    add w0, w9, w10
    ret
.p2align 4
.globl SYM(pqf_nl_f4)
SYM(pqf_nl_f4):
    mov x2, #1
    b L_nl_fbatch_load
.p2align 4
.globl SYM(pqf_nl_fbatch)
SYM(pqf_nl_fbatch):
    /* The unsigned count occupies w2; AAPCS64 leaves upper bits unspecified. */
    mov w2, w2
    cbz x2, L_nl_fbatch_return
L_nl_fbatch_load:
#ifdef __APPLE__
    adrp x4, L_nl_sbox@PAGE
    add x4, x4, L_nl_sbox@PAGEOFF
#else
    adrp x4, L_nl_sbox
    add x4, x4, :lo12:L_nl_sbox
#endif
    ldp q16, q17, [x4, #0]
    ldp q18, q19, [x4, #32]
    ldp q20, q21, [x4, #64]
    ldp q22, q23, [x4, #96]
    ldp q24, q25, [x4, #128]
    ldp q26, q27, [x4, #160]
    ldp q28, q29, [x4, #192]
    ldp q30, q31, [x4, #224]
L_nl_fbatch_loop:
    ldp q0, q1, [x1]
    ldp q2, q3, [x1, #32]
    add v0.4s, v0.4s, v1.4s
    eor v2.16b, v2.16b, v3.16b
    shl v3.4s, v0.4s, #16
    ushr v4.4s, v2.4s, #16
    orr v3.16b, v3.16b, v4.16b
    shl v4.4s, v2.4s, #16
    ushr v0.4s, v0.4s, #16
    orr v4.16b, v4.16b, v0.16b
    ushr v0.4s, v3.4s, #30
    sli v0.4s, v3.4s, #2
    ushr v2.4s, v3.4s, #22
    sli v2.4s, v3.4s, #10
    ushr v5.4s, v3.4s, #14
    sli v5.4s, v3.4s, #18
    eor3 v0.16b, v0.16b, v2.16b, v5.16b
    ushr v2.4s, v3.4s, #8
    sli v2.4s, v3.4s, #24
    eor3 v3.16b, v3.16b, v0.16b, v2.16b
    ushr v0.4s, v4.4s, #24
    sli v0.4s, v4.4s, #8
    ushr v2.4s, v4.4s, #18
    sli v2.4s, v4.4s, #14
    ushr v5.4s, v4.4s, #10
    sli v5.4s, v4.4s, #22
    eor3 v0.16b, v0.16b, v2.16b, v5.16b
    ushr v2.4s, v4.4s, #2
    sli v2.4s, v4.4s, #30
    eor3 v4.16b, v4.16b, v0.16b, v2.16b
    movi v7.16b, #64
    tbl v0.16b, {v16.16b, v17.16b, v18.16b, v19.16b}, v3.16b
    sub v3.16b, v3.16b, v7.16b
    tbx v0.16b, {v20.16b, v21.16b, v22.16b, v23.16b}, v3.16b
    sub v3.16b, v3.16b, v7.16b
    tbx v0.16b, {v24.16b, v25.16b, v26.16b, v27.16b}, v3.16b
    sub v3.16b, v3.16b, v7.16b
    tbx v0.16b, {v28.16b, v29.16b, v30.16b, v31.16b}, v3.16b
    tbl v2.16b, {v16.16b, v17.16b, v18.16b, v19.16b}, v4.16b
    sub v4.16b, v4.16b, v7.16b
    tbx v2.16b, {v20.16b, v21.16b, v22.16b, v23.16b}, v4.16b
    sub v4.16b, v4.16b, v7.16b
    tbx v2.16b, {v24.16b, v25.16b, v26.16b, v27.16b}, v4.16b
    sub v4.16b, v4.16b, v7.16b
    tbx v2.16b, {v28.16b, v29.16b, v30.16b, v31.16b}, v4.16b
    ushr v3.4s, v1.4s, #24
    sli v3.4s, v1.4s, #8
    eor v0.16b, v0.16b, v3.16b
    add v0.4s, v0.4s, v2.4s
    str q0, [x0], #16
    add x1, x1, #64
    subs x2, x2, #1
    b.ne L_nl_fbatch_loop
L_nl_fbatch_return:
    ret

.p2align 4
L_nl_sbox:
    .byte 0xa7,0x12,0x9b,0x70,0xb9,0xea,0x4c,0x73,0x4e,0x14,0x01,0x33,0x52,0x31,0x2b,0x9c
    .byte 0xb5,0xf5,0x98,0x21,0xf4,0xbe,0x0b,0x2a,0xbb,0xac,0xec,0x8d,0xe1,0x90,0x3a,0x38
    .byte 0x48,0xd2,0x68,0x0f,0xde,0x56,0xe4,0x0e,0xe8,0xed,0xcd,0xe5,0xf1,0x05,0x61,0x86
    .byte 0xa9,0x13,0x22,0x2d,0x02,0x9e,0xb2,0x7e,0x84,0xdc,0x3c,0x1e,0x69,0xe7,0x8e,0xeb
    .byte 0xb6,0xd8,0xfb,0xbf,0xa6,0x4a,0x15,0x23,0xfd,0xa4,0x5f,0x71,0xe0,0x8b,0x95,0xb8
    .byte 0xe6,0x08,0x82,0x34,0x92,0x65,0x60,0xe9,0x8c,0xab,0x10,0xc1,0xc4,0x0c,0x37,0x4f
    .byte 0x46,0xd6,0x1b,0x30,0x83,0x7b,0xe2,0xa5,0x93,0x3f,0xdd,0xcf,0xcb,0xf7,0xad,0xb3
    .byte 0xd0,0x47,0x1a,0xc6,0x6a,0xb0,0x9d,0x7d,0x26,0x64,0x87,0x25,0xd5,0x99,0x81,0xfa
    .byte 0x2f,0x28,0xfe,0xee,0x89,0x39,0x4d,0xf6,0x27,0xf2,0x51,0x19,0x18,0xd9,0x03,0x7f
    .byte 0x8a,0xd1,0xc0,0x43,0x3d,0xc3,0xcc,0xc5,0x04,0x55,0xb1,0x3e,0x58,0xbc,0xce,0xaa
    .byte 0x07,0x42,0x96,0x77,0xd3,0x6e,0x88,0x45,0xdb,0x1d,0x20,0x6f,0x44,0xdf,0x66,0xa8
    .byte 0x32,0x54,0xa1,0x0a,0x7c,0x63,0x94,0x97,0xf0,0x76,0x72,0x6b,0xef,0x3b,0x35,0x80
    .byte 0x57,0x74,0x1f,0x36,0xf9,0xaf,0x6c,0x06,0x53,0x24,0xc9,0xf3,0xe3,0xc7,0x40,0xfc
    .byte 0x5b,0x16,0x0d,0xda,0x9a,0xc8,0x75,0xf8,0x91,0xbd,0x8f,0x59,0xa2,0xae,0x4b,0xa3
    .byte 0x1c,0xff,0xd7,0x50,0x79,0x2e,0x17,0x85,0x41,0x9f,0x2c,0x5c,0xba,0x7a,0xca,0x6d
    .byte 0x67,0x11,0xa0,0xc2,0xb7,0x29,0x00,0x49,0x78,0x62,0x5e,0x5a,0xb4,0xd4,0x09,0x5d
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
