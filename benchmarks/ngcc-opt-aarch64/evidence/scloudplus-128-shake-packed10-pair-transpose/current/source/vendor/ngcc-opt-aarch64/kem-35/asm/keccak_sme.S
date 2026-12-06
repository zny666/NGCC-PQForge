/* Mechanically widened from the hand-written AdvSIMD kernel.
 * Streaming SVE2 only; never uses SVE-SHA3 or FEAT_SM3. */
.arch armv9.2-a+sme2
#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.macro PARITY tmp,a,b,c,d,e
    mov z\tmp\().d, z\a\().d
    eor3 z\tmp\().d, z\tmp\().d, z\b\().d, z\c\().d
    eor3 z\tmp\().d, z\tmp\().d, z\d\().d, z\e\().d
.endm
.macro THETA a,b,c,d,e
    eor z\a\().d, z\a\().d, z30.d
    eor z\b\().d, z\b\().d, z30.d
    eor z\c\().d, z\c\().d, z30.d
    eor z\d\().d, z\d\().d, z30.d
    eor z\e\().d, z\e\().d, z30.d
.endm
.macro ROT a,n
    xar z\a\().d, z\a\().d, z31.d, #(64-\n)
.endm
.macro CHI a,b,c,d,e
    mov z25.d, z\a\().d
    mov z26.d, z\b\().d
    bcax z\a\().d, z\a\().d, z\c\().d, z26.d
    bcax z\b\().d, z\b\().d, z\d\().d, z\c\().d
    bcax z\c\().d, z\c\().d, z\e\().d, z\d\().d
    bcax z\d\().d, z\d\().d, z25.d, z\e\().d
    bcax z\e\().d, z\e\().d, z26.d, z25.d
.endm
/* Pi is a compile-time register renaming, with order 24. No lane moves. */
.macro KROUND a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y
    PARITY 25,\a,\f,\k,\p,\u
    PARITY 26,\b,\g,\l,\q,\v
    PARITY 27,\c,\h,\m,\r,\w
    PARITY 28,\d,\i,\n,\s,\x
    PARITY 29,\e,\j,\o,\t,\y
    mov z30.d, z26.d
    xar z30.d, z30.d, z31.d, #63
    eor z30.d, z30.d, z29.d
    THETA \a,\f,\k,\p,\u
    mov z30.d, z27.d
    xar z30.d, z30.d, z31.d, #63
    eor z30.d, z30.d, z25.d
    THETA \b,\g,\l,\q,\v
    mov z30.d, z28.d
    xar z30.d, z30.d, z31.d, #63
    eor z30.d, z30.d, z26.d
    THETA \c,\h,\m,\r,\w
    mov z30.d, z29.d
    xar z30.d, z30.d, z31.d, #63
    eor z30.d, z30.d, z27.d
    THETA \d,\i,\n,\s,\x
    mov z30.d, z25.d
    xar z30.d, z30.d, z31.d, #63
    eor z30.d, z30.d, z28.d
    THETA \e,\j,\o,\t,\y
    ROT \b,1
    ROT \c,62
    ROT \d,28
    ROT \e,27
    ROT \f,36
    ROT \g,44
    ROT \h,6
    ROT \i,55
    ROT \j,20
    ROT \k,3
    ROT \l,10
    ROT \m,43
    ROT \n,25
    ROT \o,39
    ROT \p,41
    ROT \q,45
    ROT \r,15
    ROT \s,21
    ROT \t,8
    ROT \u,18
    ROT \v,2
    ROT \w,61
    ROT \x,56
    ROT \y,14
    CHI \a,\g,\m,\s,\y
    CHI \d,\j,\k,\q,\w
    CHI \b,\h,\n,\t,\u
    CHI \e,\f,\l,\r,\x
    CHI \c,\i,\o,\p,\v
    ld1rd {z30.d}, p0/z, [x1]
    add x1, x1, #8
    eor z\a\().d, z\a\().d, z30.d
.endm
.p2align 4
.globl SYM(pqf_scloud_keccak8)
SYM(pqf_scloud_keccak8):
    mov x4, #0
    b Lstart
.p2align 4
.globl SYM(pqf_scloud_keccak8_squeeze)
/* x1: block-major outputs[blocks][21][8], x3: full 168-byte blocks.
 * Base streaming SVE has no scatter stores; the caller transposes afterward. */
SYM(pqf_scloud_keccak8_squeeze):
    mov x4, x1
    mov x5, x2
    mov x6, x3
Lstart:
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    smstart sm
    cntd x2
    cmp x2, #8
    b.ne Lbad
    ptrue p0.d
    ldr z0, [x0, #0, mul vl]
    ldr z1, [x0, #1, mul vl]
    ldr z2, [x0, #2, mul vl]
    ldr z3, [x0, #3, mul vl]
    ldr z4, [x0, #4, mul vl]
    ldr z5, [x0, #5, mul vl]
    ldr z6, [x0, #6, mul vl]
    ldr z7, [x0, #7, mul vl]
    ldr z8, [x0, #8, mul vl]
    ldr z9, [x0, #9, mul vl]
    ldr z10, [x0, #10, mul vl]
    ldr z11, [x0, #11, mul vl]
    ldr z12, [x0, #12, mul vl]
    ldr z13, [x0, #13, mul vl]
    ldr z14, [x0, #14, mul vl]
    ldr z15, [x0, #15, mul vl]
    ldr z16, [x0, #16, mul vl]
    ldr z17, [x0, #17, mul vl]
    ldr z18, [x0, #18, mul vl]
    ldr z19, [x0, #19, mul vl]
    ldr z20, [x0, #20, mul vl]
    ldr z21, [x0, #21, mul vl]
    ldr z22, [x0, #22, mul vl]
    ldr z23, [x0, #23, mul vl]
    ldr z24, [x0, #24, mul vl]
Lpermute:
#if defined(__APPLE__)
    adrp x1, Lrc@PAGE
    add x1, x1, Lrc@PAGEOFF
#else
    adrp x1, Lrc
    add x1, x1, :lo12:Lrc
#endif
    dup z31.d, #0
    KROUND 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24
    KROUND 0,6,12,18,24,3,9,10,16,22,1,7,13,19,20,4,5,11,17,23,2,8,14,15,21
    KROUND 0,9,13,17,21,18,22,1,5,14,6,10,19,23,2,24,3,7,11,15,12,16,20,4,8
    KROUND 0,22,19,11,8,17,14,6,3,20,9,1,23,15,12,21,18,10,7,4,13,5,2,24,16
    KROUND 0,14,23,7,16,11,20,9,18,2,22,6,15,4,13,8,17,1,10,24,19,3,12,21,5
    KROUND 0,20,15,10,5,7,2,22,17,12,14,9,4,24,19,16,11,6,1,21,23,18,13,8,3
    KROUND 0,2,4,1,3,10,12,14,11,13,20,22,24,21,23,5,7,9,6,8,15,17,19,16,18
    KROUND 0,12,24,6,18,1,13,20,7,19,2,14,21,8,15,3,10,22,9,16,4,11,23,5,17
    KROUND 0,13,21,9,17,6,19,2,10,23,12,20,8,16,4,18,1,14,22,5,24,7,15,3,11
    KROUND 0,19,8,22,11,9,23,12,1,15,13,2,16,5,24,17,6,20,14,3,21,10,4,18,7
    KROUND 0,23,16,14,7,22,15,13,6,4,19,12,5,3,21,11,9,2,20,18,8,1,24,17,10
    KROUND 0,15,5,20,10,14,4,19,9,24,23,13,3,18,8,7,22,12,2,17,16,6,21,11,1
    KROUND 0,4,3,2,1,20,24,23,22,21,15,19,18,17,16,10,14,13,12,11,5,9,8,7,6
    KROUND 0,24,18,12,6,2,21,15,14,8,4,23,17,11,5,1,20,19,13,7,3,22,16,10,9
    KROUND 0,21,17,13,9,12,8,4,20,16,24,15,11,7,3,6,2,23,19,10,18,14,5,1,22
    KROUND 0,8,11,19,22,13,16,24,2,5,21,4,7,10,18,9,12,15,23,1,17,20,3,6,14
    KROUND 0,16,7,23,14,19,5,21,12,3,8,24,10,1,17,22,13,4,15,6,11,2,18,9,20
    KROUND 0,5,10,15,20,23,3,8,13,18,16,21,1,6,11,14,19,24,4,9,7,12,17,22,2
    KROUND 0,3,1,4,2,15,18,16,19,17,5,8,6,9,7,20,23,21,24,22,10,13,11,14,12
    KROUND 0,18,6,24,12,4,17,5,23,11,3,16,9,22,10,2,15,8,21,14,1,19,7,20,13
    KROUND 0,17,9,21,13,24,11,3,15,7,18,5,22,14,1,12,4,16,8,20,6,23,10,2,19
    KROUND 0,11,22,8,19,21,7,18,4,10,17,3,14,20,6,13,24,5,16,2,9,15,1,12,23
    KROUND 0,7,14,16,23,8,10,17,24,1,11,18,20,2,9,19,21,3,5,12,22,4,6,13,15
    KROUND 0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4
    cbz x4, Lstate
    .irp r,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20
    str z\r, [x4, #\r, mul vl]
    .endr
    add x4, x4, #1344
    subs x6, x6, #1
    b.ne Lpermute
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
    str z8, [x0, #8, mul vl]
    str z9, [x0, #9, mul vl]
    str z10, [x0, #10, mul vl]
    str z11, [x0, #11, mul vl]
    str z12, [x0, #12, mul vl]
    str z13, [x0, #13, mul vl]
    str z14, [x0, #14, mul vl]
    str z15, [x0, #15, mul vl]
    str z16, [x0, #16, mul vl]
    str z17, [x0, #17, mul vl]
    str z18, [x0, #18, mul vl]
    str z19, [x0, #19, mul vl]
    str z20, [x0, #20, mul vl]
    str z21, [x0, #21, mul vl]
    str z22, [x0, #22, mul vl]
    str z23, [x0, #23, mul vl]
    str z24, [x0, #24, mul vl]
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
.p2align 3
Lrc:
    .quad 0x0000000000000001,0x0000000000008082
    .quad 0x800000000000808a,0x8000000080008000
    .quad 0x000000000000808b,0x0000000080000001
    .quad 0x8000000080008081,0x8000000000008009
    .quad 0x000000000000008a,0x0000000000000088
    .quad 0x0000000080008009,0x000000008000000a
    .quad 0x000000008000808b,0x800000000000008b
    .quad 0x8000000000008089,0x8000000000008003
    .quad 0x8000000000008002,0x8000000000000080
    .quad 0x000000000000800a,0x800000008000000a
    .quad 0x8000000080008081,0x8000000000008080
    .quad 0x0000000080000001,0x8000000080008008
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
