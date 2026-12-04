/* Keccak-f[1600], all 25 lanes resident in SIMD registers.
 * EOR3 theta, XAR rho, BCAX chi; preserve AAPCS64 d8-d15.
 * x0 = 25 little-endian uint64_t lanes, x1 = 24 round constants. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_aigis_keccak)
SYM(pqf_aigis_keccak):
    sub sp, sp, #64
    stp d8, d9, [sp]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    .set off, 0
    .irp r, 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24
    ldr d\r, [x0, #off]
    .set off, off+8
    .endr
    mov w2, #24
1:
    eor3 v25.16b, v0.16b, v5.16b, v10.16b
    eor3 v25.16b, v25.16b, v15.16b, v20.16b
    eor3 v26.16b, v1.16b, v6.16b, v11.16b
    eor3 v26.16b, v26.16b, v16.16b, v21.16b
    eor3 v27.16b, v2.16b, v7.16b, v12.16b
    eor3 v27.16b, v27.16b, v17.16b, v22.16b
    eor3 v28.16b, v3.16b, v8.16b, v13.16b
    eor3 v28.16b, v28.16b, v18.16b, v23.16b
    eor3 v29.16b, v4.16b, v9.16b, v14.16b
    eor3 v29.16b, v29.16b, v19.16b, v24.16b
    .macro theta prev, next, a,b,c,d,e
    ushr v30.2d, \next\().2d, #63
    sli v30.2d, \next\().2d, #1
    eor v30.16b, v30.16b, \prev\().16b
    eor \a\().16b, \a\().16b, v30.16b
    eor \b\().16b, \b\().16b, v30.16b
    eor \c\().16b, \c\().16b, v30.16b
    eor \d\().16b, \d\().16b, v30.16b
    eor \e\().16b, \e\().16b, v30.16b
    .endm
    theta v29,v26,v0,v5,v10,v15,v20
    theta v25,v27,v1,v6,v11,v16,v21
    theta v26,v28,v2,v7,v12,v17,v22
    theta v27,v29,v3,v8,v13,v18,v23
    theta v28,v25,v4,v9,v14,v19,v24
    movi v29.2d, #0
    mov v30.16b, v1.16b
    .macro rho target, rotation
    mov v31.16b, \target\().16b
    xar \target\().2d, v30.2d, v29.2d, #(64-\rotation)
    mov v30.16b, v31.16b
    .endm
    rho v10,1
    rho v7,3
    rho v11,6
    rho v17,10
    rho v18,15
    rho v3,21
    rho v5,28
    rho v16,36
    rho v8,45
    rho v21,55
    rho v24,2
    rho v4,14
    rho v15,27
    rho v23,41
    rho v19,56
    rho v13,8
    rho v12,25
    rho v2,43
    rho v20,62
    rho v14,18
    rho v22,39
    rho v9,61
    rho v6,20
    rho v1,44
    .macro chi a,b,c,d,e
    mov v25.16b, \a\().16b
    mov v26.16b, \b\().16b
    mov v27.16b, \c\().16b
    mov v28.16b, \d\().16b
    mov v29.16b, \e\().16b
    bcax \a\().16b, v25.16b, v27.16b, v26.16b
    bcax \b\().16b, v26.16b, v28.16b, v27.16b
    bcax \c\().16b, v27.16b, v29.16b, v28.16b
    bcax \d\().16b, v28.16b, v25.16b, v29.16b
    bcax \e\().16b, v29.16b, v26.16b, v25.16b
    .endm
    chi v0,v1,v2,v3,v4
    chi v5,v6,v7,v8,v9
    chi v10,v11,v12,v13,v14
    chi v15,v16,v17,v18,v19
    chi v20,v21,v22,v23,v24
    ldr d25, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    subs w2, w2, #1
    b.ne 1b
    .set off, 0
    .irp r, 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24
    str d\r, [x0, #off]
    .set off, off+8
    .endr
    ldp d8, d9, [sp]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
