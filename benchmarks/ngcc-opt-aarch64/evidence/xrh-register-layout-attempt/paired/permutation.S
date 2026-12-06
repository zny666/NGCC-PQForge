#ifdef __APPLE__
#define F _pqf_xrh_screen
#else
#define F pqf_xrh_screen
#endif
.text
.p2align 4
.globl F
F:
cmp w0, w1
b.ge 9f
ldr d0, [x2, #0]
ldr x6, [x2, #80]
ins v0.d[1], x6
ldr d1, [x2, #8]
ldr x6, [x2, #88]
ins v1.d[1], x6
ldr d2, [x2, #16]
ldr x6, [x2, #96]
ins v2.d[1], x6
ldr d3, [x2, #24]
ldr x6, [x2, #104]
ins v3.d[1], x6
ldr d4, [x2, #32]
ldr x6, [x2, #112]
ins v4.d[1], x6
ldr d16, [x2, #40]
ldr x6, [x2, #120]
ins v16.d[1], x6
ldr d17, [x2, #48]
ldr x6, [x2, #128]
ins v17.d[1], x6
ldr d18, [x2, #56]
ldr x6, [x2, #136]
ins v18.d[1], x6
ldr d19, [x2, #64]
ldr x6, [x2, #144]
ins v19.d[1], x6
ldr d20, [x2, #72]
ldr x6, [x2, #152]
ins v20.d[1], x6
mov w4, #3
udiv w5, w0, w4
msub w5, w5, w4, w0
add x3, x3, x0, lsl #3
b 4f
4:
cmp w5, #1
b.eq 2f
cmp w5, #2
b.eq 3f
1:
eor v5.16b, v0.16b, v1.16b
mvn v5.16b, v5.16b
eor v6.16b, v2.16b, v4.16b
orr v7.16b, v0.16b, v2.16b
eor v21.16b, v3.16b, v5.16b
and v22.16b, v1.16b, v4.16b
eor v22.16b, v22.16b, v6.16b
eor v23.16b, v0.16b, v4.16b
and v24.16b, v3.16b, v6.16b
and v25.16b, v2.16b, v21.16b
eor v26.16b, v3.16b, v22.16b
eor3 v27.16b, v1.16b, v7.16b, v24.16b
eor v28.16b, v26.16b, v25.16b
orr v29.16b, v23.16b, v21.16b
eor3 v29.16b, v2.16b, v24.16b, v29.16b
and v22.16b, v0.16b, v4.16b
eor v7.16b, v7.16b, v22.16b
orr v22.16b, v1.16b, v26.16b
eor v7.16b, v7.16b, v22.16b
and v23.16b, v23.16b, v5.16b
and v6.16b, v4.16b, v6.16b
eor3 v5.16b, v23.16b, v6.16b, v25.16b
eor v0.16b, v16.16b, v17.16b
mvn v0.16b, v0.16b
eor v1.16b, v18.16b, v20.16b
orr v2.16b, v16.16b, v18.16b
eor v3.16b, v19.16b, v0.16b
and v4.16b, v17.16b, v20.16b
eor v4.16b, v4.16b, v1.16b
eor v6.16b, v16.16b, v20.16b
and v21.16b, v19.16b, v1.16b
and v22.16b, v18.16b, v3.16b
eor v23.16b, v19.16b, v4.16b
eor3 v24.16b, v17.16b, v2.16b, v21.16b
eor v25.16b, v23.16b, v22.16b
orr v26.16b, v6.16b, v3.16b
eor3 v26.16b, v18.16b, v21.16b, v26.16b
and v4.16b, v16.16b, v20.16b
eor v2.16b, v2.16b, v4.16b
orr v4.16b, v17.16b, v23.16b
eor v2.16b, v2.16b, v4.16b
and v6.16b, v6.16b, v0.16b
and v1.16b, v20.16b, v1.16b
eor3 v0.16b, v6.16b, v1.16b, v22.16b
eor v5.16b, v5.16b, v0.16b
eor v7.16b, v7.16b, v2.16b
eor v29.16b, v29.16b, v26.16b
eor v27.16b, v27.16b, v24.16b
eor v28.16b, v28.16b, v25.16b
ext v1.16b, v5.16b, v5.16b, #8
ins v1.d[1], v28.d[0]
ext v3.16b, v7.16b, v7.16b, #8
ins v3.d[1], v5.d[0]
ext v4.16b, v29.16b, v29.16b, #8
ins v4.d[1], v7.d[0]
ext v6.16b, v27.16b, v27.16b, #8
ins v6.d[1], v29.d[0]
ext v16.16b, v28.16b, v28.16b, #8
ins v16.d[1], v27.d[0]
eor v17.16b, v7.16b, v28.16b
ins v4.d[1], v17.d[0]
eor v0.16b, v0.16b, v1.16b
eor v2.16b, v2.16b, v3.16b
eor v26.16b, v26.16b, v4.16b
eor v24.16b, v24.16b, v6.16b
eor v25.16b, v25.16b, v16.16b
mov v1.16b, v0.16b
ins v1.d[0], v25.d[0]
mov v3.16b, v2.16b
ins v3.d[0], v0.d[0]
mov v4.16b, v26.16b
ins v4.d[0], v2.d[0]
mov v6.16b, v24.16b
ins v6.d[0], v26.d[0]
mov v16.16b, v25.16b
ins v16.d[0], v24.d[0]
eor v17.16b, v2.16b, v25.16b
ins v4.d[0], v17.d[0]
mov v0.16b, v1.16b
ins v0.d[1], v16.d[1]
mov v2.16b, v3.16b
ins v2.d[1], v1.d[1]
mov v17.16b, v4.16b
ins v17.d[1], v3.d[1]
mov v18.16b, v6.16b
ins v18.d[1], v4.d[1]
mov v19.16b, v16.16b
ins v19.d[1], v6.d[1]
eor v20.16b, v3.16b, v16.16b
ins v17.d[1], v20.d[1]
eor v5.16b, v5.16b, v0.16b
eor v7.16b, v7.16b, v2.16b
eor v29.16b, v29.16b, v17.16b
eor v27.16b, v27.16b, v18.16b
eor v28.16b, v28.16b, v19.16b
ext v20.16b, v5.16b, v5.16b, #8
eor v1.16b, v1.16b, v20.16b
ext v20.16b, v7.16b, v7.16b, #8
eor v3.16b, v3.16b, v20.16b
ext v20.16b, v29.16b, v29.16b, #8
eor v4.16b, v4.16b, v20.16b
ext v20.16b, v27.16b, v27.16b, #8
eor v6.16b, v6.16b, v20.16b
ext v20.16b, v28.16b, v28.16b, #8
eor v16.16b, v16.16b, v20.16b
eor v0.16b, v5.16b, v7.16b
mvn v0.16b, v0.16b
eor v2.16b, v29.16b, v28.16b
orr v17.16b, v5.16b, v29.16b
eor v18.16b, v27.16b, v0.16b
and v19.16b, v7.16b, v28.16b
eor v19.16b, v19.16b, v2.16b
eor v20.16b, v5.16b, v28.16b
and v21.16b, v27.16b, v2.16b
and v22.16b, v29.16b, v18.16b
eor v23.16b, v27.16b, v19.16b
eor3 v24.16b, v7.16b, v17.16b, v21.16b
eor v25.16b, v23.16b, v22.16b
orr v26.16b, v20.16b, v18.16b
eor3 v26.16b, v29.16b, v21.16b, v26.16b
and v19.16b, v5.16b, v28.16b
eor v17.16b, v17.16b, v19.16b
orr v19.16b, v7.16b, v23.16b
eor v17.16b, v17.16b, v19.16b
and v20.16b, v20.16b, v0.16b
and v2.16b, v28.16b, v2.16b
eor3 v0.16b, v20.16b, v2.16b, v22.16b
eor v2.16b, v1.16b, v3.16b
mvn v2.16b, v2.16b
eor v5.16b, v4.16b, v16.16b
orr v7.16b, v1.16b, v4.16b
eor v18.16b, v6.16b, v2.16b
and v19.16b, v3.16b, v16.16b
eor v19.16b, v19.16b, v5.16b
eor v20.16b, v1.16b, v16.16b
and v21.16b, v6.16b, v5.16b
and v22.16b, v4.16b, v18.16b
eor v23.16b, v6.16b, v19.16b
eor3 v27.16b, v3.16b, v7.16b, v21.16b
eor v28.16b, v23.16b, v22.16b
orr v29.16b, v20.16b, v18.16b
eor3 v29.16b, v4.16b, v21.16b, v29.16b
and v19.16b, v1.16b, v16.16b
eor v7.16b, v7.16b, v19.16b
orr v19.16b, v3.16b, v23.16b
eor v7.16b, v7.16b, v19.16b
and v20.16b, v20.16b, v2.16b
and v5.16b, v16.16b, v5.16b
eor3 v2.16b, v20.16b, v5.16b, v22.16b
mov x6, #0
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #2
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v1.2d, x6
ins v1.d[1], x7
mov x6, #65532
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65534
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v3.2d, x6
ins v3.d[1], x7
mov x6, #65535
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #52428
movk x7, #52428, lsl #16
movk x7, #52428, lsl #32
movk x7, #52428, lsl #48
dup v4.2d, x6
ins v4.d[1], x7
ushl v5.2d, v0.2d, v1.2d
ushl v6.2d, v0.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v0.16b, v5.16b, v6.16b
ushl v5.2d, v17.2d, v1.2d
ushl v6.2d, v17.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v17.16b, v5.16b, v6.16b
ushl v5.2d, v26.2d, v1.2d
ushl v6.2d, v26.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v26.16b, v5.16b, v6.16b
ushl v5.2d, v24.2d, v1.2d
ushl v6.2d, v24.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v24.16b, v5.16b, v6.16b
ushl v5.2d, v25.2d, v1.2d
ushl v6.2d, v25.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v25.16b, v5.16b, v6.16b
mov x6, #1
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #3
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v1.2d, x6
ins v1.d[1], x7
mov x6, #65533
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65535
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v3.2d, x6
ins v3.d[1], x7
mov x6, #61166
movk x6, #61166, lsl #16
movk x6, #61166, lsl #32
movk x6, #61166, lsl #48
mov x7, #34952
movk x7, #34952, lsl #16
movk x7, #34952, lsl #32
movk x7, #34952, lsl #48
dup v4.2d, x6
ins v4.d[1], x7
ushl v5.2d, v2.2d, v1.2d
ushl v6.2d, v2.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v2.16b, v5.16b, v6.16b
ushl v5.2d, v7.2d, v1.2d
ushl v6.2d, v7.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v7.16b, v5.16b, v6.16b
ushl v5.2d, v29.2d, v1.2d
ushl v6.2d, v29.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v29.16b, v5.16b, v6.16b
ushl v5.2d, v27.2d, v1.2d
ushl v6.2d, v27.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v27.16b, v5.16b, v6.16b
ushl v5.2d, v28.2d, v1.2d
ushl v6.2d, v28.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v28.16b, v5.16b, v6.16b
eor v0.16b, v0.16b, v2.16b
eor v17.16b, v17.16b, v7.16b
eor v26.16b, v26.16b, v29.16b
eor v24.16b, v24.16b, v27.16b
eor v25.16b, v25.16b, v28.16b
ext v1.16b, v0.16b, v0.16b, #8
ins v1.d[1], v25.d[0]
ext v3.16b, v17.16b, v17.16b, #8
ins v3.d[1], v0.d[0]
ext v4.16b, v26.16b, v26.16b, #8
ins v4.d[1], v17.d[0]
ext v5.16b, v24.16b, v24.16b, #8
ins v5.d[1], v26.d[0]
ext v6.16b, v25.16b, v25.16b, #8
ins v6.d[1], v24.d[0]
eor v16.16b, v17.16b, v25.16b
ins v4.d[1], v16.d[0]
eor v2.16b, v2.16b, v1.16b
eor v7.16b, v7.16b, v3.16b
eor v29.16b, v29.16b, v4.16b
eor v27.16b, v27.16b, v5.16b
eor v28.16b, v28.16b, v6.16b
mov v1.16b, v2.16b
ins v1.d[0], v28.d[0]
mov v3.16b, v7.16b
ins v3.d[0], v2.d[0]
mov v4.16b, v29.16b
ins v4.d[0], v7.d[0]
mov v5.16b, v27.16b
ins v5.d[0], v29.d[0]
mov v6.16b, v28.16b
ins v6.d[0], v27.d[0]
eor v16.16b, v7.16b, v28.16b
ins v4.d[0], v16.d[0]
mov v2.16b, v1.16b
ins v2.d[1], v6.d[1]
mov v7.16b, v3.16b
ins v7.d[1], v1.d[1]
mov v16.16b, v4.16b
ins v16.d[1], v3.d[1]
mov v18.16b, v5.16b
ins v18.d[1], v4.d[1]
mov v19.16b, v6.16b
ins v19.d[1], v5.d[1]
eor v20.16b, v3.16b, v6.16b
ins v16.d[1], v20.d[1]
eor v0.16b, v0.16b, v2.16b
eor v17.16b, v17.16b, v7.16b
eor v26.16b, v26.16b, v16.16b
eor v24.16b, v24.16b, v18.16b
eor v25.16b, v25.16b, v19.16b
ext v20.16b, v0.16b, v0.16b, #8
eor v1.16b, v1.16b, v20.16b
ext v20.16b, v17.16b, v17.16b, #8
eor v3.16b, v3.16b, v20.16b
ext v20.16b, v26.16b, v26.16b, #8
eor v4.16b, v4.16b, v20.16b
ext v20.16b, v24.16b, v24.16b, #8
eor v5.16b, v5.16b, v20.16b
ext v20.16b, v25.16b, v25.16b, #8
eor v6.16b, v6.16b, v20.16b
mov x6, #0
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #2
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v2.2d, x6
ins v2.d[1], x7
mov x6, #65532
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65534
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v7.2d, x6
ins v7.d[1], x7
mov x6, #65535
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #52428
movk x7, #52428, lsl #16
movk x7, #52428, lsl #32
movk x7, #52428, lsl #48
dup v16.2d, x6
ins v16.d[1], x7
ushl v18.2d, v0.2d, v2.2d
ushl v19.2d, v0.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v0.16b, v18.16b, v19.16b
ushl v18.2d, v17.2d, v2.2d
ushl v19.2d, v17.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v17.16b, v18.16b, v19.16b
ushl v18.2d, v26.2d, v2.2d
ushl v19.2d, v26.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v26.16b, v18.16b, v19.16b
ushl v18.2d, v24.2d, v2.2d
ushl v19.2d, v24.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v24.16b, v18.16b, v19.16b
ushl v18.2d, v25.2d, v2.2d
ushl v19.2d, v25.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v25.16b, v18.16b, v19.16b
mov x6, #3
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #1
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v2.2d, x6
ins v2.d[1], x7
mov x6, #65535
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65533
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v7.2d, x6
ins v7.d[1], x7
mov x6, #34952
movk x6, #34952, lsl #16
movk x6, #34952, lsl #32
movk x6, #34952, lsl #48
mov x7, #61166
movk x7, #61166, lsl #16
movk x7, #61166, lsl #32
movk x7, #61166, lsl #48
dup v16.2d, x6
ins v16.d[1], x7
ushl v18.2d, v1.2d, v2.2d
ushl v19.2d, v1.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v1.16b, v18.16b, v19.16b
ushl v18.2d, v3.2d, v2.2d
ushl v19.2d, v3.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v3.16b, v18.16b, v19.16b
ushl v18.2d, v4.2d, v2.2d
ushl v19.2d, v4.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v4.16b, v18.16b, v19.16b
ushl v18.2d, v5.2d, v2.2d
ushl v19.2d, v5.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v5.16b, v18.16b, v19.16b
ushl v18.2d, v6.2d, v2.2d
ushl v19.2d, v6.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v6.16b, v18.16b, v19.16b
ldr x6, [x3], #8
movi v2.2d, #0
ins v2.d[0], x6
eor v0.16b, v0.16b, v2.16b
mov v2.16b, v26.16b
mov v16.16b, v1.16b
mov v1.16b, v17.16b
mov v17.16b, v3.16b
mov v3.16b, v24.16b
mov v18.16b, v4.16b
mov v4.16b, v25.16b
mov v19.16b, v5.16b
mov v20.16b, v6.16b
add w0, w0, #1
cmp w0, w1
b.ge 8f
b 2f
2:
eor v5.16b, v0.16b, v1.16b
mvn v5.16b, v5.16b
eor v6.16b, v2.16b, v4.16b
orr v7.16b, v0.16b, v2.16b
eor v21.16b, v3.16b, v5.16b
and v22.16b, v1.16b, v4.16b
eor v22.16b, v22.16b, v6.16b
eor v23.16b, v0.16b, v4.16b
and v24.16b, v3.16b, v6.16b
and v25.16b, v2.16b, v21.16b
eor v26.16b, v3.16b, v22.16b
eor3 v27.16b, v1.16b, v7.16b, v24.16b
eor v28.16b, v26.16b, v25.16b
orr v29.16b, v23.16b, v21.16b
eor3 v29.16b, v2.16b, v24.16b, v29.16b
and v22.16b, v0.16b, v4.16b
eor v7.16b, v7.16b, v22.16b
orr v22.16b, v1.16b, v26.16b
eor v7.16b, v7.16b, v22.16b
and v23.16b, v23.16b, v5.16b
and v6.16b, v4.16b, v6.16b
eor3 v5.16b, v23.16b, v6.16b, v25.16b
eor v0.16b, v16.16b, v17.16b
mvn v0.16b, v0.16b
eor v1.16b, v18.16b, v20.16b
orr v2.16b, v16.16b, v18.16b
eor v3.16b, v19.16b, v0.16b
and v4.16b, v17.16b, v20.16b
eor v4.16b, v4.16b, v1.16b
eor v6.16b, v16.16b, v20.16b
and v21.16b, v19.16b, v1.16b
and v22.16b, v18.16b, v3.16b
eor v23.16b, v19.16b, v4.16b
eor3 v24.16b, v17.16b, v2.16b, v21.16b
eor v25.16b, v23.16b, v22.16b
orr v26.16b, v6.16b, v3.16b
eor3 v26.16b, v18.16b, v21.16b, v26.16b
and v4.16b, v16.16b, v20.16b
eor v2.16b, v2.16b, v4.16b
orr v4.16b, v17.16b, v23.16b
eor v2.16b, v2.16b, v4.16b
and v6.16b, v6.16b, v0.16b
and v1.16b, v20.16b, v1.16b
eor3 v0.16b, v6.16b, v1.16b, v22.16b
eor v5.16b, v5.16b, v0.16b
eor v7.16b, v7.16b, v2.16b
eor v29.16b, v29.16b, v26.16b
eor v27.16b, v27.16b, v24.16b
eor v28.16b, v28.16b, v25.16b
ext v1.16b, v5.16b, v5.16b, #8
ins v1.d[1], v28.d[0]
ext v3.16b, v7.16b, v7.16b, #8
ins v3.d[1], v5.d[0]
ext v4.16b, v29.16b, v29.16b, #8
ins v4.d[1], v7.d[0]
ext v6.16b, v27.16b, v27.16b, #8
ins v6.d[1], v29.d[0]
ext v16.16b, v28.16b, v28.16b, #8
ins v16.d[1], v27.d[0]
eor v17.16b, v7.16b, v28.16b
ins v4.d[1], v17.d[0]
eor v0.16b, v0.16b, v1.16b
eor v2.16b, v2.16b, v3.16b
eor v26.16b, v26.16b, v4.16b
eor v24.16b, v24.16b, v6.16b
eor v25.16b, v25.16b, v16.16b
mov v1.16b, v0.16b
ins v1.d[0], v25.d[0]
mov v3.16b, v2.16b
ins v3.d[0], v0.d[0]
mov v4.16b, v26.16b
ins v4.d[0], v2.d[0]
mov v6.16b, v24.16b
ins v6.d[0], v26.d[0]
mov v16.16b, v25.16b
ins v16.d[0], v24.d[0]
eor v17.16b, v2.16b, v25.16b
ins v4.d[0], v17.d[0]
mov v0.16b, v1.16b
ins v0.d[1], v16.d[1]
mov v2.16b, v3.16b
ins v2.d[1], v1.d[1]
mov v17.16b, v4.16b
ins v17.d[1], v3.d[1]
mov v18.16b, v6.16b
ins v18.d[1], v4.d[1]
mov v19.16b, v16.16b
ins v19.d[1], v6.d[1]
eor v20.16b, v3.16b, v16.16b
ins v17.d[1], v20.d[1]
eor v5.16b, v5.16b, v0.16b
eor v7.16b, v7.16b, v2.16b
eor v29.16b, v29.16b, v17.16b
eor v27.16b, v27.16b, v18.16b
eor v28.16b, v28.16b, v19.16b
ext v20.16b, v5.16b, v5.16b, #8
eor v1.16b, v1.16b, v20.16b
ext v20.16b, v7.16b, v7.16b, #8
eor v3.16b, v3.16b, v20.16b
ext v20.16b, v29.16b, v29.16b, #8
eor v4.16b, v4.16b, v20.16b
ext v20.16b, v27.16b, v27.16b, #8
eor v6.16b, v6.16b, v20.16b
ext v20.16b, v28.16b, v28.16b, #8
eor v16.16b, v16.16b, v20.16b
eor v0.16b, v5.16b, v7.16b
mvn v0.16b, v0.16b
eor v2.16b, v29.16b, v28.16b
orr v17.16b, v5.16b, v29.16b
eor v18.16b, v27.16b, v0.16b
and v19.16b, v7.16b, v28.16b
eor v19.16b, v19.16b, v2.16b
eor v20.16b, v5.16b, v28.16b
and v21.16b, v27.16b, v2.16b
and v22.16b, v29.16b, v18.16b
eor v23.16b, v27.16b, v19.16b
eor3 v24.16b, v7.16b, v17.16b, v21.16b
eor v25.16b, v23.16b, v22.16b
orr v26.16b, v20.16b, v18.16b
eor3 v26.16b, v29.16b, v21.16b, v26.16b
and v19.16b, v5.16b, v28.16b
eor v17.16b, v17.16b, v19.16b
orr v19.16b, v7.16b, v23.16b
eor v17.16b, v17.16b, v19.16b
and v20.16b, v20.16b, v0.16b
and v2.16b, v28.16b, v2.16b
eor3 v0.16b, v20.16b, v2.16b, v22.16b
eor v2.16b, v1.16b, v3.16b
mvn v2.16b, v2.16b
eor v5.16b, v4.16b, v16.16b
orr v7.16b, v1.16b, v4.16b
eor v18.16b, v6.16b, v2.16b
and v19.16b, v3.16b, v16.16b
eor v19.16b, v19.16b, v5.16b
eor v20.16b, v1.16b, v16.16b
and v21.16b, v6.16b, v5.16b
and v22.16b, v4.16b, v18.16b
eor v23.16b, v6.16b, v19.16b
eor3 v27.16b, v3.16b, v7.16b, v21.16b
eor v28.16b, v23.16b, v22.16b
orr v29.16b, v20.16b, v18.16b
eor3 v29.16b, v4.16b, v21.16b, v29.16b
and v19.16b, v1.16b, v16.16b
eor v7.16b, v7.16b, v19.16b
orr v19.16b, v3.16b, v23.16b
eor v7.16b, v7.16b, v19.16b
and v20.16b, v20.16b, v2.16b
and v5.16b, v16.16b, v5.16b
eor3 v2.16b, v20.16b, v5.16b, v22.16b
mov x6, #0
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #8
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v1.2d, x6
ins v1.d[1], x7
mov x6, #65520
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65528
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v3.2d, x6
ins v3.d[1], x7
mov x6, #65535
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65280
movk x7, #65280, lsl #16
movk x7, #65280, lsl #32
movk x7, #65280, lsl #48
dup v4.2d, x6
ins v4.d[1], x7
ushl v5.2d, v0.2d, v1.2d
ushl v6.2d, v0.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v0.16b, v5.16b, v6.16b
ushl v5.2d, v17.2d, v1.2d
ushl v6.2d, v17.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v17.16b, v5.16b, v6.16b
ushl v5.2d, v26.2d, v1.2d
ushl v6.2d, v26.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v26.16b, v5.16b, v6.16b
ushl v5.2d, v24.2d, v1.2d
ushl v6.2d, v24.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v24.16b, v5.16b, v6.16b
ushl v5.2d, v25.2d, v1.2d
ushl v6.2d, v25.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v25.16b, v5.16b, v6.16b
mov x6, #4
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #12
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v1.2d, x6
ins v1.d[1], x7
mov x6, #65524
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65532
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v3.2d, x6
ins v3.d[1], x7
mov x6, #65520
movk x6, #65520, lsl #16
movk x6, #65520, lsl #32
movk x6, #65520, lsl #48
mov x7, #61440
movk x7, #61440, lsl #16
movk x7, #61440, lsl #32
movk x7, #61440, lsl #48
dup v4.2d, x6
ins v4.d[1], x7
ushl v5.2d, v2.2d, v1.2d
ushl v6.2d, v2.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v2.16b, v5.16b, v6.16b
ushl v5.2d, v7.2d, v1.2d
ushl v6.2d, v7.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v7.16b, v5.16b, v6.16b
ushl v5.2d, v29.2d, v1.2d
ushl v6.2d, v29.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v29.16b, v5.16b, v6.16b
ushl v5.2d, v27.2d, v1.2d
ushl v6.2d, v27.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v27.16b, v5.16b, v6.16b
ushl v5.2d, v28.2d, v1.2d
ushl v6.2d, v28.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v28.16b, v5.16b, v6.16b
eor v0.16b, v0.16b, v2.16b
eor v17.16b, v17.16b, v7.16b
eor v26.16b, v26.16b, v29.16b
eor v24.16b, v24.16b, v27.16b
eor v25.16b, v25.16b, v28.16b
ext v1.16b, v0.16b, v0.16b, #8
ins v1.d[1], v25.d[0]
ext v3.16b, v17.16b, v17.16b, #8
ins v3.d[1], v0.d[0]
ext v4.16b, v26.16b, v26.16b, #8
ins v4.d[1], v17.d[0]
ext v5.16b, v24.16b, v24.16b, #8
ins v5.d[1], v26.d[0]
ext v6.16b, v25.16b, v25.16b, #8
ins v6.d[1], v24.d[0]
eor v16.16b, v17.16b, v25.16b
ins v4.d[1], v16.d[0]
eor v2.16b, v2.16b, v1.16b
eor v7.16b, v7.16b, v3.16b
eor v29.16b, v29.16b, v4.16b
eor v27.16b, v27.16b, v5.16b
eor v28.16b, v28.16b, v6.16b
mov v1.16b, v2.16b
ins v1.d[0], v28.d[0]
mov v3.16b, v7.16b
ins v3.d[0], v2.d[0]
mov v4.16b, v29.16b
ins v4.d[0], v7.d[0]
mov v5.16b, v27.16b
ins v5.d[0], v29.d[0]
mov v6.16b, v28.16b
ins v6.d[0], v27.d[0]
eor v16.16b, v7.16b, v28.16b
ins v4.d[0], v16.d[0]
mov v2.16b, v1.16b
ins v2.d[1], v6.d[1]
mov v7.16b, v3.16b
ins v7.d[1], v1.d[1]
mov v16.16b, v4.16b
ins v16.d[1], v3.d[1]
mov v18.16b, v5.16b
ins v18.d[1], v4.d[1]
mov v19.16b, v6.16b
ins v19.d[1], v5.d[1]
eor v20.16b, v3.16b, v6.16b
ins v16.d[1], v20.d[1]
eor v0.16b, v0.16b, v2.16b
eor v17.16b, v17.16b, v7.16b
eor v26.16b, v26.16b, v16.16b
eor v24.16b, v24.16b, v18.16b
eor v25.16b, v25.16b, v19.16b
ext v20.16b, v0.16b, v0.16b, #8
eor v1.16b, v1.16b, v20.16b
ext v20.16b, v17.16b, v17.16b, #8
eor v3.16b, v3.16b, v20.16b
ext v20.16b, v26.16b, v26.16b, #8
eor v4.16b, v4.16b, v20.16b
ext v20.16b, v24.16b, v24.16b, #8
eor v5.16b, v5.16b, v20.16b
ext v20.16b, v25.16b, v25.16b, #8
eor v6.16b, v6.16b, v20.16b
mov x6, #0
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #8
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v2.2d, x6
ins v2.d[1], x7
mov x6, #65520
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65528
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v7.2d, x6
ins v7.d[1], x7
mov x6, #65535
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65280
movk x7, #65280, lsl #16
movk x7, #65280, lsl #32
movk x7, #65280, lsl #48
dup v16.2d, x6
ins v16.d[1], x7
ushl v18.2d, v0.2d, v2.2d
ushl v19.2d, v0.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v0.16b, v18.16b, v19.16b
ushl v18.2d, v17.2d, v2.2d
ushl v19.2d, v17.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v17.16b, v18.16b, v19.16b
ushl v18.2d, v26.2d, v2.2d
ushl v19.2d, v26.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v26.16b, v18.16b, v19.16b
ushl v18.2d, v24.2d, v2.2d
ushl v19.2d, v24.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v24.16b, v18.16b, v19.16b
ushl v18.2d, v25.2d, v2.2d
ushl v19.2d, v25.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v25.16b, v18.16b, v19.16b
mov x6, #12
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #4
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v2.2d, x6
ins v2.d[1], x7
mov x6, #65532
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65524
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v7.2d, x6
ins v7.d[1], x7
mov x6, #61440
movk x6, #61440, lsl #16
movk x6, #61440, lsl #32
movk x6, #61440, lsl #48
mov x7, #65520
movk x7, #65520, lsl #16
movk x7, #65520, lsl #32
movk x7, #65520, lsl #48
dup v16.2d, x6
ins v16.d[1], x7
ushl v18.2d, v1.2d, v2.2d
ushl v19.2d, v1.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v1.16b, v18.16b, v19.16b
ushl v18.2d, v3.2d, v2.2d
ushl v19.2d, v3.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v3.16b, v18.16b, v19.16b
ushl v18.2d, v4.2d, v2.2d
ushl v19.2d, v4.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v4.16b, v18.16b, v19.16b
ushl v18.2d, v5.2d, v2.2d
ushl v19.2d, v5.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v5.16b, v18.16b, v19.16b
ushl v18.2d, v6.2d, v2.2d
ushl v19.2d, v6.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v6.16b, v18.16b, v19.16b
ldr x6, [x3], #8
movi v2.2d, #0
ins v2.d[0], x6
eor v0.16b, v0.16b, v2.16b
mov v2.16b, v26.16b
mov v16.16b, v1.16b
mov v1.16b, v17.16b
mov v17.16b, v3.16b
mov v3.16b, v24.16b
mov v18.16b, v4.16b
mov v4.16b, v25.16b
mov v19.16b, v5.16b
mov v20.16b, v6.16b
add w0, w0, #1
cmp w0, w1
b.ge 8f
b 3f
3:
eor v5.16b, v0.16b, v1.16b
mvn v5.16b, v5.16b
eor v6.16b, v2.16b, v4.16b
orr v7.16b, v0.16b, v2.16b
eor v21.16b, v3.16b, v5.16b
and v22.16b, v1.16b, v4.16b
eor v22.16b, v22.16b, v6.16b
eor v23.16b, v0.16b, v4.16b
and v24.16b, v3.16b, v6.16b
and v25.16b, v2.16b, v21.16b
eor v26.16b, v3.16b, v22.16b
eor3 v27.16b, v1.16b, v7.16b, v24.16b
eor v28.16b, v26.16b, v25.16b
orr v29.16b, v23.16b, v21.16b
eor3 v29.16b, v2.16b, v24.16b, v29.16b
and v22.16b, v0.16b, v4.16b
eor v7.16b, v7.16b, v22.16b
orr v22.16b, v1.16b, v26.16b
eor v7.16b, v7.16b, v22.16b
and v23.16b, v23.16b, v5.16b
and v6.16b, v4.16b, v6.16b
eor3 v5.16b, v23.16b, v6.16b, v25.16b
eor v0.16b, v16.16b, v17.16b
mvn v0.16b, v0.16b
eor v1.16b, v18.16b, v20.16b
orr v2.16b, v16.16b, v18.16b
eor v3.16b, v19.16b, v0.16b
and v4.16b, v17.16b, v20.16b
eor v4.16b, v4.16b, v1.16b
eor v6.16b, v16.16b, v20.16b
and v21.16b, v19.16b, v1.16b
and v22.16b, v18.16b, v3.16b
eor v23.16b, v19.16b, v4.16b
eor3 v24.16b, v17.16b, v2.16b, v21.16b
eor v25.16b, v23.16b, v22.16b
orr v26.16b, v6.16b, v3.16b
eor3 v26.16b, v18.16b, v21.16b, v26.16b
and v4.16b, v16.16b, v20.16b
eor v2.16b, v2.16b, v4.16b
orr v4.16b, v17.16b, v23.16b
eor v2.16b, v2.16b, v4.16b
and v6.16b, v6.16b, v0.16b
and v1.16b, v20.16b, v1.16b
eor3 v0.16b, v6.16b, v1.16b, v22.16b
eor v5.16b, v5.16b, v0.16b
eor v7.16b, v7.16b, v2.16b
eor v29.16b, v29.16b, v26.16b
eor v27.16b, v27.16b, v24.16b
eor v28.16b, v28.16b, v25.16b
ext v1.16b, v5.16b, v5.16b, #8
ins v1.d[1], v28.d[0]
ext v3.16b, v7.16b, v7.16b, #8
ins v3.d[1], v5.d[0]
ext v4.16b, v29.16b, v29.16b, #8
ins v4.d[1], v7.d[0]
ext v6.16b, v27.16b, v27.16b, #8
ins v6.d[1], v29.d[0]
ext v16.16b, v28.16b, v28.16b, #8
ins v16.d[1], v27.d[0]
eor v17.16b, v7.16b, v28.16b
ins v4.d[1], v17.d[0]
eor v0.16b, v0.16b, v1.16b
eor v2.16b, v2.16b, v3.16b
eor v26.16b, v26.16b, v4.16b
eor v24.16b, v24.16b, v6.16b
eor v25.16b, v25.16b, v16.16b
mov v1.16b, v0.16b
ins v1.d[0], v25.d[0]
mov v3.16b, v2.16b
ins v3.d[0], v0.d[0]
mov v4.16b, v26.16b
ins v4.d[0], v2.d[0]
mov v6.16b, v24.16b
ins v6.d[0], v26.d[0]
mov v16.16b, v25.16b
ins v16.d[0], v24.d[0]
eor v17.16b, v2.16b, v25.16b
ins v4.d[0], v17.d[0]
mov v0.16b, v1.16b
ins v0.d[1], v16.d[1]
mov v2.16b, v3.16b
ins v2.d[1], v1.d[1]
mov v17.16b, v4.16b
ins v17.d[1], v3.d[1]
mov v18.16b, v6.16b
ins v18.d[1], v4.d[1]
mov v19.16b, v16.16b
ins v19.d[1], v6.d[1]
eor v20.16b, v3.16b, v16.16b
ins v17.d[1], v20.d[1]
eor v5.16b, v5.16b, v0.16b
eor v7.16b, v7.16b, v2.16b
eor v29.16b, v29.16b, v17.16b
eor v27.16b, v27.16b, v18.16b
eor v28.16b, v28.16b, v19.16b
ext v20.16b, v5.16b, v5.16b, #8
eor v1.16b, v1.16b, v20.16b
ext v20.16b, v7.16b, v7.16b, #8
eor v3.16b, v3.16b, v20.16b
ext v20.16b, v29.16b, v29.16b, #8
eor v4.16b, v4.16b, v20.16b
ext v20.16b, v27.16b, v27.16b, #8
eor v6.16b, v6.16b, v20.16b
ext v20.16b, v28.16b, v28.16b, #8
eor v16.16b, v16.16b, v20.16b
eor v0.16b, v5.16b, v7.16b
mvn v0.16b, v0.16b
eor v2.16b, v29.16b, v28.16b
orr v17.16b, v5.16b, v29.16b
eor v18.16b, v27.16b, v0.16b
and v19.16b, v7.16b, v28.16b
eor v19.16b, v19.16b, v2.16b
eor v20.16b, v5.16b, v28.16b
and v21.16b, v27.16b, v2.16b
and v22.16b, v29.16b, v18.16b
eor v23.16b, v27.16b, v19.16b
eor3 v24.16b, v7.16b, v17.16b, v21.16b
eor v25.16b, v23.16b, v22.16b
orr v26.16b, v20.16b, v18.16b
eor3 v26.16b, v29.16b, v21.16b, v26.16b
and v19.16b, v5.16b, v28.16b
eor v17.16b, v17.16b, v19.16b
orr v19.16b, v7.16b, v23.16b
eor v17.16b, v17.16b, v19.16b
and v20.16b, v20.16b, v0.16b
and v2.16b, v28.16b, v2.16b
eor3 v0.16b, v20.16b, v2.16b, v22.16b
eor v2.16b, v1.16b, v3.16b
mvn v2.16b, v2.16b
eor v5.16b, v4.16b, v16.16b
orr v7.16b, v1.16b, v4.16b
eor v18.16b, v6.16b, v2.16b
and v19.16b, v3.16b, v16.16b
eor v19.16b, v19.16b, v5.16b
eor v20.16b, v1.16b, v16.16b
and v21.16b, v6.16b, v5.16b
and v22.16b, v4.16b, v18.16b
eor v23.16b, v6.16b, v19.16b
eor3 v27.16b, v3.16b, v7.16b, v21.16b
eor v28.16b, v23.16b, v22.16b
orr v29.16b, v20.16b, v18.16b
eor3 v29.16b, v4.16b, v21.16b, v29.16b
and v19.16b, v1.16b, v16.16b
eor v7.16b, v7.16b, v19.16b
orr v19.16b, v3.16b, v23.16b
eor v7.16b, v7.16b, v19.16b
and v20.16b, v20.16b, v2.16b
and v5.16b, v16.16b, v5.16b
eor3 v2.16b, v20.16b, v5.16b, v22.16b
mov x6, #0
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #32
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v1.2d, x6
ins v1.d[1], x7
mov x6, #65472
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65504
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v3.2d, x6
ins v3.d[1], x7
mov x6, #65535
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #0
movk x7, #0, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v4.2d, x6
ins v4.d[1], x7
ushl v5.2d, v0.2d, v1.2d
ushl v6.2d, v0.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v0.16b, v5.16b, v6.16b
ushl v5.2d, v17.2d, v1.2d
ushl v6.2d, v17.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v17.16b, v5.16b, v6.16b
ushl v5.2d, v26.2d, v1.2d
ushl v6.2d, v26.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v26.16b, v5.16b, v6.16b
ushl v5.2d, v24.2d, v1.2d
ushl v6.2d, v24.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v24.16b, v5.16b, v6.16b
ushl v5.2d, v25.2d, v1.2d
ushl v6.2d, v25.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v25.16b, v5.16b, v6.16b
mov x6, #16
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #48
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v1.2d, x6
ins v1.d[1], x7
mov x6, #65488
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65520
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v3.2d, x6
ins v3.d[1], x7
mov x6, #0
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #0
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #65535, lsl #48
dup v4.2d, x6
ins v4.d[1], x7
ushl v5.2d, v2.2d, v1.2d
ushl v6.2d, v2.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v2.16b, v5.16b, v6.16b
ushl v5.2d, v7.2d, v1.2d
ushl v6.2d, v7.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v7.16b, v5.16b, v6.16b
ushl v5.2d, v29.2d, v1.2d
ushl v6.2d, v29.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v29.16b, v5.16b, v6.16b
ushl v5.2d, v27.2d, v1.2d
ushl v6.2d, v27.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v27.16b, v5.16b, v6.16b
ushl v5.2d, v28.2d, v1.2d
ushl v6.2d, v28.2d, v3.2d
and v5.16b, v5.16b, v4.16b
bic v6.16b, v6.16b, v4.16b
orr v28.16b, v5.16b, v6.16b
eor v0.16b, v0.16b, v2.16b
eor v17.16b, v17.16b, v7.16b
eor v26.16b, v26.16b, v29.16b
eor v24.16b, v24.16b, v27.16b
eor v25.16b, v25.16b, v28.16b
ext v1.16b, v0.16b, v0.16b, #8
ins v1.d[1], v25.d[0]
ext v3.16b, v17.16b, v17.16b, #8
ins v3.d[1], v0.d[0]
ext v4.16b, v26.16b, v26.16b, #8
ins v4.d[1], v17.d[0]
ext v5.16b, v24.16b, v24.16b, #8
ins v5.d[1], v26.d[0]
ext v6.16b, v25.16b, v25.16b, #8
ins v6.d[1], v24.d[0]
eor v16.16b, v17.16b, v25.16b
ins v4.d[1], v16.d[0]
eor v2.16b, v2.16b, v1.16b
eor v7.16b, v7.16b, v3.16b
eor v29.16b, v29.16b, v4.16b
eor v27.16b, v27.16b, v5.16b
eor v28.16b, v28.16b, v6.16b
mov v1.16b, v2.16b
ins v1.d[0], v28.d[0]
mov v3.16b, v7.16b
ins v3.d[0], v2.d[0]
mov v4.16b, v29.16b
ins v4.d[0], v7.d[0]
mov v5.16b, v27.16b
ins v5.d[0], v29.d[0]
mov v6.16b, v28.16b
ins v6.d[0], v27.d[0]
eor v16.16b, v7.16b, v28.16b
ins v4.d[0], v16.d[0]
mov v2.16b, v1.16b
ins v2.d[1], v6.d[1]
mov v7.16b, v3.16b
ins v7.d[1], v1.d[1]
mov v16.16b, v4.16b
ins v16.d[1], v3.d[1]
mov v18.16b, v5.16b
ins v18.d[1], v4.d[1]
mov v19.16b, v6.16b
ins v19.d[1], v5.d[1]
eor v20.16b, v3.16b, v6.16b
ins v16.d[1], v20.d[1]
eor v0.16b, v0.16b, v2.16b
eor v17.16b, v17.16b, v7.16b
eor v26.16b, v26.16b, v16.16b
eor v24.16b, v24.16b, v18.16b
eor v25.16b, v25.16b, v19.16b
ext v20.16b, v0.16b, v0.16b, #8
eor v1.16b, v1.16b, v20.16b
ext v20.16b, v17.16b, v17.16b, #8
eor v3.16b, v3.16b, v20.16b
ext v20.16b, v26.16b, v26.16b, #8
eor v4.16b, v4.16b, v20.16b
ext v20.16b, v24.16b, v24.16b, #8
eor v5.16b, v5.16b, v20.16b
ext v20.16b, v25.16b, v25.16b, #8
eor v6.16b, v6.16b, v20.16b
mov x6, #0
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #32
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v2.2d, x6
ins v2.d[1], x7
mov x6, #65472
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65504
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v7.2d, x6
ins v7.d[1], x7
mov x6, #65535
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #0
movk x7, #0, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v16.2d, x6
ins v16.d[1], x7
ushl v18.2d, v0.2d, v2.2d
ushl v19.2d, v0.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v0.16b, v18.16b, v19.16b
ushl v18.2d, v17.2d, v2.2d
ushl v19.2d, v17.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v17.16b, v18.16b, v19.16b
ushl v18.2d, v26.2d, v2.2d
ushl v19.2d, v26.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v26.16b, v18.16b, v19.16b
ushl v18.2d, v24.2d, v2.2d
ushl v19.2d, v24.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v24.16b, v18.16b, v19.16b
ushl v18.2d, v25.2d, v2.2d
ushl v19.2d, v25.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v25.16b, v18.16b, v19.16b
mov x6, #48
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #0, lsl #48
mov x7, #16
movk x7, #0, lsl #16
movk x7, #0, lsl #32
movk x7, #0, lsl #48
dup v2.2d, x6
ins v2.d[1], x7
mov x6, #65520
movk x6, #65535, lsl #16
movk x6, #65535, lsl #32
movk x6, #65535, lsl #48
mov x7, #65488
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v7.2d, x6
ins v7.d[1], x7
mov x6, #0
movk x6, #0, lsl #16
movk x6, #0, lsl #32
movk x6, #65535, lsl #48
mov x7, #0
movk x7, #65535, lsl #16
movk x7, #65535, lsl #32
movk x7, #65535, lsl #48
dup v16.2d, x6
ins v16.d[1], x7
ushl v18.2d, v1.2d, v2.2d
ushl v19.2d, v1.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v1.16b, v18.16b, v19.16b
ushl v18.2d, v3.2d, v2.2d
ushl v19.2d, v3.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v3.16b, v18.16b, v19.16b
ushl v18.2d, v4.2d, v2.2d
ushl v19.2d, v4.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v4.16b, v18.16b, v19.16b
ushl v18.2d, v5.2d, v2.2d
ushl v19.2d, v5.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v5.16b, v18.16b, v19.16b
ushl v18.2d, v6.2d, v2.2d
ushl v19.2d, v6.2d, v7.2d
and v18.16b, v18.16b, v16.16b
bic v19.16b, v19.16b, v16.16b
orr v6.16b, v18.16b, v19.16b
ldr x6, [x3], #8
movi v2.2d, #0
ins v2.d[0], x6
eor v0.16b, v0.16b, v2.16b
mov v2.16b, v26.16b
mov v16.16b, v1.16b
mov v1.16b, v17.16b
mov v17.16b, v3.16b
mov v3.16b, v24.16b
mov v18.16b, v4.16b
mov v4.16b, v25.16b
mov v19.16b, v5.16b
mov v20.16b, v6.16b
add w0, w0, #1
cmp w0, w1
b.ge 8f
b 1b
8:
str d0, [x2, #0]
umov x6, v0.d[1]
str x6, [x2, #80]
str d1, [x2, #8]
umov x6, v1.d[1]
str x6, [x2, #88]
str d2, [x2, #16]
umov x6, v2.d[1]
str x6, [x2, #96]
str d3, [x2, #24]
umov x6, v3.d[1]
str x6, [x2, #104]
str d4, [x2, #32]
umov x6, v4.d[1]
str x6, [x2, #112]
str d16, [x2, #40]
umov x6, v16.d[1]
str x6, [x2, #120]
str d17, [x2, #48]
umov x6, v17.d[1]
str x6, [x2, #128]
str d18, [x2, #56]
umov x6, v18.d[1]
str x6, [x2, #136]
str d19, [x2, #64]
umov x6, v19.d[1]
str x6, [x2, #144]
str d20, [x2, #72]
umov x6, v20.d[1]
str x6, [x2, #152]
9:
ret
