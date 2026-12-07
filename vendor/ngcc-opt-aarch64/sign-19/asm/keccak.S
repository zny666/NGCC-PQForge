/* Keccak-f[1600], all 25 lanes resident in SIMD registers.
 * EOR3/RAX1 theta fused with XAR rho, BCAX chi; preserve AAPCS64 d8-d15.
 * x0 = 25 little-endian uint64_t lanes, x1 = 24 round constants. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_phoenix_keccak)
SYM(pqf_phoenix_keccak):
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
    adr x17, .Lstore_state
    b .Lpermute

/* Two independent states, interleaved as 25 pairs of uint64_t. */
.p2align 4
.globl SYM(pqf_phoenix_keccakx2)
SYM(pqf_phoenix_keccakx2):
    sub sp, sp, #64
    stp d8, d9, [sp]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    .set off, 0
    .irp r, 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24
    ldr q\r, [x0, #off]
    .set off, off+16
    .endr
    adr x17, .Lstore_state_x2
    b .Lpermute

/* Short thash: x0 out, x1 input, x2 seeded state, x3 raw address,
 * x4 constants. Read all input before writing out, including in-place calls.
 * No 208-byte context copy or 200-byte state writeback. */
    .macro absorb_lane lane, ptr, offset
    ldr d25, [\ptr, #\offset]
    eor v\lane\().16b, v\lane\().16b, v25.16b
    .endm
    .macro short_thash name, n, len, raw=0
    .p2align 4
#ifdef __APPLE__
    .globl _\name
_\name:
#else
    .globl \name
\name:
#endif
    sub sp, sp, #64
    stp d8, d9, [sp]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    .set off, 0
    .if \raw
    movi v0.2d, #0
    movi v1.2d, #0
    movi v2.2d, #0
    movi v3.2d, #0
    movi v4.2d, #0
    movi v5.2d, #0
    movi v6.2d, #0
    movi v7.2d, #0
    movi v8.2d, #0
    movi v9.2d, #0
    movi v10.2d, #0
    movi v11.2d, #0
    movi v12.2d, #0
    movi v13.2d, #0
    movi v14.2d, #0
    movi v15.2d, #0
    movi v16.2d, #0
    movi v17.2d, #0
    movi v18.2d, #0
    movi v19.2d, #0
    movi v20.2d, #0
    movi v21.2d, #0
    movi v22.2d, #0
    movi v23.2d, #0
    movi v24.2d, #0
    ldp d0, d1, [x2]
    .if \n >= 24
    ldr d2, [x2, #16]
    .endif
    .if \n >= 32
    ldr d3, [x2, #24]
    .endif
    .if \n == 48
    ldp d4, d5, [x2, #32]
    .endif
    .else
    ldp d0, d1, [x2]
    ldp d2, d3, [x2, #16]
    ldp d4, d5, [x2, #32]
    ldp d6, d7, [x2, #48]
    ldp d8, d9, [x2, #64]
    ldp d10, d11, [x2, #80]
    ldp d12, d13, [x2, #96]
    ldp d14, d15, [x2, #112]
    ldp d16, d17, [x2, #128]
    ldp d18, d19, [x2, #144]
    ldp d20, d21, [x2, #160]
    ldp d22, d23, [x2, #176]
    ldr d24, [x2, #192]
    .endif
    .set off, 0
    .if \n == 16
    absorb_lane 2, x3, 0
    absorb_lane 3, x3, 8
    absorb_lane 4, x3, 16
    absorb_lane 5, x3, 24
    absorb_lane 6, x1, 0
    absorb_lane 7, x1, 8
    .if \len == 32
    absorb_lane 8, x1, 16
    absorb_lane 9, x1, 24
    .endif
    .elseif \n == 24
    absorb_lane 3, x3, 0
    absorb_lane 4, x3, 8
    absorb_lane 5, x3, 16
    absorb_lane 6, x3, 24
    absorb_lane 7, x1, 0
    absorb_lane 8, x1, 8
    absorb_lane 9, x1, 16
    .if \len == 48
    absorb_lane 10, x1, 24
    absorb_lane 11, x1, 32
    absorb_lane 12, x1, 40
    .endif
    .elseif \n == 32
    absorb_lane 4, x3, 0
    absorb_lane 5, x3, 8
    absorb_lane 6, x3, 16
    absorb_lane 7, x3, 24
    absorb_lane 8, x1, 0
    absorb_lane 9, x1, 8
    absorb_lane 10, x1, 16
    absorb_lane 11, x1, 24
    .if \len == 64
    absorb_lane 12, x1, 32
    absorb_lane 13, x1, 40
    absorb_lane 14, x1, 48
    absorb_lane 15, x1, 56
    .endif
    .elseif \n == 48
    absorb_lane 6, x3, 0
    absorb_lane 7, x3, 8
    absorb_lane 8, x3, 16
    absorb_lane 9, x3, 24
    absorb_lane 10, x1, 0
    absorb_lane 11, x1, 8
    absorb_lane 12, x1, 16
    absorb_lane 13, x1, 24
    absorb_lane 14, x1, 32
    absorb_lane 15, x1, 40
    .endif
    mov x5, #0x1f
    fmov d25, x5
    .if (\n+32+\len)/8 == 8
    eor v8.16b, v8.16b, v25.16b
    .elseif (\n+32+\len)/8 == 10
    eor v10.16b, v10.16b, v25.16b
    .elseif (\n+32+\len)/8 == 12
    eor v12.16b, v12.16b, v25.16b
    .elseif (\n+32+\len)/8 == 13
    eor v13.16b, v13.16b, v25.16b
    .elseif (\n+32+\len)/8 == 16
    eor v16.16b, v16.16b, v25.16b
    .else
    .error "unsupported short thash padding position"
    .endif
    mov x5, #0x8000000000000000
    fmov d25, x5
    eor v16.16b, v16.16b, v25.16b
    mov x1, x4
    adr x17, .Lshort_out\@
    b .Lpermute
.Lshort_out\@:
    stp d0, d1, [x0]
    .if \n >= 24
    str d2, [x0, #16]
    .endif
    .if \n >= 32
    str d3, [x0, #24]
    .endif
    .if \n == 48
    stp d4, d5, [x0, #32]
    .endif
    b .Lrestore
    .endm
    short_thash pqf_phoenix_thash16_1, 16, 16
    short_thash pqf_phoenix_thash16_2, 16, 32
    short_thash pqf_phoenix_thash24_1, 24, 24
    short_thash pqf_phoenix_thash24_2, 24, 48
    short_thash pqf_phoenix_thash32_1, 32, 32
    short_thash pqf_phoenix_thash32_2, 32, 64
    short_thash pqf_phoenix_thash48_1, 48, 48
    short_thash pqf_phoenix_prf16, 16, 16, 1
    short_thash pqf_phoenix_prf24, 24, 24, 1
    short_thash pqf_phoenix_prf32, 32, 32, 1
    short_thash pqf_phoenix_prf48, 48, 48, 1

    .macro pair_word lane, offset
    ldr d25, [x5, #\offset]
    ldr d26, [x6, #\offset]
    ins v25.d[1], v26.d[0]
    eor v\lane\().16b, v\lane\().16b, v25.16b
    .endm
    .macro pair_init lane, n
    .if \lane < \n/8
    ld1r {v\lane\().2d}, [x2], #8
    .else
    movi v\lane\().2d, #0
    .endif
    .endm
    .macro pair_store lane, n
    .if \lane < \n/8
    str d\lane, [x5], #8
    st1 {v\lane\().d}[1], [x6], #8
    .endif
    .endm
    .macro pair_short name, n, len
    .p2align 4
#ifdef __APPLE__
    .globl _\name
_\name:
#else
    .globl \name
\name:
#endif
    sub sp, sp, #64
    stp d8, d9, [sp]
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    pair_init 0,\n
    pair_init 1,\n
    pair_init 2,\n
    pair_init 3,\n
    pair_init 4,\n
    pair_init 5,\n
    pair_init 6,\n
    pair_init 7,\n
    pair_init 8,\n
    pair_init 9,\n
    pair_init 10,\n
    pair_init 11,\n
    pair_init 12,\n
    pair_init 13,\n
    pair_init 14,\n
    pair_init 15,\n
    pair_init 16,\n
    pair_init 17,\n
    pair_init 18,\n
    pair_init 19,\n
    pair_init 20,\n
    pair_init 21,\n
    pair_init 22,\n
    pair_init 23,\n
    pair_init 24,\n
    mov x5, x3
    add x6, x3, #32
    .if \n == 16
    pair_word 2,0
    pair_word 3,8
    pair_word 4,16
    pair_word 5,24
    .elseif \n == 24
    pair_word 3,0
    pair_word 4,8
    pair_word 5,16
    pair_word 6,24
    .elseif \n == 32
    pair_word 4,0
    pair_word 5,8
    pair_word 6,16
    pair_word 7,24
    .else
    pair_word 6,0
    pair_word 7,8
    pair_word 8,16
    pair_word 9,24
    .endif
    ldp x5, x6, [x1]
    .if \n == 16
    pair_word 6,0
    pair_word 7,8
    .if \len == 32
    pair_word 8,16
    pair_word 9,24
    .endif
    .elseif \n == 24
    pair_word 7,0
    pair_word 8,8
    pair_word 9,16
    .if \len == 48
    pair_word 10,24
    pair_word 11,32
    pair_word 12,40
    .endif
    .elseif \n == 32
    pair_word 8,0
    pair_word 9,8
    pair_word 10,16
    pair_word 11,24
    .if \len == 64
    pair_word 12,32
    pair_word 13,40
    pair_word 14,48
    pair_word 15,56
    .endif
    .else
    pair_word 10,0
    pair_word 11,8
    pair_word 12,16
    pair_word 13,24
    pair_word 14,32
    pair_word 15,40
    .endif
    mov x5, #0x1f
    dup v25.2d, x5
    .if (\n+32+\len)/8 == 8
    eor v8.16b, v8.16b, v25.16b
    .elseif (\n+32+\len)/8 == 10
    eor v10.16b, v10.16b, v25.16b
    .elseif (\n+32+\len)/8 == 12
    eor v12.16b, v12.16b, v25.16b
    .elseif (\n+32+\len)/8 == 13
    eor v13.16b, v13.16b, v25.16b
    .else
    eor v16.16b, v16.16b, v25.16b
    .endif
    mov x5, #0x8000000000000000
    dup v25.2d, x5
    eor v16.16b, v16.16b, v25.16b
    mov x1, x4
    adr x17, .Lpair_out\@
    b .Lpermute
.Lpair_out\@:
    ldp x5, x6, [x0]
    pair_store 0,\n
    pair_store 1,\n
    pair_store 2,\n
    pair_store 3,\n
    pair_store 4,\n
    pair_store 5,\n
    b .Lrestore
    .endm
    pair_short pqf_phoenix_pair16_1,16,16
    pair_short pqf_phoenix_pair16_2,16,32
    pair_short pqf_phoenix_pair24_1,24,24
    pair_short pqf_phoenix_pair24_2,24,48
    pair_short pqf_phoenix_pair32_1,32,32
    pair_short pqf_phoenix_pair32_2,32,64
    pair_short pqf_phoenix_pair48_1,48,48

.Lpermute:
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
    /* RAX1 forms D[x]; XAR fuses theta with rho in the pi cycle. */
    rax1 v30.2d, v29.2d, v26.2d
    rax1 v31.2d, v25.2d, v27.2d
    rax1 v26.2d, v26.2d, v28.2d
    rax1 v29.2d, v27.2d, v29.2d
    rax1 v28.2d, v28.2d, v25.2d
    mov v25.16b, v30.16b
    mov v27.16b, v31.16b
    eor v0.16b, v0.16b, v25.16b
    mov v30.16b, v1.16b
    /* Alternate the two carry registers through the pi cycle. */
    .macro rho target, rotation, src, saved, delta
    mov \saved\().16b, \target\().16b
    xar \target\().2d, \src\().2d, \delta\().2d, #(64-\rotation)
    .endm
    rho v10,1,v30,v31,v27
    rho v7,3,v31,v30,v25
    rho v11,6,v30,v31,v26
    rho v17,10,v31,v30,v27
    rho v18,15,v30,v31,v26
    rho v3,21,v31,v30,v29
    rho v5,28,v30,v31,v29
    rho v16,36,v31,v30,v25
    rho v8,45,v30,v31,v27
    rho v21,55,v31,v30,v29
    rho v24,2,v30,v31,v27
    rho v4,14,v31,v30,v28
    rho v15,27,v30,v31,v28
    rho v23,41,v31,v30,v25
    rho v19,56,v30,v31,v29
    rho v13,8,v31,v30,v28
    rho v12,25,v30,v31,v29
    rho v2,43,v31,v30,v26
    rho v20,62,v30,v31,v26
    rho v14,18,v31,v30,v25
    rho v22,39,v30,v31,v28
    rho v9,61,v31,v30,v26
    rho v6,20,v30,v31,v28
    rho v1,44,v31,v30,v27
    /* Preserve the first two lanes; the remaining original lanes
       are consumed before their outputs replace them. */
    .macro chi a,b,c,d,e
    mov v25.16b, \a\().16b
    mov v26.16b, \b\().16b
    bcax \a\().16b, \a\().16b, \c\().16b, \b\().16b
    bcax \b\().16b, \b\().16b, \d\().16b, \c\().16b
    bcax \c\().16b, \c\().16b, \e\().16b, \d\().16b
    bcax \d\().16b, \d\().16b, v25.16b, \e\().16b
    bcax \e\().16b, \e\().16b, v26.16b, v25.16b
    .endm
    chi v0,v1,v2,v3,v4
    chi v5,v6,v7,v8,v9
    chi v10,v11,v12,v13,v14
    chi v15,v16,v17,v18,v19
    chi v20,v21,v22,v23,v24
    ld1r {v25.2d}, [x1], #8
    eor v0.16b, v0.16b, v25.16b
    subs w2, w2, #1
    b.ne 1b
    br x17
.Lstore_state:
    .set off, 0
    .irp r, 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24
    str d\r, [x0, #off]
    .set off, off+8
    .endr
    b .Lrestore
.Lstore_state_x2:
    .set off, 0
    .irp r, 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24
    str q\r, [x0, #off]
    .set off, off+16
    .endr
.Lrestore:
    ldp d8, d9, [sp]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    add sp, sp, #64
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
