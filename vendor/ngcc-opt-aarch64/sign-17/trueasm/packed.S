#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
/* (answer, shifted_table, N, mask, complement).
 * Keep whole-word modular additions, including carries between packed slots. */
.p2align 4
.globl SYM(pqf_ops_add32)
SYM(pqf_ops_add32):
    dup v2.4s, w3
    cbnz w4, Lnegative32
Lpositive32:
    ldr q0, [x0]
    ldr q1, [x1], #16
    add v0.4s, v0.4s, v1.4s
    str q0, [x0], #16
    subs x2, x2, #4
    b.ne Lpositive32
    ret
Lnegative32:
    ldr q0, [x0]
    ldr q1, [x1], #16
    sub v1.4s, v2.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    str q0, [x0], #16
    subs x2, x2, #4
    b.ne Lnegative32
    ret

.p2align 4
.globl SYM(pqf_ops_add64)
SYM(pqf_ops_add64):
    dup v2.2d, x3
    cbnz w4, Lnegative64
Lpositive64:
    ldr q0, [x0]
    ldr q1, [x1], #16
    add v0.2d, v0.2d, v1.2d
    str q0, [x0], #16
    subs x2, x2, #2
    b.ne Lpositive64
    ret
Lnegative64:
    ldr q0, [x0]
    ldr q1, [x1], #16
    sub v1.2d, v2.2d, v1.2d
    add v0.2d, v0.2d, v1.2d
    str q0, [x0], #16
    subs x2, x2, #2
    b.ne Lnegative64
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
