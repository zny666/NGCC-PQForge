/* Exact reference two-fold Mersenne reduction, including 32-bit wrap.
 * v0 input/result, v1-v5 scratch, v6 = replicated 8191. */
.macro loong_reduce4
    cmlt v1.4s, v0.4s, #0
    abs v0.4s, v0.4s
    and v2.16b, v0.16b, v6.16b
    ushr v0.4s, v0.4s, #13
    add v0.4s, v0.4s, v2.4s
    and v2.16b, v0.16b, v6.16b
    ushr v0.4s, v0.4s, #13
    add v0.4s, v0.4s, v2.4s
    cmhs v2.4s, v0.4s, v6.4s
    and v2.16b, v2.16b, v6.16b
    sub v0.4s, v0.4s, v2.4s
    cmeq v3.4s, v0.4s, #0
    bic v1.16b, v1.16b, v3.16b
    sub v2.4s, v6.4s, v0.4s
    bsl v1.16b, v2.16b, v0.16b
    mov v0.16b, v1.16b
.endm

/* w0 input/result; w6-w9 scratch. No calls or preserved registers. */
.macro loong_reduce1
    cmp w0, #0
    cset w6, lt
    cneg w0, w0, lt
    mov w7, #8191
    and w8, w0, w7
    add w0, w8, w0, lsr #13
    and w8, w0, w7
    add w0, w8, w0, lsr #13
    sub w8, w0, w7
    cmp w0, w7
    csel w0, w8, w0, hs
    cmp w0, #0
    cset w8, ne
    and w6, w6, w8
    sub w9, w7, w0
    cmp w6, #0
    csel w0, w9, w0, ne
.endm
