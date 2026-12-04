#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
.p2align 4
.globl SYM(pqf_mithril_mul32)
#if !defined(__APPLE__)
.type SYM(pqf_mithril_mul32), %function
#endif
/* At phase t, v0..v4 represent b shifted by t halfwords. Accumulator
 * registers cover five consecutive eight-coefficient blocks. */
.macro STEP d0, d1, d2, d3, d4, lane
    mla \d0\().8h, v0.8h, v6.h[\lane]
    mla \d1\().8h, v1.8h, v6.h[\lane]
    mla \d2\().8h, v2.8h, v6.h[\lane]
    mla \d3\().8h, v3.8h, v6.h[\lane]
    .if \lane != 0
    mla \d4\().8h, v4.8h, v6.h[\lane]
    .endif
    .if \lane != 7
    ext v4.16b, v3.16b, v4.16b, #14
    ext v3.16b, v2.16b, v3.16b, #14
    ext v2.16b, v1.16b, v2.16b, #14
    ext v1.16b, v0.16b, v1.16b, #14
    ext v0.16b, v5.16b, v0.16b, #14
    .endif
.endm

.macro PHASE d0, d1, d2, d3, d4
    ldp q0, q1, [x1]
    ldp q2, q3, [x1, #32]
    ldr q6, [x0], #16
    movi v4.8h, #0
    STEP \d0, \d1, \d2, \d3, \d4, 0
    STEP \d0, \d1, \d2, \d3, \d4, 1
    STEP \d0, \d1, \d2, \d3, \d4, 2
    STEP \d0, \d1, \d2, \d3, \d4, 3
    STEP \d0, \d1, \d2, \d3, \d4, 4
    STEP \d0, \d1, \d2, \d3, \d4, 5
    STEP \d0, \d1, \d2, \d3, \d4, 6
    STEP \d0, \d1, \d2, \d3, \d4, 7
.endm

/* x0=a[32], x1=b[32], x2=out[64]. Disjoint output, no alignment required.
 * All products and sums are in Z/2^16. out[63] is zero padding.
 * Only caller-saved registers are used; no stack or secret-indexed access. */
SYM(pqf_mithril_mul32):
    movi v5.8h, #0
    movi v16.8h, #0
    movi v17.8h, #0
    movi v18.8h, #0
    movi v19.8h, #0
    movi v20.8h, #0
    movi v21.8h, #0
    movi v22.8h, #0
    movi v23.8h, #0
    PHASE v16, v17, v18, v19, v20
    PHASE v17, v18, v19, v20, v21
    PHASE v18, v19, v20, v21, v22
    PHASE v19, v20, v21, v22, v23
    stp q16, q17, [x2]
    stp q18, q19, [x2, #32]
    stp q20, q21, [x2, #64]
    stp q22, q23, [x2, #96]
    ret
#if !defined(__APPLE__)
.size SYM(pqf_mithril_mul32), .-SYM(pqf_mithril_mul32)
.section .note.GNU-stack,"",%progbits
#endif
