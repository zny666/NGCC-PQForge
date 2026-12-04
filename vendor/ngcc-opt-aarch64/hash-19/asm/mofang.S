/* AdvSIMD MoFang: register-cycle schedules, paired even/odd rounds.
 * v0-v8: state; v9-v17/v18-v26: first/second schedules.
 * DBL's third schedule is shared by both lanes and lives in x9-x17.
 * v27-v31, x5, x8 are scratch. x18 and all callee-saved GPRs are untouched.
 */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text

.macro MF_SAVE
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    movi v31.16b, #0
.endm

.macro MF_RETURN
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.endm

.macro MF_SBOX a, b, c
    and v28.16b, v\b\().16b, v\c\().16b
    eor v\a\().16b, v\a\().16b, v28.16b
    and v28.16b, v\a\().16b, v\c\().16b
    eor v\b\().16b, v\b\().16b, v28.16b
    orr v28.16b, v\a\().16b, v\b\().16b
    eor v\c\().16b, v\c\().16b, v28.16b
.endm

/* v31 is a persistent zero vector for SHA3's XOR-and-rotate operation. */
.macro MF_ROTL d, s, n
    .if \n == 0
        .if \d != \s
            mov v\d\().16b, v\s\().16b
        .endif
    .else
        xar v\d\().2d, v\s\().2d, v31.2d, #(64-\n)
    .endif
.endm

/* Destination-to-source P0 = [0,4,8,2,3,7,1,5,6].
 * Cycles (1,4,3,2,8,6) and (5,7); v27 saves one old word.
 */
.macro MF_P0 a,b,c,d,e,f,g,h,i, r0,r1,r2,r3,r4,r5,r6,r7,r8
    MF_ROTL \a, \a, \r0
    mov v27.16b, v\b\().16b
    MF_ROTL \b, \e, \r1
    MF_ROTL \e, \d, \r4
    MF_ROTL \d, \c, \r3
    MF_ROTL \c, \i, \r2
    MF_ROTL \i, \g, \r8
    MF_ROTL \g, 27, \r6
    mov v27.16b, v\f\().16b
    MF_ROTL \f, \h, \r5
    MF_ROTL \h, 27, \r7
.endm

/* Destination-to-source P1 = [0,6,3,4,1,7,8,5,2].
 * Cycles (1,6,8,2,3,4) and (5,7).
 */
.macro MF_P1 a,b,c,d,e,f,g,h,i, r0,r1,r2,r3,r4,r5,r6,r7,r8
    MF_ROTL \a, \a, \r0
    mov v27.16b, v\b\().16b
    MF_ROTL \b, \g, \r1
    MF_ROTL \g, \i, \r6
    MF_ROTL \i, \c, \r8
    MF_ROTL \c, \d, \r2
    MF_ROTL \d, \e, \r3
    MF_ROTL \e, 27, \r4
    mov v27.16b, v\f\().16b
    MF_ROTL \f, \h, \r5
    MF_ROTL \h, 27, \r7
.endm

.macro MF_MIX
    MF_SBOX 0, 1, 2
    MF_SBOX 3, 4, 5
    MF_SBOX 6, 7, 8
    eor3 v28.16b, v0.16b, v3.16b, v6.16b
    eor3 v29.16b, v1.16b, v4.16b, v7.16b
    eor3 v30.16b, v2.16b, v5.16b, v8.16b
    eor v28.16b, v28.16b, v30.16b
    eor v0.16b, v0.16b, v30.16b
    eor v1.16b, v1.16b, v28.16b
    eor v2.16b, v2.16b, v29.16b
    eor v3.16b, v3.16b, v30.16b
    eor v4.16b, v4.16b, v28.16b
    eor v5.16b, v5.16b, v29.16b
    eor v6.16b, v6.16b, v30.16b
    eor v7.16b, v7.16b, v28.16b
    eor v8.16b, v8.16b, v29.16b
.endm

.macro MF_SHIFT odd
    .if \odd
        MF_ROTL 1,1,24
        MF_ROTL 2,2,48
        MF_ROTL 3,3,8
        MF_ROTL 4,4,32
        MF_ROTL 5,5,56
        MF_ROTL 6,6,16
        MF_ROTL 7,7,40
        MF_ROTL 8,8,7
    .else
        MF_ROTL 1,1,3
        MF_ROTL 2,2,6
        MF_ROTL 3,3,9
        MF_ROTL 4,4,12
        MF_ROTL 5,5,15
        MF_ROTL 6,6,18
        MF_ROTL 7,7,21
        MF_ROTL 8,8,24
    .endif
.endm

.macro MF_ADD_WORD s, a, b, dbl=0
    eor3 v\s\().16b, v\s\().16b, v\a\().16b, v\b\().16b
    .if \dbl
        dup v28.2d, x\a
        eor v\s\().16b, v\s\().16b, v28.16b
    .endif
.endm

.macro MF_ADD dbl=0
    MF_ADD_WORD 0,9,18,\dbl
    MF_ADD_WORD 1,10,19,\dbl
    MF_ADD_WORD 2,11,20,\dbl
    MF_ADD_WORD 3,12,21,\dbl
    MF_ADD_WORD 4,13,22,\dbl
    MF_ADD_WORD 5,14,23,\dbl
    MF_ADD_WORD 6,15,24,\dbl
    MF_ADD_WORD 7,16,25,\dbl
    MF_ADD_WORD 8,17,26,\dbl
.endm

.macro MF_DM_ROUND odd
    MF_SBOX 9,10,11
    MF_P0 9,10,11,12,13,14,15,16,17, 1,5,11,17,0,31,41,47,59
    MF_SBOX 18,19,20
    MF_P1 18,19,20,21,22,23,24,25,26, 3,7,19,43,53,61,0,29,37
    ldr x8, [x6], #8
    fmov d28, x8
    eor v18.16b, v18.16b, v28.16b
    MF_MIX
    MF_SHIFT \odd
    MF_ADD
.endm

.macro MF_LOAD_DM s,a,b,off
    ldr d\s, [x0, #\off]
    ldr d\a, [x1, #\off]
    ldr d\b, [x1, #(\off+72)]
.endm

.macro MF_FEED_DM s,off
    ldr d28, [x0, #\off]
    eor v\s\().16b, v\s\().16b, v28.16b
.endm

.p2align 4
.globl FN(pqf_mofang_dm)
FN(pqf_mofang_dm):
    MF_SAVE
    mov x6, x2
    MF_LOAD_DM 0,9,18,0
    MF_LOAD_DM 1,10,19,8
    MF_LOAD_DM 2,11,20,16
    MF_LOAD_DM 3,12,21,24
    MF_LOAD_DM 4,13,22,32
    MF_LOAD_DM 5,14,23,40
    MF_LOAD_DM 6,15,24,48
    MF_LOAD_DM 7,16,25,56
    MF_LOAD_DM 8,17,26,64
    MF_ADD
    mov w7, #8
.Lmf_dm_pair:
    MF_DM_ROUND 0
    MF_DM_ROUND 1
    subs w7, w7, #1
    b.ne .Lmf_dm_pair
    /* Finish every input read before the first potentially aliased store. */
    MF_FEED_DM 0,0
    MF_FEED_DM 1,8
    MF_FEED_DM 2,16
    MF_FEED_DM 3,24
    MF_FEED_DM 4,32
    MF_FEED_DM 5,40
    MF_FEED_DM 6,48
    MF_FEED_DM 7,56
    MF_FEED_DM 8,64
    str d0, [x0, #0]
    str d1, [x0, #8]
    str d2, [x0, #16]
    str d3, [x0, #24]
    str d4, [x0, #32]
    str d5, [x0, #40]
    str d6, [x0, #48]
    str d7, [x0, #56]
    str d8, [x0, #64]
    MF_RETURN

/* DBL key2 uses P0 with rhok[1], not DM key1's P1.
 * Both NEON lanes have the same keys, so one scalar expansion suffices.
 */
.macro MF_DBL_SCALAR_KEY
    and x8, x10, x11
    eor x9, x9, x8
    and x8, x9, x11
    eor x10, x10, x8
    orr x8, x9, x10
    eor x11, x11, x8
    ror x9, x9, #61
    mov x5, x10
    ror x10, x13, #57
    ror x13, x12, #11
    ror x12, x11, #21
    ror x11, x17, #45
    ror x17, x15, #27
    mov x15, x5
    mov x5, x14
    ror x14, x16, #3
    ror x16, x5, #35
    ldr x8, [x6], #8
    eor x9, x9, x8
.endm

.macro MF_DBL_ROUND odd
    MF_P0 9,10,11,12,13,14,15,16,17, 0,0,0,0,0,0,0,0,0
    MF_SBOX 18,19,20
    MF_P1 18,19,20,21,22,23,24,25,26, 1,5,11,17,0,31,41,47,59
    MF_DBL_SCALAR_KEY
    MF_MIX
    MF_SHIFT \odd
    MF_ADD 1
.endm

.macro MF_LOAD_DBL s,a,b,off
    ldr d\s, [x0, #\off]
    dup v\s\().2d, v\s\().d[0]
    ldr d\a, [x1, #\off]
    dup v\a\().2d, v\a\().d[0]
    ldr d\b, [x2, #\off]
    dup v\b\().2d, v\b\().d[0]
.endm

.macro MF_FEED_DBL s,off
    ldr d28, [x0, #\off]
    dup v28.2d, v28.d[0]
    eor v\s\().16b, v\s\().16b, v28.16b
.endm

.macro MF_STORE_DBL s,off
    str d\s, [x3, #\off]
    add x8, x4, #\off
    st1 {v\s\().d}[1], [x8]
.endm

.p2align 4
.globl FN(pqf_mofang_dbl)
FN(pqf_mofang_dbl):
    MF_SAVE
    mov x6, x5
    MF_LOAD_DBL 0,9,18,0
    MF_LOAD_DBL 1,10,19,8
    MF_LOAD_DBL 2,11,20,16
    MF_LOAD_DBL 3,12,21,24
    MF_LOAD_DBL 4,13,22,32
    MF_LOAD_DBL 5,14,23,40
    MF_LOAD_DBL 6,15,24,48
    MF_LOAD_DBL 7,16,25,56
    MF_LOAD_DBL 8,17,26,64
    ldp x9, x10, [x2, #72]
    ldp x11, x12, [x2, #88]
    ldp x13, x14, [x2, #104]
    ldp x15, x16, [x2, #120]
    ldr x17, [x2, #136]
    mov x8, #1
    fmov d28, xzr
    ins v28.d[1], x8
    eor v8.16b, v8.16b, v28.16b
    MF_ADD 1
    mov w7, #8
.Lmf_dbl_pair:
    MF_DBL_ROUND 0
    MF_DBL_ROUND 1
    subs w7, w7, #1
    b.ne .Lmf_dbl_pair
    MF_FEED_DBL 0,0
    MF_FEED_DBL 1,8
    MF_FEED_DBL 2,16
    MF_FEED_DBL 3,24
    MF_FEED_DBL 4,32
    MF_FEED_DBL 5,40
    MF_FEED_DBL 6,48
    MF_FEED_DBL 7,56
    MF_FEED_DBL 8,64
    mov x8, #1
    fmov d28, xzr
    ins v28.d[1], x8
    eor v8.16b, v8.16b, v28.16b
    MF_STORE_DBL 0,0
    MF_STORE_DBL 1,8
    MF_STORE_DBL 2,16
    MF_STORE_DBL 3,24
    MF_STORE_DBL 4,32
    MF_STORE_DBL 5,40
    MF_STORE_DBL 6,48
    MF_STORE_DBL 7,56
    MF_STORE_DBL 8,64
    MF_RETURN

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
