#ifdef __APPLE__
#define CNAME(x) _##x
#else
#define CNAME(x) x
#endif
.text
.p2align 4
/* Fixed registered polynomial lengths: multiples of eight halfwords. */
.globl CNAME(pqf_aigis_add)
CNAME(pqf_aigis_add):
    cbz x3, 2f
1:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    add v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    subs x3, x3, #8
    b.ne 1b
2:
    ret
.p2align 4
.globl CNAME(pqf_aigis_sub)
CNAME(pqf_aigis_sub):
    cbz x3, 2f
1:
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    sub v0.8h, v0.8h, v1.8h
    str q0, [x0], #16
    subs x3, x3, #8
    b.ne 1b
2:
    ret
.p2align 4
.globl CNAME(pqf_aigis_tomont)
CNAME(pqf_aigis_tomont):
    cbz x1, 2f
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #1353
    dup v26.4s, w9
1:
    ldr d0, [x0]
    sxtl v0.4s, v0.4h
    mul v0.4s, v0.4s, v26.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    str d0, [x0], #8
    subs x1, x1, #4
    b.ne 1b
2:
    ret
