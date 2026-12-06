#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
.arch armv8.4-a+sha3
#endif
.text
.macro ROT dst,src,n
    shl \dst, \src, #\n
    sri \dst, \src, #(32-\n)
.endm
.p2align 4
.globl SYM(pqf_scloud_sm3x4)
/* Four independent SM3 blocks, word-major state and W[68][4].
 * No FEAT_SM3 instructions: only AdvSIMD and FEAT_SHA3 Boolean operations.
 * x2 points to 64 pre-rotated round constants. All registers caller-saved.
 */
SYM(pqf_scloud_sm3x4):
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x0, #64]
    ldp q6, q7, [x0, #96]
    mov w3, #0
1:
    ldr q16, [x1]
    ldr q17, [x1, #64]
    add x1, x1, #16
    eor v17.16b, v17.16b, v16.16b
    ld1r {v18.4s}, [x2], #4
    ROT v19.4s,v0.4s,12
    add v18.4s, v18.4s, v4.4s
    add v18.4s, v18.4s, v19.4s
    ROT v20.4s,v18.4s,7
    eor v19.16b, v19.16b, v20.16b
    cmp w3, #16
    b.hs 2f
    eor3 v21.16b, v0.16b, v1.16b, v2.16b
    eor3 v22.16b, v4.16b, v5.16b, v6.16b
    b 3f
2:
    and v21.16b, v0.16b, v1.16b
    orr v23.16b, v0.16b, v1.16b
    and v23.16b, v23.16b, v2.16b
    orr v21.16b, v21.16b, v23.16b
    and v22.16b, v4.16b, v5.16b
    bcax v22.16b, v22.16b, v6.16b, v4.16b
3:
    add v21.4s, v21.4s, v3.4s
    add v21.4s, v21.4s, v19.4s
    add v21.4s, v21.4s, v17.4s
    add v22.4s, v22.4s, v7.4s
    add v22.4s, v22.4s, v20.4s
    add v22.4s, v22.4s, v16.4s
    mov v3.16b, v2.16b
    ROT v2.4s,v1.4s,9
    mov v1.16b, v0.16b
    mov v0.16b, v21.16b
    mov v7.16b, v6.16b
    ROT v6.4s,v5.4s,19
    mov v5.16b, v4.16b
    ROT v23.4s,v22.4s,9
    ROT v24.4s,v22.4s,17
    eor3 v4.16b, v22.16b, v23.16b, v24.16b
    add w3, w3, #1
    cmp w3, #64
    b.ne 1b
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
    ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
