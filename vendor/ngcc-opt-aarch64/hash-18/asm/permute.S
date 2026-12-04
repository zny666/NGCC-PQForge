/* Megascon 2048-bit permutation. All 32 words stay in SIMD registers. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* Register numbers are explicit arguments for portable assembler syntax. */
.macro CHI a,b,c,d,e,f,g,h,oa,ob,oc,od,oe,of,og,oh
    bcax v\ob\().16b, v\a\().16b, v\c\().16b, v\b\().16b
    bcax v\oh\().16b, v\e\().16b, v\a\().16b, v\c\().16b
    bcax v\of\().16b, v\d\().16b, v\b\().16b, v\a\().16b
    /* ~b ^ (~e & ~f) = b ^ (e | f). */
    orr v\oc\().16b, v\e\().16b, v\f\().16b
    eor v\oc\().16b, v\oc\().16b, v\b\().16b
    bcax v\oe\().16b, v\c\().16b, v\g\().16b, v\f\().16b
    bcax v\og\().16b, v\f\().16b, v\h\().16b, v\g\().16b
    bcax v\oa\().16b, v\g\().16b, v\d\().16b, v\h\().16b
    bcax v\od\().16b, v\h\().16b, v\e\().16b, v\d\().16b
    /* BIT_PERM is expressed in destination names, with no copying. */
.endm
.macro MIX u,v,a,b,c,d,t0,t1,t2,t3,t4,t5,t6,t7,z
    /* R_d(u)^R_b(v) = R_d(u^R_(b-d)(v)). */
    xar v\t6\().2d, v\v\().2d, v\z\().2d, #((\d-\b+64)%64)
    xar v\t7\().2d, v\u\().2d, v\z\().2d, #((\d-\b+64)%64)
    xar v\t0\().2d, v\u\().2d, v\t6\().2d, #(64-\d)
    xar v\t1\().2d, v\v\().2d, v\t7\().2d, #(64-\d)
    ext v\t2\().16b, v\u\().16b, v\v\().16b, #8
    ext v\t3\().16b, v\v\().16b, v\u\().16b, #8
    /* R_a(t2)^R_c(t3) = R_a(t2^R_(c-a)(t3)). */
    xar v\t4\().2d, v\t3\().2d, v\z\().2d, #((\a-\c+64)%64)
    xar v\t5\().2d, v\t2\().2d, v\z\().2d, #((\a-\c+64)%64)
    xar v\t4\().2d, v\t2\().2d, v\t4\().2d, #(64-\a)
    xar v\t5\().2d, v\t3\().2d, v\t5\().2d, #(64-\a)
    eor3 v\u\().16b, v\u\().16b, v\t0\().16b, v\t4\().16b
    eor3 v\v\().16b, v\v\().16b, v\t1\().16b, v\t5\().16b
.endm
.macro RC dest,fast
    .if \fast
    ldr d\dest, [x7, x2, lsl #3]
    .else
    cmp x2, #16
    b.hs Ldynamic\@
    ldr d\dest, [x7, x2, lsl #3]
    b Lrcdone\@
Ldynamic\@:
    eor x3, x9, x2
    eor x3, x3, x3, lsr #30
    mul x3, x3, x10
    eor x3, x3, x3, lsr #27
    mul x3, x3, x11
    eor x3, x3, x3, lsr #31
    fmov d\dest, x3
Lrcdone\@:
    .endif
.endm
/* Only the ordinary sponge rates (128 and 160 bytes) use this entry. */
.macro ABSORB a,b,c,d,e,f,g,h,i,j,t0,t1
    ldp q\t0, q\t1, [x12]
    eor v\a\().16b, v\a\().16b, v\t0\().16b
    eor v\b\().16b, v\b\().16b, v\t1\().16b
    ldp q\t0, q\t1, [x12, #32]
    eor v\c\().16b, v\c\().16b, v\t0\().16b
    eor v\d\().16b, v\d\().16b, v\t1\().16b
    ldp q\t0, q\t1, [x12, #64]
    eor v\e\().16b, v\e\().16b, v\t0\().16b
    eor v\f\().16b, v\f\().16b, v\t1\().16b
    ldp q\t0, q\t1, [x12, #96]
    eor v\g\().16b, v\g\().16b, v\t0\().16b
    eor v\h\().16b, v\h\().16b, v\t1\().16b
    cmp x14, #128
    b.eq Labsorbed\@
    ldp q\t0, q\t1, [x12, #128]
    eor v\i\().16b, v\i\().16b, v\t0\().16b
    eor v\j\().16b, v\j\().16b, v\t1\().16b
Labsorbed\@:
    add x12, x12, x14
.endm
/* Odd-round blocks alternate banks, avoiding state copies between blocks. */
.macro KERNEL fast
LroundA\@:
    CHI 0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30
    CHI 1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31
    movi v9.16b, #0
    RC 8,\fast
    MIX 16,17,1,3,14,36,0,1,2,3,4,5,6,7,9
    MIX 18,19,2,5,23,60,0,1,2,3,4,5,6,7,9
    MIX 20,21,4,15,17,24,0,1,2,3,4,5,6,7,9
    MIX 22,23,7,9,12,40,0,1,2,3,4,5,6,7,9
    MIX 24,25,26,46,13,37,0,1,2,3,4,5,6,7,9
    MIX 26,27,49,6,50,25,0,1,2,3,4,5,6,7,9
    MIX 28,29,55,19,56,57,0,1,2,3,4,5,6,7,9
    MIX 30,31,58,47,61,28,0,1,2,3,4,5,6,7,9
    eor v16.16b, v16.16b, v8.16b
    add x2, x2, #1
    cmp w2, w1
    b.hs LendB\@
LroundB\@:
    CHI 16,18,20,22,24,26,28,30,0,2,4,6,8,10,12,14
    CHI 17,19,21,23,25,27,29,31,1,3,5,7,9,11,13,15
    movi v25.16b, #0
    RC 24,\fast
    MIX 0,1,1,3,14,36,16,17,18,19,20,21,22,23,25
    MIX 2,3,2,5,23,60,16,17,18,19,20,21,22,23,25
    MIX 4,5,4,15,17,24,16,17,18,19,20,21,22,23,25
    MIX 6,7,7,9,12,40,16,17,18,19,20,21,22,23,25
    MIX 8,9,26,46,13,37,16,17,18,19,20,21,22,23,25
    MIX 10,11,49,6,50,25,16,17,18,19,20,21,22,23,25
    MIX 12,13,55,19,56,57,16,17,18,19,20,21,22,23,25
    MIX 14,15,58,47,61,28,16,17,18,19,20,21,22,23,25
    eor v0.16b, v0.16b, v24.16b
    add x2, x2, #1
    cmp w2, w1
    b.lo LroundA\@
    cbz x13, LstoreA
    subs x13, x13, #1
    b.eq LstoreA
    ABSORB 0,1,2,3,4,5,6,7,8,9,16,17
    mov x2, #0
    b LroundA\@
LendB\@:
    cbz x13, LstoreB
    subs x13, x13, #1
    b.eq LstoreB
    ABSORB 16,17,18,19,20,21,22,23,24,25,0,1
    mov x2, #0
    b LroundB\@
.endm
.p2align 4
.global SYM(pqf_megascon_permute)
SYM(pqf_megascon_permute):
    cbz w1, Lreturn
    mov x13, #0
    b Lsetup

.p2align 4
.global SYM(pqf_megascon_absorb15)
SYM(pqf_megascon_absorb15):
    cbz x2, Lreturn
    mov x12, x1
    mov x13, x2
    mov w14, w3
    mov w1, #15
Lsetup:
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    ldp q8, q9, [x0, #128]
    ldp q10, q11, [x0, #160]
    ldp q12, q13, [x0, #192]
    ldp q14, q15, [x0, #224]
    cbz x13, Lready
    ABSORB 0,1,2,3,4,5,6,7,8,9,16,17
Lready:
    mov x2, #0
#ifdef __APPLE__
    adrp x7, Lconstants@PAGE
    add x7, x7, Lconstants@PAGEOFF
#else
    adrp x7, Lconstants
    add x7, x7, :lo12:Lconstants
#endif
    cmp w1, #16
    b.hi Lgeneral
    KERNEL 1
Lgeneral:
    mov x9, #0x7c15
    movk x9, #0x7f4a, lsl #16
    movk x9, #0x79b9, lsl #32
    movk x9, #0x9e37, lsl #48
    mov x10, #0xe5b9
    movk x10, #0x1ce4, lsl #16
    movk x10, #0x476d, lsl #32
    movk x10, #0xbf58, lsl #48
    mov x11, #0x11eb
    movk x11, #0x1331, lsl #16
    movk x11, #0x49bb, lsl #32
    movk x11, #0x94d0, lsl #48
    KERNEL 0
LstoreA:
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    stp q4, q5, [x0, #64]
    stp q6, q7, [x0, #96]
    stp q8, q9, [x0, #128]
    stp q10, q11, [x0, #160]
    stp q12, q13, [x0, #192]
    stp q14, q15, [x0, #224]
    b Lrestore
LstoreB:
    stp q16, q17, [x0]
    stp q18, q19, [x0, #32]
    stp q20, q21, [x0, #64]
    stp q22, q23, [x0, #96]
    stp q24, q25, [x0, #128]
    stp q26, q27, [x0, #160]
    stp q28, q29, [x0, #192]
    stp q30, q31, [x0, #224]
Lrestore:
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
Lreturn:
    ret
.p2align 3
Lconstants:
    .quad 0xe220a8397b1dcdaf,0xe4d971771b652c20,0x975835de1c9756ce,0x910a2dec89025cc1
    .quad 0xc164bb7b2b9b3e3a,0x16b1cba95fc60262,0xf3203e9039f4a821,0xf75f04cbb5a1a1dd
    .quad 0x9e5651b0ef953636,0x63cbe1e459320dd7,0x088712be8a582fca,0xaeaf52febe706064
    .quad 0x6e73e372e2338aca,0x1d0b14e4db018fed,0xbd64a5d9adefe000,0x63033b0ca389c35a
#ifndef __APPLE__
.section .note.GNU-stack,"",@progbits
#endif
