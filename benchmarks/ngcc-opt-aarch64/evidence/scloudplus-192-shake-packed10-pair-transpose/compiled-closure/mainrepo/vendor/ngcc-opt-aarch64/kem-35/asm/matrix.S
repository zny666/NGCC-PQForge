#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_scloud_gemm4x8)
/* C += A(4,K) B(K,8), modulo 2^16. No secret-dependent branches.
 * Four K steps share each A vector; independent accumulators hide MLA latency.
 * Only caller-saved integer/SIMD registers are used, including on Darwin.
 */
SYM(pqf_scloud_gemm4x8):
    add x7, x1, x4
    add x9, x7, x4
    add x10, x9, x4
    add x11, x0, x6
    add x12, x11, x6
    add x13, x12, x6
    ldr q0, [x0]
    ldr q1, [x11]
    ldr q2, [x12]
    ldr q3, [x13]
1:
    ldr d4, [x1], #8
    ldr d5, [x7], #8
    ldr d6, [x9], #8
    ldr d7, [x10], #8
    ldr q16, [x2]
    add x2, x2, x5
    ldr q17, [x2]
    add x2, x2, x5
    ldr q18, [x2]
    add x2, x2, x5
    ldr q19, [x2]
    add x2, x2, x5
    mla v0.8h, v16.8h, v4.h[0]
    mla v1.8h, v16.8h, v5.h[0]
    mla v2.8h, v16.8h, v6.h[0]
    mla v3.8h, v16.8h, v7.h[0]
    mla v0.8h, v17.8h, v4.h[1]
    mla v1.8h, v17.8h, v5.h[1]
    mla v2.8h, v17.8h, v6.h[1]
    mla v3.8h, v17.8h, v7.h[1]
    mla v0.8h, v18.8h, v4.h[2]
    mla v1.8h, v18.8h, v5.h[2]
    mla v2.8h, v18.8h, v6.h[2]
    mla v3.8h, v18.8h, v7.h[2]
    mla v0.8h, v19.8h, v4.h[3]
    mla v1.8h, v19.8h, v5.h[3]
    mla v2.8h, v19.8h, v6.h[3]
    mla v3.8h, v19.8h, v7.h[3]
    subs x3, x3, #4
    b.ne 1b
    str q0, [x0]
    str q1, [x11]
    str q2, [x12]
    str q3, [x13]
    ret

.macro SA_ROW lane
    ldp q6, q7, [x6]
    add x6, x6, x5
    mla v0.8h, v6.8h, v4.h[\lane]
    mla v1.8h, v7.8h, v4.h[\lane]
    mla v2.8h, v6.8h, v5.h[\lane]
    mla v3.8h, v7.8h, v5.h[\lane]
.endm
.p2align 4
.globl SYM(pqf_scloud_sa2)
SYM(pqf_scloud_sa2):
    ldr q4, [x3]
    ldr q5, [x4]
    lsr x14, x5, #4
    lsl x5, x5, #1
2:
    ldp q0, q1, [x0]
    ldp q2, q3, [x1]
    mov x6, x2
    SA_ROW 0
    SA_ROW 1
    SA_ROW 2
    SA_ROW 3
    SA_ROW 4
    SA_ROW 5
    SA_ROW 6
    SA_ROW 7
    stp q0, q1, [x0], #32
    stp q2, q3, [x1], #32
    add x2, x2, #32
    subs x14, x14, #1
    b.ne 2b
    ret
#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
