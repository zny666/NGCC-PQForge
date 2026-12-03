#ifdef __APPLE__
#define FN _pqf_afs_nonlinear
#else
#define FN pqf_afs_nonlinear
#endif
.text
.p2align 4
.globl FN
FN:
mov x2, #6
Lafs_nonlinear:
ld2 {v0.4s, v1.4s}, [x0]
ldr q2, [x1], #16
ushr v3.4s, v0.4s, #17
sli v3.4s, v0.4s, #15
add v1.4s, v1.4s, v3.4s
eor v1.16b, v1.16b, v2.16b
ushr v3.4s, v1.4s, #24
sli v3.4s, v1.4s, #8
add v0.4s, v0.4s, v3.4s
eor v0.16b, v0.16b, v2.16b
ushr v3.4s, v0.4s, #1
sli v3.4s, v0.4s, #31
eor v1.16b, v1.16b, v3.16b
ushr v3.4s, v1.4s, #1
sli v3.4s, v1.4s, #31
eor v0.16b, v0.16b, v3.16b
ushr v3.4s, v0.4s, #16
sli v3.4s, v0.4s, #16
eor v1.16b, v1.16b, v3.16b
ushr v3.4s, v1.4s, #31
sli v3.4s, v1.4s, #1
eor v0.16b, v0.16b, v3.16b
ushr v3.4s, v0.4s, #24
sli v3.4s, v0.4s, #8
add v1.4s, v1.4s, v3.4s
eor v1.16b, v1.16b, v2.16b
mov v3.16b, v1.16b
add v0.4s, v0.4s, v3.4s
eor v0.16b, v0.16b, v2.16b
st2 {v0.4s, v1.4s}, [x0], #32
subs x2, x2, #1
b.ne Lafs_nonlinear
ldr x4, [x0]
ldr w1, [x1]
lsr x2, x4, #32
ror w3, w4, #17
add w2, w2, w3
eor w2, w2, w1
ror w3, w2, #24
add w4, w4, w3
eor w4, w4, w1
eor w2, w2, w4, ror #1
eor w4, w4, w2, ror #1
eor w2, w2, w4, ror #16
eor w4, w4, w2, ror #31
ror w3, w4, #24
add w2, w2, w3
eor w2, w2, w1
add w4, w4, w2
eor w4, w4, w1
orr x4, x4, x2, lsl #32
str x4, [x0]
ret
