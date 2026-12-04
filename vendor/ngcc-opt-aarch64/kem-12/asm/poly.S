#if defined(__APPLE__)
#define SYM(x) _##x
#else
#define SYM(x) x
#endif

.text
.p2align 4
/* d += a * b, low 64 bits. x0=d, x1=b, x2=a, x3=count. */
.globl SYM(pqf_ctl_row_i64)
SYM(pqf_ctl_row_i64):
    cmp x3, #4
    b.lo 2f
1:
    ldp x4, x5, [x1]
    ldp x6, x7, [x1, #16]
    ldp x9, x10, [x0]
    ldp x11, x12, [x0, #16]
    madd x9, x4, x2, x9
    madd x10, x5, x2, x10
    madd x11, x6, x2, x11
    madd x12, x7, x2, x12
    stp x9, x10, [x0]
    stp x11, x12, [x0, #16]
    add x1, x1, #32
    add x0, x0, #32
    sub x3, x3, #4
    cmp x3, #4
    b.hs 1b
2:
    cbz x3, 4f
3:
    ldr x4, [x1], #8
    ldr x5, [x0]
    madd x5, x4, x2, x5
    str x5, [x0], #8
    subs x3, x3, #1
    b.ne 3b
4:
    ret

.p2align 4
/* Signed 32x32 -> 64, no saturating arithmetic or narrowing. */
.globl SYM(pqf_ctl_row_i32)
SYM(pqf_ctl_row_i32):
    dup v0.4s, w2
    cmp x3, #8
    b.lo 2f
1:
    ldp q1, q2, [x1], #32
    ldp q3, q4, [x0]
    ldp q5, q6, [x0, #32]
    smlal v3.2d, v1.2s, v0.2s
    smlal2 v4.2d, v1.4s, v0.4s
    smlal v5.2d, v2.2s, v0.2s
    smlal2 v6.2d, v2.4s, v0.4s
    stp q3, q4, [x0]
    stp q5, q6, [x0, #32]
    add x0, x0, #64
    sub x3, x3, #8
    cmp x3, #8
    b.hs 1b
2:
    cmp x3, #4
    b.lo 5f
    ldr q1, [x1], #16
    ldp q3, q4, [x0]
    smlal v3.2d, v1.2s, v0.2s
    smlal2 v4.2d, v1.4s, v0.4s
    stp q3, q4, [x0]
    add x0, x0, #32
    sub x3, x3, #4
5:
    cbz x3, 4f
    sxtw x2, w2
3:
    ldrsw x4, [x1], #4
    ldr x5, [x0]
    madd x5, x4, x2, x5
    str x5, [x0], #8
    subs x3, x3, #1
    b.ne 3b
4:
    ret

.p2align 4
/* (a * (1+...+x^(n-1))) mod (x^n+1), also supports d==a. */
.globl SYM(pqf_ctl_mul_ones_i64)
SYM(pqf_ctl_mul_ones_i64):
    cbz x2, 4f
    mov x3, xzr
    mov x4, x1
    mov x5, x2
1:
    ldr x6, [x4], #8
    add x3, x3, x6
    subs x5, x5, #1
    b.ne 1b
    neg x3, x3
2:
    ldr x6, [x1], #8
    add x3, x3, x6, lsl #1
    str x3, [x0], #8
    subs x2, x2, #1
    b.ne 2b
4:
    ret

#if !defined(__APPLE__)
.section .note.GNU-stack,"",%progbits
#endif
