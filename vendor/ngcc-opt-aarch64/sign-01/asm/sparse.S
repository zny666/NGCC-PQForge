#ifdef PQF_AIGIS_SPARSE_UNROLL
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* Four-vector batches retain whole-word carries and wrapping coefficients.
 * Partially overlapping ranges retain the original forward two-word loop. */
.macro add_kernel name, lanes, bits, bulk, unitshift
.p2align 4
.globl \name
\name:
    cbz x2, 4f
    cmp x0, x1
    b.eq 0f
    lsl x3, x2, #\unitshift
    sub x4, x0, x1
    cmp x4, x3
    b.lo 2f
    sub x4, x1, x0
    cmp x4, x3
    b.lo 2f
0:
    cmp x2, #\bulk
    b.lo 2f
1:
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    ldp q4, q5, [x1]
    ldp q6, q7, [x1, #32]
    add v0.\bits, v0.\bits, v4.\bits
    add v1.\bits, v1.\bits, v5.\bits
    add v2.\bits, v2.\bits, v6.\bits
    add v3.\bits, v3.\bits, v7.\bits
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    add x0, x0, #64
    add x1, x1, #64
    sub x2, x2, #\bulk
    cmp x2, #\bulk
    b.hs 1b
2:
    cmp x2, #\lanes
    b.lo 3f
    ldr q0, [x0]
    ldr q1, [x1], #16
    add v0.\bits, v0.\bits, v1.\bits
    str q0, [x0], #16
    sub x2, x2, #\lanes
    b 2b
3:
    cbz x2, 4f
.if \unitshift == 3
    ldr x3, [x0]
    ldr x4, [x1], #8
    add x3, x3, x4
    str x3, [x0], #8
.else
    ldr w3, [x0]
    ldr w4, [x1], #4
    add w3, w3, w4
    str w3, [x0], #4
.endif
    subs x2, x2, #1
    b.ne 3b
4:
    ret
.endm
add_kernel SYM(pqf_aigis_add64), 2, 2d, 8, 3
add_kernel SYM(pqf_aigis_add32), 4, 4s, 16, 2
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif

#else
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4

/* (accumulator, shifted_table, 64-bit words).
 * Each lane preserves the reference's whole-word addition, including carries
 * between packed byte/uint16 slots. No byte-wise saturation or masking. */
.globl SYM(pqf_aigis_add64)
SYM(pqf_aigis_add64):
    cbz x2, 3f
1:
    cmp x2, #2
    b.lo 2f
    ldr q0, [x0]
    ldr q1, [x1], #16
    add v0.2d, v0.2d, v1.2d
    str q0, [x0], #16
    sub x2, x2, #2
    cbnz x2, 1b
    ret
2:
    ldr x3, [x0]
    ldr x4, [x1]
    add x3, x3, x4
    str x3, [x0]
3:
    ret

/* (accumulator, shifted_table, int32 coefficients), -fwrapv semantics. */
.p2align 4
.globl SYM(pqf_aigis_add32)
SYM(pqf_aigis_add32):
    cbz x2, 3f
1:
    cmp x2, #4
    b.lo 2f
    ldr q0, [x0]
    ldr q1, [x1], #16
    add v0.4s, v0.4s, v1.4s
    str q0, [x0], #16
    sub x2, x2, #4
    cbnz x2, 1b
    ret
2:
    ldr w3, [x0]
    ldr w4, [x1], #4
    add w3, w3, w4
    str w3, [x0], #4
    subs x2, x2, #1
    b.ne 2b
3:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif

#endif
