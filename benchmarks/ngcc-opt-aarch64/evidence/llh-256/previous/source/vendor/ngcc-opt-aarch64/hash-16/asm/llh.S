/* LLH register-resident scalar core; preserves x19-x30 and excludes x18.
 * Algorithm: /Users/bytedance/dev/PQForge/vendor/ngcc-opt-aarch64/hash-16/LLH-256/llh_core.c
 * Reference entry: /Users/bytedance/Library/Caches/pqforge-arm-optimization/hash-batch-b/reference/hash-16/LLH-256.c
 * void pqf_llh32(void *state, const void *constants, unsigned rounds);
 * Little-endian AArch64 normal memory; state may be byte-unaligned.
 */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text
.p2align 4
.globl FN(pqf_llh32)
#ifndef __APPLE__
.type FN(pqf_llh32), %function
#endif
FN(pqf_llh32):
    sub sp, sp, #128
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    str x0, [sp, #96]
    str x1, [sp, #104]
    str w2, [sp, #112]
    cbz w2, .Lllh32_scalar_return
    ldr w1, [x0, #4]
    ldr w2, [x0, #8]
    ldr w3, [x0, #12]
    ldr w4, [x0, #16]
    ldr w5, [x0, #20]
    ldr w6, [x0, #24]
    ldr w7, [x0, #28]
    ldr w8, [x0, #32]
    ldr w9, [x0, #36]
    ldr w10, [x0, #40]
    ldr w11, [x0, #44]
    ldr w12, [x0, #48]
    ldr w13, [x0, #52]
    ldr w14, [x0, #56]
    ldr w15, [x0, #60]
    ldr w16, [x0, #64]
    ldr w17, [x0, #68]
    ldr w19, [x0, #72]
    ldr w20, [x0, #76]
    ldr w21, [x0, #80]
    ldr w22, [x0, #84]
    ldr w23, [x0, #88]
    ldr w24, [x0, #92]
    ldr w0, [x0]
.Lllh32_scalar_round:
    // Nonlinear column 0: preserve all six inputs until exchange.
    and w25, w4, w12
    and w26, w8, w16
    and w27, w12, w21
    and w28, w16, w0
    and w29, w21, w4
    and w30, w0, w8
    eor w25, w25, w8
    eor w26, w26, w12
    eor w27, w27, w16
    eor w28, w28, w21
    eor w29, w29, w0
    eor w30, w30, w4
    eor w25, w25, w0
    eor w26, w26, w4
    eor w27, w27, w8
    eor w28, w28, w12
    eor w29, w29, w16
    eor w30, w30, w21
    mvn w25, w25
    mvn w26, w26
    mvn w28, w28
    mvn w29, w29
    // Nonlinear column 1: preserve all six inputs until exchange.
    and w0, w5, w13
    and w4, w9, w17
    and w8, w13, w22
    and w12, w17, w1
    and w16, w22, w5
    and w21, w1, w9
    eor w0, w0, w9
    eor w4, w4, w13
    eor w8, w8, w17
    eor w12, w12, w22
    eor w16, w16, w1
    eor w21, w21, w5
    eor w0, w0, w1
    eor w4, w4, w5
    eor w8, w8, w9
    eor w12, w12, w13
    eor w16, w16, w17
    eor w21, w21, w22
    mvn w0, w0
    mvn w4, w4
    mvn w12, w12
    mvn w16, w16
    // Nonlinear column 2: preserve all six inputs until exchange.
    and w1, w6, w14
    and w5, w10, w19
    and w9, w14, w23
    and w13, w19, w2
    and w17, w23, w6
    and w22, w2, w10
    eor w1, w1, w10
    eor w5, w5, w14
    eor w9, w9, w19
    eor w13, w13, w23
    eor w17, w17, w2
    eor w22, w22, w6
    eor w1, w1, w2
    eor w5, w5, w6
    eor w9, w9, w10
    eor w13, w13, w14
    eor w17, w17, w19
    eor w22, w22, w23
    mvn w1, w1
    mvn w5, w5
    mvn w13, w13
    mvn w17, w17
    // Nonlinear column 3: preserve all six inputs until exchange.
    and w2, w7, w15
    and w6, w11, w20
    and w10, w15, w24
    and w14, w20, w3
    and w19, w24, w7
    and w23, w3, w11
    eor w2, w2, w11
    eor w6, w6, w15
    eor w10, w10, w20
    eor w14, w14, w24
    eor w19, w19, w3
    eor w23, w23, w7
    eor w2, w2, w3
    eor w6, w6, w7
    eor w10, w10, w11
    eor w14, w14, w15
    eor w19, w19, w20
    eor w23, w23, w24
    mvn w2, w2
    mvn w6, w6
    mvn w14, w14
    mvn w19, w19
    // Linear family 0: parity XOR each original word.
    eor w3, w26, w8
    eor w3, w3, w17
    eor w3, w3, w23
    eor w26, w26, w3
    eor w8, w8, w3
    eor w17, w17, w3
    eor w23, w23, w3
    // Linear family 1: parity XOR each original word.
    eor w3, w27, w0
    eor w3, w3, w22
    eor w3, w3, w14
    eor w27, w27, w3
    eor w0, w0, w3
    eor w22, w22, w3
    eor w14, w14, w3
    // Linear family 2: parity XOR each original word.
    eor w3, w28, w16
    eor w3, w3, w5
    eor w3, w3, w2
    eor w28, w28, w3
    eor w16, w16, w3
    eor w5, w5, w3
    eor w2, w2, w3
    // Linear family 3: parity XOR each original word.
    eor w3, w30, w4
    eor w3, w3, w9
    eor w3, w3, w19
    eor w30, w30, w3
    eor w4, w4, w3
    eor w9, w9, w3
    eor w19, w19, w3
    // Linear family 4: parity XOR each original word.
    eor w3, w25, w21
    eor w3, w3, w13
    eor w3, w3, w10
    eor w25, w25, w3
    eor w21, w21, w3
    eor w13, w13, w3
    eor w10, w10, w3
    // Linear family 5: parity XOR each original word.
    eor w3, w29, w12
    eor w3, w3, w1
    eor w3, w3, w6
    eor w29, w29, w3
    eor w12, w12, w3
    eor w1, w1, w3
    eor w6, w6, w3
    // Normalize to w0..w17,w19..w24; drain acyclic moves before cycles.
    mov w3, w23
    mov w7, w14
    mov w11, w2
    mov w2, w17
    mov w14, w9
    mov w9, w16
    mov w15, w19
    mov w16, w25
    mov w17, w21
    mov w19, w13
    mov w13, w4
    mov w4, w27
    mov w20, w10
    mov w10, w5
    mov w5, w0
    mov w0, w26
    mov w21, w29
    mov w23, w1
    mov w1, w8
    mov w8, w28
    mov w24, w6
    mov w6, w22
    mov w22, w12
    mov w12, w30
    // ROTL32(SIGMA) is one ROR32(32-SIGMA) per logical word.
    ror w0, w0, #29
    ror w1, w1, #16
    ror w2, w2, #19
    ror w3, w3, #6
    ror w4, w4, #24
    ror w5, w5, #3
    ror w6, w6, #30
    ror w7, w7, #9
    ror w8, w8, #11
    ror w9, w9, #14
    ror w10, w10, #1
    ror w11, w11, #4
    ror w12, w12, #22
    ror w13, w13, #17
    ror w14, w14, #28
    ror w15, w15, #23
    ror w16, w16, #25
    ror w17, w17, #12
    ror w19, w19, #15
    ror w20, w20, #2
    ror w21, w21, #20
    ror w22, w22, #31
    ror w23, w23, #26
    ror w24, w24, #5
    ldr x25, [sp, #104]
    ldr w26, [x25], #4
    eor w24, w24, w26
    str x25, [sp, #104]
    ldr w26, [sp, #112]
    subs w26, w26, #1
    str w26, [sp, #112]
    b.ne .Lllh32_scalar_round
    ldr x25, [sp, #96]
    str w0, [x25, #0]
    str w1, [x25, #4]
    str w2, [x25, #8]
    str w3, [x25, #12]
    str w4, [x25, #16]
    str w5, [x25, #20]
    str w6, [x25, #24]
    str w7, [x25, #28]
    str w8, [x25, #32]
    str w9, [x25, #36]
    str w10, [x25, #40]
    str w11, [x25, #44]
    str w12, [x25, #48]
    str w13, [x25, #52]
    str w14, [x25, #56]
    str w15, [x25, #60]
    str w16, [x25, #64]
    str w17, [x25, #68]
    str w19, [x25, #72]
    str w20, [x25, #76]
    str w21, [x25, #80]
    str w22, [x25, #84]
    str w23, [x25, #88]
    str w24, [x25, #92]
.Lllh32_scalar_return:
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    add sp, sp, #128
    ret
#ifndef __APPLE__
.size FN(pqf_llh32), .-FN(pqf_llh32)
#endif
/* LLH register-resident scalar core; preserves x19-x30 and excludes x18.
 * Algorithm: /Users/bytedance/dev/PQForge/vendor/ngcc-opt-aarch64/hash-16/LLH-512/llh_core.c
 * Reference entry: /Users/bytedance/Library/Caches/pqforge-arm-optimization/hash-batch-b/reference/hash-16/LLH-512.c
 * void pqf_llh64(void *state, const void *constants, unsigned rounds);
 * Little-endian AArch64 normal memory; state may be byte-unaligned.
 */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text
.p2align 4
.globl FN(pqf_llh64)
#ifndef __APPLE__
.type FN(pqf_llh64), %function
#endif
FN(pqf_llh64):
    sub sp, sp, #128
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    str x0, [sp, #96]
    str x1, [sp, #104]
    str w2, [sp, #112]
    cbz w2, .Lllh64_scalar_return
    ldr x1, [x0, #8]
    ldr x2, [x0, #16]
    ldr x3, [x0, #24]
    ldr x4, [x0, #32]
    ldr x5, [x0, #40]
    ldr x6, [x0, #48]
    ldr x7, [x0, #56]
    ldr x8, [x0, #64]
    ldr x9, [x0, #72]
    ldr x10, [x0, #80]
    ldr x11, [x0, #88]
    ldr x12, [x0, #96]
    ldr x13, [x0, #104]
    ldr x14, [x0, #112]
    ldr x15, [x0, #120]
    ldr x16, [x0, #128]
    ldr x17, [x0, #136]
    ldr x19, [x0, #144]
    ldr x20, [x0, #152]
    ldr x21, [x0, #160]
    ldr x22, [x0, #168]
    ldr x23, [x0, #176]
    ldr x24, [x0, #184]
    ldr x0, [x0]
.Lllh64_scalar_round:
    // Nonlinear column 0: preserve all six inputs until exchange.
    and x25, x4, x12
    and x26, x8, x16
    and x27, x12, x21
    and x28, x16, x0
    and x29, x21, x4
    and x30, x0, x8
    eor x25, x25, x8
    eor x26, x26, x12
    eor x27, x27, x16
    eor x28, x28, x21
    eor x29, x29, x0
    eor x30, x30, x4
    eor x25, x25, x0
    eor x26, x26, x4
    eor x27, x27, x8
    eor x28, x28, x12
    eor x29, x29, x16
    eor x30, x30, x21
    mvn x25, x25
    mvn x26, x26
    mvn x28, x28
    mvn x29, x29
    // Nonlinear column 1: preserve all six inputs until exchange.
    and x0, x5, x13
    and x4, x9, x17
    and x8, x13, x22
    and x12, x17, x1
    and x16, x22, x5
    and x21, x1, x9
    eor x0, x0, x9
    eor x4, x4, x13
    eor x8, x8, x17
    eor x12, x12, x22
    eor x16, x16, x1
    eor x21, x21, x5
    eor x0, x0, x1
    eor x4, x4, x5
    eor x8, x8, x9
    eor x12, x12, x13
    eor x16, x16, x17
    eor x21, x21, x22
    mvn x0, x0
    mvn x4, x4
    mvn x12, x12
    mvn x16, x16
    // Nonlinear column 2: preserve all six inputs until exchange.
    and x1, x6, x14
    and x5, x10, x19
    and x9, x14, x23
    and x13, x19, x2
    and x17, x23, x6
    and x22, x2, x10
    eor x1, x1, x10
    eor x5, x5, x14
    eor x9, x9, x19
    eor x13, x13, x23
    eor x17, x17, x2
    eor x22, x22, x6
    eor x1, x1, x2
    eor x5, x5, x6
    eor x9, x9, x10
    eor x13, x13, x14
    eor x17, x17, x19
    eor x22, x22, x23
    mvn x1, x1
    mvn x5, x5
    mvn x13, x13
    mvn x17, x17
    // Nonlinear column 3: preserve all six inputs until exchange.
    and x2, x7, x15
    and x6, x11, x20
    and x10, x15, x24
    and x14, x20, x3
    and x19, x24, x7
    and x23, x3, x11
    eor x2, x2, x11
    eor x6, x6, x15
    eor x10, x10, x20
    eor x14, x14, x24
    eor x19, x19, x3
    eor x23, x23, x7
    eor x2, x2, x3
    eor x6, x6, x7
    eor x10, x10, x11
    eor x14, x14, x15
    eor x19, x19, x20
    eor x23, x23, x24
    mvn x2, x2
    mvn x6, x6
    mvn x14, x14
    mvn x19, x19
    // Linear family 0: parity XOR each original word.
    eor x3, x26, x8
    eor x3, x3, x17
    eor x3, x3, x23
    eor x26, x26, x3
    eor x8, x8, x3
    eor x17, x17, x3
    eor x23, x23, x3
    // Linear family 1: parity XOR each original word.
    eor x3, x27, x0
    eor x3, x3, x22
    eor x3, x3, x14
    eor x27, x27, x3
    eor x0, x0, x3
    eor x22, x22, x3
    eor x14, x14, x3
    // Linear family 2: parity XOR each original word.
    eor x3, x28, x16
    eor x3, x3, x5
    eor x3, x3, x2
    eor x28, x28, x3
    eor x16, x16, x3
    eor x5, x5, x3
    eor x2, x2, x3
    // Linear family 3: parity XOR each original word.
    eor x3, x30, x4
    eor x3, x3, x9
    eor x3, x3, x19
    eor x30, x30, x3
    eor x4, x4, x3
    eor x9, x9, x3
    eor x19, x19, x3
    // Linear family 4: parity XOR each original word.
    eor x3, x25, x21
    eor x3, x3, x13
    eor x3, x3, x10
    eor x25, x25, x3
    eor x21, x21, x3
    eor x13, x13, x3
    eor x10, x10, x3
    // Linear family 5: parity XOR each original word.
    eor x3, x29, x12
    eor x3, x3, x1
    eor x3, x3, x6
    eor x29, x29, x3
    eor x12, x12, x3
    eor x1, x1, x3
    eor x6, x6, x3
    // Normalize to x0..x17,x19..x24; drain acyclic moves before cycles.
    mov x3, x23
    mov x7, x14
    mov x11, x2
    mov x2, x17
    mov x14, x9
    mov x9, x16
    mov x15, x19
    mov x16, x25
    mov x17, x21
    mov x19, x13
    mov x13, x4
    mov x4, x27
    mov x20, x10
    mov x10, x5
    mov x5, x0
    mov x0, x26
    mov x21, x29
    mov x23, x1
    mov x1, x8
    mov x8, x28
    mov x24, x6
    mov x6, x22
    mov x22, x12
    mov x12, x30
    // ROTL32(SIGMA) is one ROR32(32-SIGMA) per logical word.
    ror x0, x0, #62
    ror x1, x1, #39
    ror x2, x2, #44
    ror x3, x3, #13
    ror x4, x4, #49
    ror x5, x5, #24
    ror x6, x6, #27
    ror x7, x7, #58
    ror x8, x8, #28
    ror x9, x9, #1
    ror x10, x10, #2
    ror x11, x11, #31
    ror x12, x12, #63
    ror x13, x13, #34
    ror x14, x14, #33
    ror x15, x15, #60
    ror x16, x16, #26
    ror x17, x17, #59
    ror x19, x19, #56
    ror x20, x20, #17
    ror x21, x21, #45
    ror x22, x22, #12
    ror x23, x23, #7
    ror x24, x24, #30
    ldr x25, [sp, #104]
    ldr x26, [x25], #8
    eor x24, x24, x26
    str x25, [sp, #104]
    ldr w26, [sp, #112]
    subs w26, w26, #1
    str w26, [sp, #112]
    b.ne .Lllh64_scalar_round
    ldr x25, [sp, #96]
    str x0, [x25, #0]
    str x1, [x25, #8]
    str x2, [x25, #16]
    str x3, [x25, #24]
    str x4, [x25, #32]
    str x5, [x25, #40]
    str x6, [x25, #48]
    str x7, [x25, #56]
    str x8, [x25, #64]
    str x9, [x25, #72]
    str x10, [x25, #80]
    str x11, [x25, #88]
    str x12, [x25, #96]
    str x13, [x25, #104]
    str x14, [x25, #112]
    str x15, [x25, #120]
    str x16, [x25, #128]
    str x17, [x25, #136]
    str x19, [x25, #144]
    str x20, [x25, #152]
    str x21, [x25, #160]
    str x22, [x25, #168]
    str x23, [x25, #176]
    str x24, [x25, #184]
.Lllh64_scalar_return:
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    add sp, sp, #128
    ret
#ifndef __APPLE__
.size FN(pqf_llh64), .-FN(pqf_llh64)
#endif
.p2align 4
.globl FN(pqf_llh96)
FN(pqf_llh96):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q8, [x0, #128]
    ldr q9, [x0, #144]
    ldr q10, [x0, #160]
    ldr q11, [x0, #176]
    ldr q12, [x0, #192]
    ldr q13, [x0, #208]
    ldr q14, [x0, #224]
    ldr q15, [x0, #240]
    ldr q16, [x0, #256]
    ldr q17, [x0, #272]
    ldr q18, [x0, #288]
    ldr q19, [x0, #304]
    ldr q20, [x0, #320]
    ldr q21, [x0, #336]
    ldr q22, [x0, #352]
    ldr q23, [x0, #368]
.Lllh96_round:
    and v24.16b, v4.16b, v12.16b
    eor3 v24.16b, v24.16b, v8.16b, v0.16b
    mvn v24.16b, v24.16b
    and v25.16b, v8.16b, v16.16b
    eor3 v25.16b, v25.16b, v12.16b, v4.16b
    mvn v25.16b, v25.16b
    and v26.16b, v12.16b, v20.16b
    eor3 v26.16b, v26.16b, v16.16b, v8.16b
    and v27.16b, v16.16b, v0.16b
    eor3 v27.16b, v27.16b, v20.16b, v12.16b
    mvn v27.16b, v27.16b
    and v28.16b, v20.16b, v4.16b
    eor3 v28.16b, v28.16b, v0.16b, v16.16b
    mvn v28.16b, v28.16b
    and v29.16b, v0.16b, v8.16b
    eor3 v29.16b, v29.16b, v4.16b, v20.16b
    and v0.16b, v5.16b, v13.16b
    eor3 v0.16b, v0.16b, v9.16b, v1.16b
    mvn v0.16b, v0.16b
    and v4.16b, v9.16b, v17.16b
    eor3 v4.16b, v4.16b, v13.16b, v5.16b
    mvn v4.16b, v4.16b
    and v8.16b, v13.16b, v21.16b
    eor3 v8.16b, v8.16b, v17.16b, v9.16b
    and v12.16b, v17.16b, v1.16b
    eor3 v12.16b, v12.16b, v21.16b, v13.16b
    mvn v12.16b, v12.16b
    and v16.16b, v21.16b, v5.16b
    eor3 v16.16b, v16.16b, v1.16b, v17.16b
    mvn v16.16b, v16.16b
    and v20.16b, v1.16b, v9.16b
    eor3 v20.16b, v20.16b, v5.16b, v21.16b
    and v1.16b, v6.16b, v14.16b
    eor3 v1.16b, v1.16b, v10.16b, v2.16b
    mvn v1.16b, v1.16b
    and v5.16b, v10.16b, v18.16b
    eor3 v5.16b, v5.16b, v14.16b, v6.16b
    mvn v5.16b, v5.16b
    and v9.16b, v14.16b, v22.16b
    eor3 v9.16b, v9.16b, v18.16b, v10.16b
    and v13.16b, v18.16b, v2.16b
    eor3 v13.16b, v13.16b, v22.16b, v14.16b
    mvn v13.16b, v13.16b
    and v17.16b, v22.16b, v6.16b
    eor3 v17.16b, v17.16b, v2.16b, v18.16b
    mvn v17.16b, v17.16b
    and v21.16b, v2.16b, v10.16b
    eor3 v21.16b, v21.16b, v6.16b, v22.16b
    and v2.16b, v7.16b, v15.16b
    eor3 v2.16b, v2.16b, v11.16b, v3.16b
    mvn v2.16b, v2.16b
    and v6.16b, v11.16b, v19.16b
    eor3 v6.16b, v6.16b, v15.16b, v7.16b
    mvn v6.16b, v6.16b
    and v10.16b, v15.16b, v23.16b
    eor3 v10.16b, v10.16b, v19.16b, v11.16b
    and v14.16b, v19.16b, v3.16b
    eor3 v14.16b, v14.16b, v23.16b, v15.16b
    mvn v14.16b, v14.16b
    and v18.16b, v23.16b, v7.16b
    eor3 v18.16b, v18.16b, v3.16b, v19.16b
    mvn v18.16b, v18.16b
    and v22.16b, v3.16b, v11.16b
    eor3 v22.16b, v22.16b, v7.16b, v23.16b
    eor v30.16b, v25.16b, v8.16b
    eor v31.16b, v17.16b, v22.16b
    eor v30.16b, v30.16b, v31.16b
    eor v25.16b, v25.16b, v30.16b
    eor v8.16b, v8.16b, v30.16b
    eor v17.16b, v17.16b, v30.16b
    eor v22.16b, v22.16b, v30.16b
    eor v30.16b, v26.16b, v0.16b
    eor v31.16b, v21.16b, v14.16b
    eor v30.16b, v30.16b, v31.16b
    eor v26.16b, v26.16b, v30.16b
    eor v0.16b, v0.16b, v30.16b
    eor v21.16b, v21.16b, v30.16b
    eor v14.16b, v14.16b, v30.16b
    eor v30.16b, v27.16b, v16.16b
    eor v31.16b, v5.16b, v2.16b
    eor v30.16b, v30.16b, v31.16b
    eor v27.16b, v27.16b, v30.16b
    eor v16.16b, v16.16b, v30.16b
    eor v5.16b, v5.16b, v30.16b
    eor v2.16b, v2.16b, v30.16b
    eor v30.16b, v29.16b, v4.16b
    eor v31.16b, v9.16b, v18.16b
    eor v30.16b, v30.16b, v31.16b
    eor v29.16b, v29.16b, v30.16b
    eor v4.16b, v4.16b, v30.16b
    eor v9.16b, v9.16b, v30.16b
    eor v18.16b, v18.16b, v30.16b
    eor v30.16b, v24.16b, v20.16b
    eor v31.16b, v13.16b, v10.16b
    eor v30.16b, v30.16b, v31.16b
    eor v24.16b, v24.16b, v30.16b
    eor v20.16b, v20.16b, v30.16b
    eor v13.16b, v13.16b, v30.16b
    eor v10.16b, v10.16b, v30.16b
    eor v30.16b, v28.16b, v12.16b
    eor v31.16b, v1.16b, v6.16b
    eor v30.16b, v30.16b, v31.16b
    eor v28.16b, v28.16b, v30.16b
    eor v12.16b, v12.16b, v30.16b
    eor v1.16b, v1.16b, v30.16b
    eor v6.16b, v6.16b, v30.16b
    mov v3.16b, v22.16b
    mov v7.16b, v14.16b
    mov v11.16b, v2.16b
    mov v2.16b, v17.16b
    mov v14.16b, v9.16b
    mov v9.16b, v16.16b
    mov v15.16b, v18.16b
    mov v16.16b, v24.16b
    mov v17.16b, v20.16b
    mov v18.16b, v13.16b
    mov v13.16b, v4.16b
    mov v4.16b, v26.16b
    mov v19.16b, v10.16b
    mov v10.16b, v5.16b
    mov v5.16b, v0.16b
    mov v0.16b, v25.16b
    mov v20.16b, v28.16b
    mov v22.16b, v1.16b
    mov v1.16b, v8.16b
    mov v8.16b, v27.16b
    mov v23.16b, v6.16b
    mov v6.16b, v21.16b
    mov v21.16b, v12.16b
    mov v12.16b, v29.16b
    adr x3, .Lllh96_rotate_indices
    ldr q25, [x3, #0]
    ldr q26, [x3, #16]
    ldr q27, [x3, #32]
    tbl v28.16b, {v0.16b}, v25.16b
    tbl v29.16b, {v0.16b}, v26.16b
    shl v28.4s, v28.4s, #2
    ushr v29.4s, v29.4s, #30
    orr v0.16b, v28.16b, v29.16b
    tbl v28.16b, {v1.16b}, v25.16b
    tbl v29.16b, {v1.16b}, v26.16b
    shl v28.4s, v28.4s, #11
    ushr v29.4s, v29.4s, #21
    orr v1.16b, v28.16b, v29.16b
    tbl v28.16b, {v2.16b}, v25.16b
    tbl v29.16b, {v2.16b}, v26.16b
    shl v28.4s, v28.4s, #28
    ushr v29.4s, v29.4s, #4
    orr v2.16b, v28.16b, v29.16b
    tbl v28.16b, {v3.16b}, v26.16b
    tbl v29.16b, {v3.16b}, v27.16b
    shl v28.4s, v28.4s, #21
    ushr v29.4s, v29.4s, #11
    orr v3.16b, v28.16b, v29.16b
    tbl v28.16b, {v4.16b}, v25.16b
    tbl v29.16b, {v4.16b}, v26.16b
    shl v28.4s, v28.4s, #19
    ushr v29.4s, v29.4s, #13
    orr v4.16b, v28.16b, v29.16b
    tbl v28.16b, {v5.16b}, v26.16b
    tbl v29.16b, {v5.16b}, v27.16b
    shl v28.4s, v28.4s, #2
    ushr v29.4s, v29.4s, #30
    orr v5.16b, v28.16b, v29.16b
    tbl v28.16b, {v6.16b}, v26.16b
    tbl v29.16b, {v6.16b}, v27.16b
    shl v28.4s, v28.4s, #25
    ushr v29.4s, v29.4s, #7
    orr v6.16b, v28.16b, v29.16b
    tbl v28.16b, {v7.16b}, v27.16b
    tbl v29.16b, {v7.16b}, v25.16b
    shl v28.4s, v28.4s, #24
    ushr v29.4s, v29.4s, #8
    orr v7.16b, v28.16b, v29.16b
    tbl v28.16b, {v8.16b}, v26.16b
    tbl v29.16b, {v8.16b}, v27.16b
    shl v28.4s, v28.4s, #20
    ushr v29.4s, v29.4s, #12
    orr v8.16b, v28.16b, v29.16b
    tbl v28.16b, {v9.16b}, v27.16b
    tbl v29.16b, {v9.16b}, v25.16b
    shl v28.4s, v28.4s, #9
    ushr v29.4s, v29.4s, #23
    orr v9.16b, v28.16b, v29.16b
    tbl v28.16b, {v10.16b}, v25.16b
    tbl v29.16b, {v10.16b}, v26.16b
    shl v28.4s, v28.4s, #6
    ushr v29.4s, v29.4s, #26
    orr v10.16b, v28.16b, v29.16b
    tbl v28.16b, {v11.16b}, v26.16b
    tbl v29.16b, {v11.16b}, v27.16b
    shl v28.4s, v28.4s, #11
    ushr v29.4s, v29.4s, #21
    orr v11.16b, v28.16b, v29.16b
    tbl v28.16b, {v12.16b}, v25.16b
    tbl v29.16b, {v12.16b}, v26.16b
    shl v28.4s, v28.4s, #5
    ushr v29.4s, v29.4s, #27
    orr v12.16b, v28.16b, v29.16b
    tbl v28.16b, {v13.16b}, v26.16b
    mov v13.16b, v28.16b
    tbl v28.16b, {v14.16b}, v27.16b
    tbl v29.16b, {v14.16b}, v25.16b
    shl v28.4s, v28.4s, #3
    ushr v29.4s, v29.4s, #29
    orr v14.16b, v28.16b, v29.16b
    tbl v28.16b, {v15.16b}, v25.16b
    tbl v29.16b, {v15.16b}, v26.16b
    shl v28.4s, v28.4s, #14
    ushr v29.4s, v29.4s, #18
    orr v15.16b, v28.16b, v29.16b
    tbl v28.16b, {v16.16b}, v27.16b
    tbl v29.16b, {v16.16b}, v25.16b
    shl v28.4s, v28.4s, #6
    ushr v29.4s, v29.4s, #26
    orr v16.16b, v28.16b, v29.16b
    tbl v28.16b, {v17.16b}, v25.16b
    tbl v29.16b, {v17.16b}, v26.16b
    shl v28.4s, v28.4s, #7
    ushr v29.4s, v29.4s, #25
    orr v17.16b, v28.16b, v29.16b
    tbl v28.16b, {v18.16b}, v26.16b
    tbl v29.16b, {v18.16b}, v27.16b
    shl v28.4s, v28.4s, #16
    ushr v29.4s, v29.4s, #16
    orr v18.16b, v28.16b, v29.16b
    tbl v28.16b, {v19.16b}, v25.16b
    tbl v29.16b, {v19.16b}, v26.16b
    shl v28.4s, v28.4s, #1
    ushr v29.4s, v29.4s, #31
    orr v19.16b, v28.16b, v29.16b
    tbl v28.16b, {v20.16b}, v26.16b
    tbl v29.16b, {v20.16b}, v27.16b
    shl v28.4s, v28.4s, #23
    ushr v29.4s, v29.4s, #9
    orr v20.16b, v28.16b, v29.16b
    tbl v28.16b, {v21.16b}, v27.16b
    tbl v29.16b, {v21.16b}, v25.16b
    shl v28.4s, v28.4s, #30
    ushr v29.4s, v29.4s, #2
    orr v21.16b, v28.16b, v29.16b
    tbl v28.16b, {v22.16b}, v26.16b
    tbl v29.16b, {v22.16b}, v27.16b
    shl v28.4s, v28.4s, #13
    ushr v29.4s, v29.4s, #19
    orr v22.16b, v28.16b, v29.16b
    tbl v28.16b, {v23.16b}, v25.16b
    tbl v29.16b, {v23.16b}, v26.16b
    shl v28.4s, v28.4s, #4
    ushr v29.4s, v29.4s, #28
    orr v23.16b, v28.16b, v29.16b
    ldr q24, [x1], #16
    eor v23.16b, v23.16b, v24.16b
    subs w2, w2, #1
    b.ne .Lllh96_round
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    str q8, [x0, #128]
    str q9, [x0, #144]
    str q10, [x0, #160]
    str q11, [x0, #176]
    str q12, [x0, #192]
    str q13, [x0, #208]
    str q14, [x0, #224]
    str q15, [x0, #240]
    str q16, [x0, #256]
    str q17, [x0, #272]
    str q18, [x0, #288]
    str q19, [x0, #304]
    str q20, [x0, #320]
    str q21, [x0, #336]
    str q22, [x0, #352]
    str q23, [x0, #368]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.globl FN(pqf_llh128)
FN(pqf_llh128):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q8, [x0, #128]
    ldr q9, [x0, #144]
    ldr q10, [x0, #160]
    ldr q11, [x0, #176]
    ldr q12, [x0, #192]
    ldr q13, [x0, #208]
    ldr q14, [x0, #224]
    ldr q15, [x0, #240]
    ldr q16, [x0, #256]
    ldr q17, [x0, #272]
    ldr q18, [x0, #288]
    ldr q19, [x0, #304]
    ldr q20, [x0, #320]
    ldr q21, [x0, #336]
    ldr q22, [x0, #352]
    ldr q23, [x0, #368]
.Lllh128_round:
    and v24.16b, v4.16b, v12.16b
    eor3 v24.16b, v24.16b, v8.16b, v0.16b
    mvn v24.16b, v24.16b
    and v25.16b, v8.16b, v16.16b
    eor3 v25.16b, v25.16b, v12.16b, v4.16b
    mvn v25.16b, v25.16b
    and v26.16b, v12.16b, v20.16b
    eor3 v26.16b, v26.16b, v16.16b, v8.16b
    and v27.16b, v16.16b, v0.16b
    eor3 v27.16b, v27.16b, v20.16b, v12.16b
    mvn v27.16b, v27.16b
    and v28.16b, v20.16b, v4.16b
    eor3 v28.16b, v28.16b, v0.16b, v16.16b
    mvn v28.16b, v28.16b
    and v29.16b, v0.16b, v8.16b
    eor3 v29.16b, v29.16b, v4.16b, v20.16b
    and v0.16b, v5.16b, v13.16b
    eor3 v0.16b, v0.16b, v9.16b, v1.16b
    mvn v0.16b, v0.16b
    and v4.16b, v9.16b, v17.16b
    eor3 v4.16b, v4.16b, v13.16b, v5.16b
    mvn v4.16b, v4.16b
    and v8.16b, v13.16b, v21.16b
    eor3 v8.16b, v8.16b, v17.16b, v9.16b
    and v12.16b, v17.16b, v1.16b
    eor3 v12.16b, v12.16b, v21.16b, v13.16b
    mvn v12.16b, v12.16b
    and v16.16b, v21.16b, v5.16b
    eor3 v16.16b, v16.16b, v1.16b, v17.16b
    mvn v16.16b, v16.16b
    and v20.16b, v1.16b, v9.16b
    eor3 v20.16b, v20.16b, v5.16b, v21.16b
    and v1.16b, v6.16b, v14.16b
    eor3 v1.16b, v1.16b, v10.16b, v2.16b
    mvn v1.16b, v1.16b
    and v5.16b, v10.16b, v18.16b
    eor3 v5.16b, v5.16b, v14.16b, v6.16b
    mvn v5.16b, v5.16b
    and v9.16b, v14.16b, v22.16b
    eor3 v9.16b, v9.16b, v18.16b, v10.16b
    and v13.16b, v18.16b, v2.16b
    eor3 v13.16b, v13.16b, v22.16b, v14.16b
    mvn v13.16b, v13.16b
    and v17.16b, v22.16b, v6.16b
    eor3 v17.16b, v17.16b, v2.16b, v18.16b
    mvn v17.16b, v17.16b
    and v21.16b, v2.16b, v10.16b
    eor3 v21.16b, v21.16b, v6.16b, v22.16b
    and v2.16b, v7.16b, v15.16b
    eor3 v2.16b, v2.16b, v11.16b, v3.16b
    mvn v2.16b, v2.16b
    and v6.16b, v11.16b, v19.16b
    eor3 v6.16b, v6.16b, v15.16b, v7.16b
    mvn v6.16b, v6.16b
    and v10.16b, v15.16b, v23.16b
    eor3 v10.16b, v10.16b, v19.16b, v11.16b
    and v14.16b, v19.16b, v3.16b
    eor3 v14.16b, v14.16b, v23.16b, v15.16b
    mvn v14.16b, v14.16b
    and v18.16b, v23.16b, v7.16b
    eor3 v18.16b, v18.16b, v3.16b, v19.16b
    mvn v18.16b, v18.16b
    and v22.16b, v3.16b, v11.16b
    eor3 v22.16b, v22.16b, v7.16b, v23.16b
    eor v30.16b, v25.16b, v8.16b
    eor v31.16b, v17.16b, v22.16b
    eor v30.16b, v30.16b, v31.16b
    eor v25.16b, v25.16b, v30.16b
    eor v8.16b, v8.16b, v30.16b
    eor v17.16b, v17.16b, v30.16b
    eor v22.16b, v22.16b, v30.16b
    eor v30.16b, v26.16b, v0.16b
    eor v31.16b, v21.16b, v14.16b
    eor v30.16b, v30.16b, v31.16b
    eor v26.16b, v26.16b, v30.16b
    eor v0.16b, v0.16b, v30.16b
    eor v21.16b, v21.16b, v30.16b
    eor v14.16b, v14.16b, v30.16b
    eor v30.16b, v27.16b, v16.16b
    eor v31.16b, v5.16b, v2.16b
    eor v30.16b, v30.16b, v31.16b
    eor v27.16b, v27.16b, v30.16b
    eor v16.16b, v16.16b, v30.16b
    eor v5.16b, v5.16b, v30.16b
    eor v2.16b, v2.16b, v30.16b
    eor v30.16b, v29.16b, v4.16b
    eor v31.16b, v9.16b, v18.16b
    eor v30.16b, v30.16b, v31.16b
    eor v29.16b, v29.16b, v30.16b
    eor v4.16b, v4.16b, v30.16b
    eor v9.16b, v9.16b, v30.16b
    eor v18.16b, v18.16b, v30.16b
    eor v30.16b, v24.16b, v20.16b
    eor v31.16b, v13.16b, v10.16b
    eor v30.16b, v30.16b, v31.16b
    eor v24.16b, v24.16b, v30.16b
    eor v20.16b, v20.16b, v30.16b
    eor v13.16b, v13.16b, v30.16b
    eor v10.16b, v10.16b, v30.16b
    eor v30.16b, v28.16b, v12.16b
    eor v31.16b, v1.16b, v6.16b
    eor v30.16b, v30.16b, v31.16b
    eor v28.16b, v28.16b, v30.16b
    eor v12.16b, v12.16b, v30.16b
    eor v1.16b, v1.16b, v30.16b
    eor v6.16b, v6.16b, v30.16b
    mov v3.16b, v22.16b
    mov v7.16b, v14.16b
    mov v11.16b, v2.16b
    mov v2.16b, v17.16b
    mov v14.16b, v9.16b
    mov v9.16b, v16.16b
    mov v15.16b, v18.16b
    mov v16.16b, v24.16b
    mov v17.16b, v20.16b
    mov v18.16b, v13.16b
    mov v13.16b, v4.16b
    mov v4.16b, v26.16b
    mov v19.16b, v10.16b
    mov v10.16b, v5.16b
    mov v5.16b, v0.16b
    mov v0.16b, v25.16b
    mov v20.16b, v28.16b
    mov v22.16b, v1.16b
    mov v1.16b, v8.16b
    mov v8.16b, v27.16b
    mov v23.16b, v6.16b
    mov v6.16b, v21.16b
    mov v21.16b, v12.16b
    mov v12.16b, v29.16b
    ext v25.16b, v0.16b, v0.16b, #8
    shl v24.2d, v0.2d, #1
    ushr v25.2d, v25.2d, #63
    orr v0.16b, v24.16b, v25.16b
    ext v25.16b, v1.16b, v1.16b, #8
    shl v24.2d, v1.2d, #16
    ushr v25.2d, v25.2d, #48
    orr v1.16b, v24.16b, v25.16b
    ext v25.16b, v2.16b, v2.16b, #8
    shl v24.2d, v2.2d, #55
    ushr v25.2d, v25.2d, #9
    orr v2.16b, v24.16b, v25.16b
    ext v3.16b, v3.16b, v3.16b, #8
    ext v25.16b, v3.16b, v3.16b, #8
    shl v24.2d, v3.2d, #54
    ushr v25.2d, v25.2d, #10
    orr v3.16b, v24.16b, v25.16b
    ext v25.16b, v4.16b, v4.16b, #8
    shl v24.2d, v4.2d, #10
    ushr v25.2d, v25.2d, #54
    orr v4.16b, v24.16b, v25.16b
    ext v25.16b, v5.16b, v5.16b, #8
    shl v24.2d, v5.2d, #29
    ushr v25.2d, v25.2d, #35
    orr v5.16b, v24.16b, v25.16b
    ext v6.16b, v6.16b, v6.16b, #8
    ext v25.16b, v6.16b, v6.16b, #8
    shl v24.2d, v6.2d, #8
    ushr v25.2d, v25.2d, #56
    orr v6.16b, v24.16b, v25.16b
    ext v25.16b, v7.16b, v7.16b, #8
    shl v24.2d, v7.2d, #11
    ushr v25.2d, v25.2d, #53
    orr v7.16b, v24.16b, v25.16b
    ext v25.16b, v8.16b, v8.16b, #8
    shl v24.2d, v8.2d, #35
    ushr v25.2d, v25.2d, #29
    orr v8.16b, v24.16b, v25.16b
    ext v25.16b, v9.16b, v9.16b, #8
    shl v24.2d, v9.2d, #58
    ushr v25.2d, v25.2d, #6
    orr v9.16b, v24.16b, v25.16b
    ext v10.16b, v10.16b, v10.16b, #8
    ext v25.16b, v10.16b, v10.16b, #8
    shl v24.2d, v10.2d, #41
    ushr v25.2d, v25.2d, #23
    orr v10.16b, v24.16b, v25.16b
    ext v25.16b, v11.16b, v11.16b, #8
    shl v24.2d, v11.2d, #48
    ushr v25.2d, v25.2d, #16
    orr v11.16b, v24.16b, v25.16b
    ext v12.16b, v12.16b, v12.16b, #8
    ext v25.16b, v12.16b, v12.16b, #8
    shl v24.2d, v12.2d, #12
    ushr v25.2d, v25.2d, #52
    orr v12.16b, v24.16b, v25.16b
    ext v13.16b, v13.16b, v13.16b, #8
    ext v25.16b, v13.16b, v13.16b, #8
    shl v24.2d, v13.2d, #39
    ushr v25.2d, v25.2d, #25
    orr v13.16b, v24.16b, v25.16b
    ext v25.16b, v14.16b, v14.16b, #8
    shl v24.2d, v14.2d, #26
    ushr v25.2d, v25.2d, #38
    orr v14.16b, v24.16b, v25.16b
    ext v15.16b, v15.16b, v15.16b, #8
    ext v25.16b, v15.16b, v15.16b, #8
    shl v24.2d, v15.2d, #37
    ushr v25.2d, v25.2d, #27
    orr v15.16b, v24.16b, v25.16b
    ext v25.16b, v16.16b, v16.16b, #8
    shl v24.2d, v16.2d, #5
    ushr v25.2d, v25.2d, #59
    orr v16.16b, v24.16b, v25.16b
    ext v25.16b, v17.16b, v17.16b, #8
    shl v24.2d, v17.2d, #36
    ushr v25.2d, v25.2d, #28
    orr v17.16b, v24.16b, v25.16b
    ext v18.16b, v18.16b, v18.16b, #8
    ext v25.16b, v18.16b, v18.16b, #8
    shl v24.2d, v18.2d, #27
    ushr v25.2d, v25.2d, #37
    orr v18.16b, v24.16b, v25.16b
    ext v25.16b, v19.16b, v19.16b, #8
    shl v24.2d, v19.2d, #42
    ushr v25.2d, v25.2d, #22
    orr v19.16b, v24.16b, v25.16b
    ext v20.16b, v20.16b, v20.16b, #8
    ext v25.16b, v20.16b, v20.16b, #8
    shl v24.2d, v20.2d, #14
    ushr v25.2d, v25.2d, #50
    orr v20.16b, v24.16b, v25.16b
    ext v21.16b, v21.16b, v21.16b, #8
    ext v25.16b, v21.16b, v21.16b, #8
    shl v24.2d, v21.2d, #49
    ushr v25.2d, v25.2d, #15
    orr v21.16b, v24.16b, v25.16b
    ext v25.16b, v22.16b, v22.16b, #8
    shl v24.2d, v22.2d, #44
    ushr v25.2d, v25.2d, #20
    orr v22.16b, v24.16b, v25.16b
    ext v23.16b, v23.16b, v23.16b, #8
    ext v25.16b, v23.16b, v23.16b, #8
    shl v24.2d, v23.2d, #63
    ushr v25.2d, v25.2d, #1
    orr v23.16b, v24.16b, v25.16b
    ldr q24, [x1], #16
    eor v23.16b, v23.16b, v24.16b
    subs w2, w2, #1
    b.ne .Lllh128_round
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    str q8, [x0, #128]
    str q9, [x0, #144]
    str q10, [x0, #160]
    str q11, [x0, #176]
    str q12, [x0, #192]
    str q13, [x0, #208]
    str q14, [x0, #224]
    str q15, [x0, #240]
    str q16, [x0, #256]
    str q17, [x0, #272]
    str q18, [x0, #288]
    str q19, [x0, #304]
    str q20, [x0, #320]
    str q21, [x0, #336]
    str q22, [x0, #352]
    str q23, [x0, #368]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.Lllh96_rotate_indices:
    .byte 0, 1, 2, 3, 255, 255, 255, 255, 8, 9, 10, 11, 12, 13, 14, 15
    .byte 12, 13, 14, 15, 255, 255, 255, 255, 0, 1, 2, 3, 8, 9, 10, 11
    .byte 8, 9, 10, 11, 255, 255, 255, 255, 12, 13, 14, 15, 0, 1, 2, 3
