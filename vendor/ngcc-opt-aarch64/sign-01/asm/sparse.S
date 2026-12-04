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
