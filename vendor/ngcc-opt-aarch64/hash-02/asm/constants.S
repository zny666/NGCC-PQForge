#ifdef __APPLE__
#define FN _pqf_axis_constants
#else
#define FN pqf_axis_constants
#endif
.text
.p2align 4
.globl FN
FN:
add x1, x1, x2, lsl #3
mov x4, #1536
udiv x5, x1, x4
msub x1, x5, x4, x1
lsr x2, x1, #6
and x1, x1, #63
movz x6, #170
movk x6, #170, lsl #16
movk x6, #170, lsl #32
movk x6, #170, lsl #48
movz x7, #52428
movk x7, #0, lsl #16
movk x7, #52428, lsl #32
movk x7, #0, lsl #48
movz x8, #61680
movk x8, #61680, lsl #16
movk x8, #0, lsl #32
movk x8, #0, lsl #48
ldr x4, [x0, x2, lsl #3]
add x5, x2, #1
cmp x5, #24
csel x5, xzr, x5, eq
ldr x10, [x0, x5, lsl #3]
lsrv x4, x4, x1
neg x11, x1
lslv x10, x10, x11
cmp x1, #0
csel x10, xzr, x10, eq
orr x4, x4, x10
mov x2, x5
eor x5, x4, x4, lsr #7
and x5, x5, x6
eor x4, x4, x5
eor x4, x4, x5, lsl #7
eor x5, x4, x4, lsr #14
and x5, x5, x7
eor x4, x4, x5
eor x4, x4, x5, lsl #14
eor x5, x4, x4, lsr #28
and x5, x5, x8
eor x4, x4, x5
eor x4, x4, x5, lsl #28
ins v0.d[0], x4
ldr x4, [x0, x2, lsl #3]
add x5, x2, #1
cmp x5, #24
csel x5, xzr, x5, eq
ldr x10, [x0, x5, lsl #3]
lsrv x4, x4, x1
neg x11, x1
lslv x10, x10, x11
cmp x1, #0
csel x10, xzr, x10, eq
orr x4, x4, x10
mov x2, x5
eor x5, x4, x4, lsr #7
and x5, x5, x6
eor x4, x4, x5
eor x4, x4, x5, lsl #7
eor x5, x4, x4, lsr #14
and x5, x5, x7
eor x4, x4, x5
eor x4, x4, x5, lsl #14
eor x5, x4, x4, lsr #28
and x5, x5, x8
eor x4, x4, x5
eor x4, x4, x5, lsl #28
ins v0.d[1], x4
ldr x4, [x0, x2, lsl #3]
add x5, x2, #1
cmp x5, #24
csel x5, xzr, x5, eq
ldr x10, [x0, x5, lsl #3]
lsrv x4, x4, x1
neg x11, x1
lslv x10, x10, x11
cmp x1, #0
csel x10, xzr, x10, eq
orr x4, x4, x10
mov x2, x5
eor x5, x4, x4, lsr #7
and x5, x5, x6
eor x4, x4, x5
eor x4, x4, x5, lsl #7
eor x5, x4, x4, lsr #14
and x5, x5, x7
eor x4, x4, x5
eor x4, x4, x5, lsl #14
eor x5, x4, x4, lsr #28
and x5, x5, x8
eor x4, x4, x5
eor x4, x4, x5, lsl #28
ins v1.d[0], x4
ldr x4, [x0, x2, lsl #3]
add x5, x2, #1
cmp x5, #24
csel x5, xzr, x5, eq
ldr x10, [x0, x5, lsl #3]
lsrv x4, x4, x1
neg x11, x1
lslv x10, x10, x11
cmp x1, #0
csel x10, xzr, x10, eq
orr x4, x4, x10
mov x2, x5
eor x5, x4, x4, lsr #7
and x5, x5, x6
eor x4, x4, x5
eor x4, x4, x5, lsl #7
eor x5, x4, x4, lsr #14
and x5, x5, x7
eor x4, x4, x5
eor x4, x4, x5, lsl #14
eor x5, x4, x4, lsr #28
and x5, x5, x8
eor x4, x4, x5
eor x4, x4, x5, lsl #28
ins v1.d[1], x4
adr x4, Laxis_transpose
ldp q4, q5, [x4]
tbl v2.16b, {v0.16b, v1.16b}, v4.16b
tbl v3.16b, {v0.16b, v1.16b}, v5.16b
stp q2, q3, [x3]
ret
.p2align 4
Laxis_transpose:
.byte 0, 8, 16, 24, 1, 9, 17, 25, 2, 10, 18, 26, 3, 11, 19, 27
.byte 4, 12, 20, 28, 5, 13, 21, 29, 6, 14, 22, 30, 7, 15, 23, 31
