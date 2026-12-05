/* Disjoint butterfly halves, arbitrary signed int16 lanes. No stack or calls. */
#ifdef __APPLE__
#define FN _pqf_butterfly
#else
#define FN pqf_butterfly
#endif
.text
.p2align 2
.globl FN
FN:
    sxth w3, w3
    mov w5, #-255
    mov w6, #257
    dup v16.8h, w3
    dup v17.8h, w5
    dup v18.8h, w6
    cbnz w4, Linverse
Lforward:
    cmp w2, #8
    b.lo Lscalar
    ldr q0, [x0]
    ldr q1, [x1]
    smull v2.4s, v1.4h, v16.4h
    smull2 v3.4s, v1.8h, v16.8h
    mul v4.8h, v1.8h, v16.8h
    mul v4.8h, v4.8h, v17.8h
    smull v5.4s, v4.4h, v18.4h
    smull2 v6.4s, v4.8h, v18.8h
    sub v2.4s, v2.4s, v5.4s
    sub v3.4s, v3.4s, v6.4s
    shrn v7.4h, v2.4s, #16
    shrn2 v7.8h, v3.4s, #16
    sub v1.8h, v0.8h, v7.8h
    add v0.8h, v0.8h, v7.8h
    str q0, [x0], #16
    str q1, [x1], #16
    sub w2, w2, #8
    b Lforward
Linverse:
    cmp w2, #8
    b.lo Lscalar
    ldr q0, [x0]
    ldr q1, [x1]
    sub v4.8h, v0.8h, v1.8h
    add v0.8h, v0.8h, v1.8h
    smull v2.4s, v4.4h, v16.4h
    smull2 v3.4s, v4.8h, v16.8h
    mul v4.8h, v4.8h, v16.8h
    mul v4.8h, v4.8h, v17.8h
    smull v5.4s, v4.4h, v18.4h
    smull2 v6.4s, v4.8h, v18.8h
    sub v2.4s, v2.4s, v5.4s
    sub v3.4s, v3.4s, v6.4s
    shrn v7.4h, v2.4s, #16
    shrn2 v7.8h, v3.4s, #16
    str q0, [x0], #16
    str q7, [x1], #16
    sub w2, w2, #8
    b Linverse
Lscalar:
    cbz w2, Lreturn
    ldrsh w7, [x0]
    ldrsh w9, [x1]
    cbz w4, Lscalarmul
    sub w10, w7, w9
    add w7, w7, w9
    sxth w9, w10
Lscalarmul:
    mul w9, w9, w3
    mul w10, w9, w5
    sxth w10, w10
    msub w9, w10, w6, w9
    asr w9, w9, #16
    cbnz w4, Lstore
    sub w10, w7, w9
    add w7, w7, w9
    mov w9, w10
Lstore:
    strh w7, [x0], #2
    strh w9, [x1], #2
    subs w2, w2, #1
    b.ne Lscalar
Lreturn:
    ret
