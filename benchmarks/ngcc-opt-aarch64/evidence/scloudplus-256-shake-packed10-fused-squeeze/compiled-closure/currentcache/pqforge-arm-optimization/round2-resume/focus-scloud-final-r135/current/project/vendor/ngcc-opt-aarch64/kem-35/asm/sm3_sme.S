/* Mechanically widened from the hand-written AdvSIMD kernel.
 * Streaming SVE2 only; never uses SVE-SHA3 or FEAT_SM3. */
.arch armv9.2-a+sme2
#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.macro SROT dst,src,n
    lsl z\dst\().s, z\src\().s, #\n
    lsr z15.s, z\src\().s, #(32-\n)
    orr z\dst\().d, z\dst\().d, z15.d
.endm
.macro EXPAND a,b,c,d,e
    SROT 8,\c,15
    mov z9.d, z\a\().d
    eor3 z9.d, z9.d, z\b\().d, z8.d
    SROT 10,9,15
    SROT 11,9,23
    SROT 12,\d,7
    eor3 z9.d, z9.d, z10.d, z11.d
    mov z\a\().d, z9.d
    eor3 z\a\().d, z\a\().d, z12.d, z\e\().d
.endm
.macro SROUND a,b,c,d,e,f,g,h,late,wi,wp
    ld1rw {z8.s}, p0/z, [x2]
    add x2, x2, #4
    SROT 9,\a,12
    add z10.s, z9.s, z\e\().s
    add z10.s, z10.s, z8.s
    SROT 14,10,7
    mov z10.d, z14.d
    eor z11.d, z10.d, z9.d
    eor z8.d, z\wi\().d, z\wp\().d
.if \late
    eor z12.d, z\a\().d, z\b\().d
    and z13.d, z\a\().d, z\b\().d
    and z12.d, z12.d, z\c\().d
    orr z12.d, z12.d, z13.d
    eor z13.d, z\f\().d, z\g\().d
    and z13.d, z13.d, z\e\().d
    eor z13.d, z13.d, z\g\().d
.else
    mov z12.d, z\a\().d
    eor3 z12.d, z12.d, z\b\().d, z\c\().d
    mov z13.d, z\e\().d
    eor3 z13.d, z13.d, z\f\().d, z\g\().d
.endif
    add z12.s, z12.s, z\d\().s
    add z12.s, z12.s, z11.s
    add z\d\().s, z12.s, z8.s
    add z13.s, z13.s, z\h\().s
    add z13.s, z13.s, z10.s
    add z13.s, z13.s, z\wi\().s
    SROT 14,13,9
    eor z\h\().d, z13.d, z14.d
    SROT 14,13,17
    eor z\h\().d, z\h\().d, z14.d
    SROT 14,\b,9
    mov z\b\().d, z14.d
    SROT 14,\f,19
    mov z\f\().d, z14.d
.endm
.p2align 4
.globl SYM(pqf_scloud_sm3_compress16)
SYM(pqf_scloud_sm3_compress16):
    mov x9, #0
    b Lstart
.p2align 4
.globl SYM(pqf_scloud_sm3_expand16)
/* x0: IV[8][16], x1: padded row words[16][16], x2: output[blocks][8][16],
 * x3: number of 64-byte counter pairs. Row seed is exactly 16 bytes.
 * Sixteen lanes are eight rows times two adjacent big-endian counters. */
SYM(pqf_scloud_sm3_expand16):
    mov x9, x2
    mov x11, x3
    mov w13, #1
Lstart:
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    smstart sm
    cntw x2
    cmp x2, #16
    b.ne Lbad
    ptrue p0.s
Lblock:
    ldr z0, [x0, #0, mul vl]
    ldr z1, [x0, #1, mul vl]
    ldr z2, [x0, #2, mul vl]
    ldr z3, [x0, #3, mul vl]
    ldr z4, [x0, #4, mul vl]
    ldr z5, [x0, #5, mul vl]
    ldr z6, [x0, #6, mul vl]
    ldr z7, [x0, #7, mul vl]
    ldr z16, [x1, #0, mul vl]
    ldr z17, [x1, #1, mul vl]
    ldr z18, [x1, #2, mul vl]
    ldr z19, [x1, #3, mul vl]
    ldr z20, [x1, #4, mul vl]
    ldr z21, [x1, #5, mul vl]
    ldr z22, [x1, #6, mul vl]
    ldr z23, [x1, #7, mul vl]
    ldr z24, [x1, #8, mul vl]
    ldr z25, [x1, #9, mul vl]
    ldr z26, [x1, #10, mul vl]
    ldr z27, [x1, #11, mul vl]
    ldr z28, [x1, #12, mul vl]
    ldr z29, [x1, #13, mul vl]
    ldr z30, [x1, #14, mul vl]
    ldr z31, [x1, #15, mul vl]
    cbz x9, Lrounds
    index z21.s, #0, #1
    lsr z21.s, z21.s, #3
    dup z15.s, w13
    add z21.s, z21.s, z15.s
Lrounds:
#if defined(__APPLE__)
    adrp x2, Ltj@PAGE
    add x2, x2, Ltj@PAGEOFF
#else
    adrp x2, Ltj
    add x2, x2, :lo12:Ltj
#endif
    SROUND 0,1,2,3,4,5,6,7,0,16,20
    SROUND 3,0,1,2,7,4,5,6,0,17,21
    SROUND 2,3,0,1,6,7,4,5,0,18,22
    SROUND 1,2,3,0,5,6,7,4,0,19,23
    SROUND 0,1,2,3,4,5,6,7,0,20,24
    SROUND 3,0,1,2,7,4,5,6,0,21,25
    SROUND 2,3,0,1,6,7,4,5,0,22,26
    SROUND 1,2,3,0,5,6,7,4,0,23,27
    SROUND 0,1,2,3,4,5,6,7,0,24,28
    SROUND 3,0,1,2,7,4,5,6,0,25,29
    SROUND 2,3,0,1,6,7,4,5,0,26,30
    SROUND 1,2,3,0,5,6,7,4,0,27,31
    EXPAND 16,23,29,19,26
    SROUND 0,1,2,3,4,5,6,7,0,28,16
    EXPAND 17,24,30,20,27
    SROUND 3,0,1,2,7,4,5,6,0,29,17
    EXPAND 18,25,31,21,28
    SROUND 2,3,0,1,6,7,4,5,0,30,18
    EXPAND 19,26,16,22,29
    SROUND 1,2,3,0,5,6,7,4,0,31,19
    /* A 16-word resident ring; expand W[j+4] just before its first use. */
    .rept 3
    EXPAND 20,27,17,23,30
    SROUND 0,1,2,3,4,5,6,7,1,16,20
    EXPAND 21,28,18,24,31
    SROUND 3,0,1,2,7,4,5,6,1,17,21
    EXPAND 22,29,19,25,16
    SROUND 2,3,0,1,6,7,4,5,1,18,22
    EXPAND 23,30,20,26,17
    SROUND 1,2,3,0,5,6,7,4,1,19,23
    EXPAND 24,31,21,27,18
    SROUND 0,1,2,3,4,5,6,7,1,20,24
    EXPAND 25,16,22,28,19
    SROUND 3,0,1,2,7,4,5,6,1,21,25
    EXPAND 26,17,23,29,20
    SROUND 2,3,0,1,6,7,4,5,1,22,26
    EXPAND 27,18,24,30,21
    SROUND 1,2,3,0,5,6,7,4,1,23,27
    EXPAND 28,19,25,31,22
    SROUND 0,1,2,3,4,5,6,7,1,24,28
    EXPAND 29,20,26,16,23
    SROUND 3,0,1,2,7,4,5,6,1,25,29
    EXPAND 30,21,27,17,24
    SROUND 2,3,0,1,6,7,4,5,1,26,30
    EXPAND 31,22,28,18,25
    SROUND 1,2,3,0,5,6,7,4,1,27,31
    EXPAND 16,23,29,19,26
    SROUND 0,1,2,3,4,5,6,7,1,28,16
    EXPAND 17,24,30,20,27
    SROUND 3,0,1,2,7,4,5,6,1,29,17
    EXPAND 18,25,31,21,28
    SROUND 2,3,0,1,6,7,4,5,1,30,18
    EXPAND 19,26,16,22,29
    SROUND 1,2,3,0,5,6,7,4,1,31,19
    .endr
    ldr z16, [x0, #0, mul vl]
    ldr z17, [x0, #1, mul vl]
    ldr z18, [x0, #2, mul vl]
    ldr z19, [x0, #3, mul vl]
    ldr z20, [x0, #4, mul vl]
    ldr z21, [x0, #5, mul vl]
    ldr z22, [x0, #6, mul vl]
    ldr z23, [x0, #7, mul vl]
    eor z0.d, z0.d, z16.d
    eor z1.d, z1.d, z17.d
    eor z2.d, z2.d, z18.d
    eor z3.d, z3.d, z19.d
    eor z4.d, z4.d, z20.d
    eor z5.d, z5.d, z21.d
    eor z6.d, z6.d, z22.d
    eor z7.d, z7.d, z23.d
    cbz x9, Lstate
    .irp r,0,1,2,3,4,5,6,7
    str z\r, [x9, #\r, mul vl]
    .endr
    add x9, x9, #512
    add w13, w13, #2
    subs x11, x11, #1
    b.ne Lblock
    mov w0, #0
    b Ldone
Lstate:
    str z0, [x0, #0, mul vl]
    str z1, [x0, #1, mul vl]
    str z2, [x0, #2, mul vl]
    str z3, [x0, #3, mul vl]
    str z4, [x0, #4, mul vl]
    str z5, [x0, #5, mul vl]
    str z6, [x0, #6, mul vl]
    str z7, [x0, #7, mul vl]
    mov w0, #0
    b Ldone
Lbad:
    mov w0, #1
Ldone:
    smstop sm
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
Ltj:
    .word 0x79cc4519,0xf3988a32,0xe7311465,0xce6228cb
    .word 0x9cc45197,0x3988a32f,0x7311465e,0xe6228cbc
    .word 0xcc451979,0x988a32f3,0x311465e7,0x6228cbce
    .word 0xc451979c,0x88a32f39,0x11465e73,0x228cbce6
    .word 0x9d8a7a87,0x3b14f50f,0x7629ea1e,0xec53d43c
    .word 0xd8a7a879,0xb14f50f3,0x629ea1e7,0xc53d43ce
    .word 0x8a7a879d,0x14f50f3b,0x29ea1e76,0x53d43cec
    .word 0xa7a879d8,0x4f50f3b1,0x9ea1e762,0x3d43cec5
    .word 0x7a879d8a,0xf50f3b14,0xea1e7629,0xd43cec53
    .word 0xa879d8a7,0x50f3b14f,0xa1e7629e,0x43cec53d
    .word 0x879d8a7a,0x0f3b14f5,0x1e7629ea,0x3cec53d4
    .word 0x79d8a7a8,0xf3b14f50,0xe7629ea1,0xcec53d43
    .word 0x9d8a7a87,0x3b14f50f,0x7629ea1e,0xec53d43c
    .word 0xd8a7a879,0xb14f50f3,0x629ea1e7,0xc53d43ce
    .word 0x8a7a879d,0x14f50f3b,0x29ea1e76,0x53d43cec
    .word 0xa7a879d8,0x4f50f3b1,0x9ea1e762,0x3d43cec5
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
