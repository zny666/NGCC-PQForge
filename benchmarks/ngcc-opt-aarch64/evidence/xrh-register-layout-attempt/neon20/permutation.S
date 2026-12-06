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
sub sp, sp, #64
stp d8, d9, [sp, #0]
stp d10, d11, [sp, #16]
stp d12, d13, [sp, #32]
stp d14, d15, [sp, #48]
ldr d0, [x2, #0]
ldr d1, [x2, #8]
ldr d2, [x2, #16]
ldr d3, [x2, #24]
ldr d4, [x2, #32]
ldr d5, [x2, #40]
ldr d6, [x2, #48]
ldr d7, [x2, #56]
ldr d8, [x2, #64]
ldr d9, [x2, #72]
ldr d10, [x2, #80]
ldr d11, [x2, #88]
ldr d12, [x2, #96]
ldr d13, [x2, #104]
ldr d14, [x2, #112]
ldr d15, [x2, #120]
ldr d16, [x2, #128]
ldr d17, [x2, #136]
ldr d18, [x2, #144]
ldr d19, [x2, #152]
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
eor v20.16b, v0.16b, v1.16b
mvn v20.16b, v20.16b
eor v21.16b, v2.16b, v4.16b
orr v22.16b, v0.16b, v2.16b
eor v23.16b, v3.16b, v20.16b
and v24.16b, v1.16b, v4.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v0.16b, v4.16b
and v26.16b, v3.16b, v21.16b
and v27.16b, v2.16b, v23.16b
eor v28.16b, v3.16b, v24.16b
eor3 v29.16b, v1.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v2.16b, v26.16b, v31.16b
and v24.16b, v0.16b, v4.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v1.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v4.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v0.16b, v20.16b
mov v1.16b, v22.16b
mov v2.16b, v31.16b
mov v3.16b, v29.16b
mov v4.16b, v30.16b
eor v20.16b, v5.16b, v6.16b
mvn v20.16b, v20.16b
eor v21.16b, v7.16b, v9.16b
orr v22.16b, v5.16b, v7.16b
eor v23.16b, v8.16b, v20.16b
and v24.16b, v6.16b, v9.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v5.16b, v9.16b
and v26.16b, v8.16b, v21.16b
and v27.16b, v7.16b, v23.16b
eor v28.16b, v8.16b, v24.16b
eor3 v29.16b, v6.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v7.16b, v26.16b, v31.16b
and v24.16b, v5.16b, v9.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v6.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v9.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v5.16b, v20.16b
mov v6.16b, v22.16b
mov v7.16b, v31.16b
mov v8.16b, v29.16b
mov v9.16b, v30.16b
eor v20.16b, v10.16b, v11.16b
mvn v20.16b, v20.16b
eor v21.16b, v12.16b, v14.16b
orr v22.16b, v10.16b, v12.16b
eor v23.16b, v13.16b, v20.16b
and v24.16b, v11.16b, v14.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v10.16b, v14.16b
and v26.16b, v13.16b, v21.16b
and v27.16b, v12.16b, v23.16b
eor v28.16b, v13.16b, v24.16b
eor3 v29.16b, v11.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v12.16b, v26.16b, v31.16b
and v24.16b, v10.16b, v14.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v11.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v14.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v10.16b, v20.16b
mov v11.16b, v22.16b
mov v12.16b, v31.16b
mov v13.16b, v29.16b
mov v14.16b, v30.16b
eor v20.16b, v15.16b, v16.16b
mvn v20.16b, v20.16b
eor v21.16b, v17.16b, v19.16b
orr v22.16b, v15.16b, v17.16b
eor v23.16b, v18.16b, v20.16b
and v24.16b, v16.16b, v19.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v15.16b, v19.16b
and v26.16b, v18.16b, v21.16b
and v27.16b, v17.16b, v23.16b
eor v28.16b, v18.16b, v24.16b
eor3 v29.16b, v16.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v17.16b, v26.16b, v31.16b
and v24.16b, v15.16b, v19.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v16.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v19.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v15.16b, v20.16b
mov v16.16b, v22.16b
mov v17.16b, v31.16b
mov v18.16b, v29.16b
mov v19.16b, v30.16b
eor v0.16b, v0.16b, v5.16b
eor v1.16b, v1.16b, v6.16b
eor v2.16b, v2.16b, v7.16b
eor v3.16b, v3.16b, v8.16b
eor v4.16b, v4.16b, v9.16b
eor v10.16b, v10.16b, v15.16b
eor v11.16b, v11.16b, v16.16b
eor v12.16b, v12.16b, v17.16b
eor v13.16b, v13.16b, v18.16b
eor v14.16b, v14.16b, v19.16b
eor v5.16b, v5.16b, v10.16b
eor v6.16b, v6.16b, v11.16b
eor v7.16b, v7.16b, v12.16b
eor v8.16b, v8.16b, v13.16b
eor v9.16b, v9.16b, v14.16b
eor v15.16b, v15.16b, v4.16b
eor v16.16b, v16.16b, v0.16b
eor3 v17.16b, v17.16b, v1.16b, v4.16b
eor v18.16b, v18.16b, v2.16b
eor v19.16b, v19.16b, v3.16b
eor v6.16b, v6.16b, v9.16b
eor v10.16b, v10.16b, v19.16b
eor v11.16b, v11.16b, v15.16b
eor3 v12.16b, v12.16b, v16.16b, v19.16b
eor v13.16b, v13.16b, v17.16b
eor v14.16b, v14.16b, v18.16b
eor v0.16b, v0.16b, v9.16b
eor v1.16b, v1.16b, v5.16b
eor v2.16b, v2.16b, v6.16b
eor v3.16b, v3.16b, v7.16b
eor v4.16b, v4.16b, v8.16b
eor v15.16b, v15.16b, v0.16b
eor v16.16b, v16.16b, v1.16b
eor v17.16b, v17.16b, v2.16b
eor v18.16b, v18.16b, v3.16b
eor v19.16b, v19.16b, v4.16b
eor v9.16b, v9.16b, v10.16b
eor v5.16b, v5.16b, v11.16b
eor v6.16b, v6.16b, v12.16b
eor v7.16b, v7.16b, v13.16b
eor v8.16b, v8.16b, v14.16b
eor v20.16b, v0.16b, v1.16b
mvn v20.16b, v20.16b
eor v21.16b, v2.16b, v4.16b
orr v22.16b, v0.16b, v2.16b
eor v23.16b, v3.16b, v20.16b
and v24.16b, v1.16b, v4.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v0.16b, v4.16b
and v26.16b, v3.16b, v21.16b
and v27.16b, v2.16b, v23.16b
eor v28.16b, v3.16b, v24.16b
eor3 v29.16b, v1.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v2.16b, v26.16b, v31.16b
and v24.16b, v0.16b, v4.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v1.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v4.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v0.16b, v20.16b
mov v1.16b, v22.16b
mov v2.16b, v31.16b
mov v3.16b, v29.16b
mov v4.16b, v30.16b
eor v20.16b, v9.16b, v5.16b
mvn v20.16b, v20.16b
eor v21.16b, v6.16b, v8.16b
orr v22.16b, v9.16b, v6.16b
eor v23.16b, v7.16b, v20.16b
and v24.16b, v5.16b, v8.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v9.16b, v8.16b
and v26.16b, v7.16b, v21.16b
and v27.16b, v6.16b, v23.16b
eor v28.16b, v7.16b, v24.16b
eor3 v29.16b, v5.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v6.16b, v26.16b, v31.16b
and v24.16b, v9.16b, v8.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v5.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v8.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v9.16b, v20.16b
mov v5.16b, v22.16b
mov v6.16b, v31.16b
mov v7.16b, v29.16b
mov v8.16b, v30.16b
eor v20.16b, v10.16b, v11.16b
mvn v20.16b, v20.16b
eor v21.16b, v12.16b, v14.16b
orr v22.16b, v10.16b, v12.16b
eor v23.16b, v13.16b, v20.16b
and v24.16b, v11.16b, v14.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v10.16b, v14.16b
and v26.16b, v13.16b, v21.16b
and v27.16b, v12.16b, v23.16b
eor v28.16b, v13.16b, v24.16b
eor3 v29.16b, v11.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v12.16b, v26.16b, v31.16b
and v24.16b, v10.16b, v14.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v11.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v14.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v10.16b, v20.16b
mov v11.16b, v22.16b
mov v12.16b, v31.16b
mov v13.16b, v29.16b
mov v14.16b, v30.16b
eor v20.16b, v15.16b, v16.16b
mvn v20.16b, v20.16b
eor v21.16b, v17.16b, v19.16b
orr v22.16b, v15.16b, v17.16b
eor v23.16b, v18.16b, v20.16b
and v24.16b, v16.16b, v19.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v15.16b, v19.16b
and v26.16b, v18.16b, v21.16b
and v27.16b, v17.16b, v23.16b
eor v28.16b, v18.16b, v24.16b
eor3 v29.16b, v16.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v17.16b, v26.16b, v31.16b
and v24.16b, v15.16b, v19.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v16.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v19.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v15.16b, v20.16b
mov v16.16b, v22.16b
mov v17.16b, v31.16b
mov v18.16b, v29.16b
mov v19.16b, v30.16b
mov x6, #61166
movk x6, #61166, lsl #16
movk x6, #61166, lsl #32
movk x6, #61166, lsl #48
dup v22.2d, x6
shl v20.2d, v9.2d, #1
ushr v21.2d, v9.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v9.16b, v20.16b, v21.16b
shl v20.2d, v5.2d, #1
ushr v21.2d, v5.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v5.16b, v20.16b, v21.16b
shl v20.2d, v6.2d, #1
ushr v21.2d, v6.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v6.16b, v20.16b, v21.16b
shl v20.2d, v7.2d, #1
ushr v21.2d, v7.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v7.16b, v20.16b, v21.16b
shl v20.2d, v8.2d, #1
ushr v21.2d, v8.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v8.16b, v20.16b, v21.16b
mov x6, #52428
movk x6, #52428, lsl #16
movk x6, #52428, lsl #32
movk x6, #52428, lsl #48
dup v22.2d, x6
shl v20.2d, v10.2d, #2
ushr v21.2d, v10.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v10.16b, v20.16b, v21.16b
shl v20.2d, v11.2d, #2
ushr v21.2d, v11.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v11.16b, v20.16b, v21.16b
shl v20.2d, v12.2d, #2
ushr v21.2d, v12.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v12.16b, v20.16b, v21.16b
shl v20.2d, v13.2d, #2
ushr v21.2d, v13.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v13.16b, v20.16b, v21.16b
shl v20.2d, v14.2d, #2
ushr v21.2d, v14.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v14.16b, v20.16b, v21.16b
mov x6, #34952
movk x6, #34952, lsl #16
movk x6, #34952, lsl #32
movk x6, #34952, lsl #48
dup v22.2d, x6
shl v20.2d, v15.2d, #3
ushr v21.2d, v15.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v15.16b, v20.16b, v21.16b
shl v20.2d, v16.2d, #3
ushr v21.2d, v16.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v16.16b, v20.16b, v21.16b
shl v20.2d, v17.2d, #3
ushr v21.2d, v17.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v17.16b, v20.16b, v21.16b
shl v20.2d, v18.2d, #3
ushr v21.2d, v18.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v18.16b, v20.16b, v21.16b
shl v20.2d, v19.2d, #3
ushr v21.2d, v19.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v19.16b, v20.16b, v21.16b
eor v0.16b, v0.16b, v9.16b
eor v1.16b, v1.16b, v5.16b
eor v2.16b, v2.16b, v6.16b
eor v3.16b, v3.16b, v7.16b
eor v4.16b, v4.16b, v8.16b
eor v10.16b, v10.16b, v15.16b
eor v11.16b, v11.16b, v16.16b
eor v12.16b, v12.16b, v17.16b
eor v13.16b, v13.16b, v18.16b
eor v14.16b, v14.16b, v19.16b
eor v9.16b, v9.16b, v10.16b
eor v5.16b, v5.16b, v11.16b
eor v6.16b, v6.16b, v12.16b
eor v7.16b, v7.16b, v13.16b
eor v8.16b, v8.16b, v14.16b
eor v15.16b, v15.16b, v4.16b
eor v16.16b, v16.16b, v0.16b
eor3 v17.16b, v17.16b, v1.16b, v4.16b
eor v18.16b, v18.16b, v2.16b
eor v19.16b, v19.16b, v3.16b
eor v5.16b, v5.16b, v8.16b
eor v10.16b, v10.16b, v19.16b
eor v11.16b, v11.16b, v15.16b
eor3 v12.16b, v12.16b, v16.16b, v19.16b
eor v13.16b, v13.16b, v17.16b
eor v14.16b, v14.16b, v18.16b
eor v0.16b, v0.16b, v8.16b
eor v1.16b, v1.16b, v9.16b
eor v2.16b, v2.16b, v5.16b
eor v3.16b, v3.16b, v6.16b
eor v4.16b, v4.16b, v7.16b
eor v15.16b, v15.16b, v0.16b
eor v16.16b, v16.16b, v1.16b
eor v17.16b, v17.16b, v2.16b
eor v18.16b, v18.16b, v3.16b
eor v19.16b, v19.16b, v4.16b
eor v8.16b, v8.16b, v10.16b
eor v9.16b, v9.16b, v11.16b
eor v5.16b, v5.16b, v12.16b
eor v6.16b, v6.16b, v13.16b
eor v7.16b, v7.16b, v14.16b
mov x6, #34952
movk x6, #34952, lsl #16
movk x6, #34952, lsl #32
movk x6, #34952, lsl #48
dup v22.2d, x6
shl v20.2d, v8.2d, #3
ushr v21.2d, v8.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v8.16b, v20.16b, v21.16b
shl v20.2d, v9.2d, #3
ushr v21.2d, v9.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v9.16b, v20.16b, v21.16b
shl v20.2d, v5.2d, #3
ushr v21.2d, v5.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v5.16b, v20.16b, v21.16b
shl v20.2d, v6.2d, #3
ushr v21.2d, v6.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v6.16b, v20.16b, v21.16b
shl v20.2d, v7.2d, #3
ushr v21.2d, v7.2d, #1
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v7.16b, v20.16b, v21.16b
mov x6, #52428
movk x6, #52428, lsl #16
movk x6, #52428, lsl #32
movk x6, #52428, lsl #48
dup v22.2d, x6
shl v20.2d, v10.2d, #2
ushr v21.2d, v10.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v10.16b, v20.16b, v21.16b
shl v20.2d, v11.2d, #2
ushr v21.2d, v11.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v11.16b, v20.16b, v21.16b
shl v20.2d, v12.2d, #2
ushr v21.2d, v12.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v12.16b, v20.16b, v21.16b
shl v20.2d, v13.2d, #2
ushr v21.2d, v13.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v13.16b, v20.16b, v21.16b
shl v20.2d, v14.2d, #2
ushr v21.2d, v14.2d, #2
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v14.16b, v20.16b, v21.16b
mov x6, #61166
movk x6, #61166, lsl #16
movk x6, #61166, lsl #32
movk x6, #61166, lsl #48
dup v22.2d, x6
shl v20.2d, v15.2d, #1
ushr v21.2d, v15.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v15.16b, v20.16b, v21.16b
shl v20.2d, v16.2d, #1
ushr v21.2d, v16.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v16.16b, v20.16b, v21.16b
shl v20.2d, v17.2d, #1
ushr v21.2d, v17.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v17.16b, v20.16b, v21.16b
shl v20.2d, v18.2d, #1
ushr v21.2d, v18.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v18.16b, v20.16b, v21.16b
shl v20.2d, v19.2d, #1
ushr v21.2d, v19.2d, #3
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v19.16b, v20.16b, v21.16b
ldr x6, [x3], #8
dup v20.2d, x6
eor v0.16b, v0.16b, v20.16b
mov v20.16b, v8.16b
mov v21.16b, v9.16b
mov v22.16b, v5.16b
mov v23.16b, v6.16b
mov v24.16b, v7.16b
mov v5.16b, v20.16b
mov v6.16b, v21.16b
mov v7.16b, v22.16b
mov v8.16b, v23.16b
mov v9.16b, v24.16b
add w0, w0, #1
cmp w0, w1
b.ge 8f
mov w5, #1
b 2f
2:
eor v20.16b, v0.16b, v1.16b
mvn v20.16b, v20.16b
eor v21.16b, v2.16b, v4.16b
orr v22.16b, v0.16b, v2.16b
eor v23.16b, v3.16b, v20.16b
and v24.16b, v1.16b, v4.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v0.16b, v4.16b
and v26.16b, v3.16b, v21.16b
and v27.16b, v2.16b, v23.16b
eor v28.16b, v3.16b, v24.16b
eor3 v29.16b, v1.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v2.16b, v26.16b, v31.16b
and v24.16b, v0.16b, v4.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v1.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v4.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v0.16b, v20.16b
mov v1.16b, v22.16b
mov v2.16b, v31.16b
mov v3.16b, v29.16b
mov v4.16b, v30.16b
eor v20.16b, v5.16b, v6.16b
mvn v20.16b, v20.16b
eor v21.16b, v7.16b, v9.16b
orr v22.16b, v5.16b, v7.16b
eor v23.16b, v8.16b, v20.16b
and v24.16b, v6.16b, v9.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v5.16b, v9.16b
and v26.16b, v8.16b, v21.16b
and v27.16b, v7.16b, v23.16b
eor v28.16b, v8.16b, v24.16b
eor3 v29.16b, v6.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v7.16b, v26.16b, v31.16b
and v24.16b, v5.16b, v9.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v6.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v9.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v5.16b, v20.16b
mov v6.16b, v22.16b
mov v7.16b, v31.16b
mov v8.16b, v29.16b
mov v9.16b, v30.16b
eor v20.16b, v10.16b, v11.16b
mvn v20.16b, v20.16b
eor v21.16b, v12.16b, v14.16b
orr v22.16b, v10.16b, v12.16b
eor v23.16b, v13.16b, v20.16b
and v24.16b, v11.16b, v14.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v10.16b, v14.16b
and v26.16b, v13.16b, v21.16b
and v27.16b, v12.16b, v23.16b
eor v28.16b, v13.16b, v24.16b
eor3 v29.16b, v11.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v12.16b, v26.16b, v31.16b
and v24.16b, v10.16b, v14.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v11.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v14.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v10.16b, v20.16b
mov v11.16b, v22.16b
mov v12.16b, v31.16b
mov v13.16b, v29.16b
mov v14.16b, v30.16b
eor v20.16b, v15.16b, v16.16b
mvn v20.16b, v20.16b
eor v21.16b, v17.16b, v19.16b
orr v22.16b, v15.16b, v17.16b
eor v23.16b, v18.16b, v20.16b
and v24.16b, v16.16b, v19.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v15.16b, v19.16b
and v26.16b, v18.16b, v21.16b
and v27.16b, v17.16b, v23.16b
eor v28.16b, v18.16b, v24.16b
eor3 v29.16b, v16.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v17.16b, v26.16b, v31.16b
and v24.16b, v15.16b, v19.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v16.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v19.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v15.16b, v20.16b
mov v16.16b, v22.16b
mov v17.16b, v31.16b
mov v18.16b, v29.16b
mov v19.16b, v30.16b
eor v0.16b, v0.16b, v5.16b
eor v1.16b, v1.16b, v6.16b
eor v2.16b, v2.16b, v7.16b
eor v3.16b, v3.16b, v8.16b
eor v4.16b, v4.16b, v9.16b
eor v10.16b, v10.16b, v15.16b
eor v11.16b, v11.16b, v16.16b
eor v12.16b, v12.16b, v17.16b
eor v13.16b, v13.16b, v18.16b
eor v14.16b, v14.16b, v19.16b
eor v5.16b, v5.16b, v10.16b
eor v6.16b, v6.16b, v11.16b
eor v7.16b, v7.16b, v12.16b
eor v8.16b, v8.16b, v13.16b
eor v9.16b, v9.16b, v14.16b
eor v15.16b, v15.16b, v4.16b
eor v16.16b, v16.16b, v0.16b
eor3 v17.16b, v17.16b, v1.16b, v4.16b
eor v18.16b, v18.16b, v2.16b
eor v19.16b, v19.16b, v3.16b
eor v6.16b, v6.16b, v9.16b
eor v10.16b, v10.16b, v19.16b
eor v11.16b, v11.16b, v15.16b
eor3 v12.16b, v12.16b, v16.16b, v19.16b
eor v13.16b, v13.16b, v17.16b
eor v14.16b, v14.16b, v18.16b
eor v0.16b, v0.16b, v9.16b
eor v1.16b, v1.16b, v5.16b
eor v2.16b, v2.16b, v6.16b
eor v3.16b, v3.16b, v7.16b
eor v4.16b, v4.16b, v8.16b
eor v15.16b, v15.16b, v0.16b
eor v16.16b, v16.16b, v1.16b
eor v17.16b, v17.16b, v2.16b
eor v18.16b, v18.16b, v3.16b
eor v19.16b, v19.16b, v4.16b
eor v9.16b, v9.16b, v10.16b
eor v5.16b, v5.16b, v11.16b
eor v6.16b, v6.16b, v12.16b
eor v7.16b, v7.16b, v13.16b
eor v8.16b, v8.16b, v14.16b
eor v20.16b, v0.16b, v1.16b
mvn v20.16b, v20.16b
eor v21.16b, v2.16b, v4.16b
orr v22.16b, v0.16b, v2.16b
eor v23.16b, v3.16b, v20.16b
and v24.16b, v1.16b, v4.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v0.16b, v4.16b
and v26.16b, v3.16b, v21.16b
and v27.16b, v2.16b, v23.16b
eor v28.16b, v3.16b, v24.16b
eor3 v29.16b, v1.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v2.16b, v26.16b, v31.16b
and v24.16b, v0.16b, v4.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v1.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v4.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v0.16b, v20.16b
mov v1.16b, v22.16b
mov v2.16b, v31.16b
mov v3.16b, v29.16b
mov v4.16b, v30.16b
eor v20.16b, v9.16b, v5.16b
mvn v20.16b, v20.16b
eor v21.16b, v6.16b, v8.16b
orr v22.16b, v9.16b, v6.16b
eor v23.16b, v7.16b, v20.16b
and v24.16b, v5.16b, v8.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v9.16b, v8.16b
and v26.16b, v7.16b, v21.16b
and v27.16b, v6.16b, v23.16b
eor v28.16b, v7.16b, v24.16b
eor3 v29.16b, v5.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v6.16b, v26.16b, v31.16b
and v24.16b, v9.16b, v8.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v5.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v8.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v9.16b, v20.16b
mov v5.16b, v22.16b
mov v6.16b, v31.16b
mov v7.16b, v29.16b
mov v8.16b, v30.16b
eor v20.16b, v10.16b, v11.16b
mvn v20.16b, v20.16b
eor v21.16b, v12.16b, v14.16b
orr v22.16b, v10.16b, v12.16b
eor v23.16b, v13.16b, v20.16b
and v24.16b, v11.16b, v14.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v10.16b, v14.16b
and v26.16b, v13.16b, v21.16b
and v27.16b, v12.16b, v23.16b
eor v28.16b, v13.16b, v24.16b
eor3 v29.16b, v11.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v12.16b, v26.16b, v31.16b
and v24.16b, v10.16b, v14.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v11.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v14.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v10.16b, v20.16b
mov v11.16b, v22.16b
mov v12.16b, v31.16b
mov v13.16b, v29.16b
mov v14.16b, v30.16b
eor v20.16b, v15.16b, v16.16b
mvn v20.16b, v20.16b
eor v21.16b, v17.16b, v19.16b
orr v22.16b, v15.16b, v17.16b
eor v23.16b, v18.16b, v20.16b
and v24.16b, v16.16b, v19.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v15.16b, v19.16b
and v26.16b, v18.16b, v21.16b
and v27.16b, v17.16b, v23.16b
eor v28.16b, v18.16b, v24.16b
eor3 v29.16b, v16.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v17.16b, v26.16b, v31.16b
and v24.16b, v15.16b, v19.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v16.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v19.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v15.16b, v20.16b
mov v16.16b, v22.16b
mov v17.16b, v31.16b
mov v18.16b, v29.16b
mov v19.16b, v30.16b
mov x6, #65520
movk x6, #65520, lsl #16
movk x6, #65520, lsl #32
movk x6, #65520, lsl #48
dup v22.2d, x6
shl v20.2d, v9.2d, #4
ushr v21.2d, v9.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v9.16b, v20.16b, v21.16b
shl v20.2d, v5.2d, #4
ushr v21.2d, v5.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v5.16b, v20.16b, v21.16b
shl v20.2d, v6.2d, #4
ushr v21.2d, v6.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v6.16b, v20.16b, v21.16b
shl v20.2d, v7.2d, #4
ushr v21.2d, v7.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v7.16b, v20.16b, v21.16b
shl v20.2d, v8.2d, #4
ushr v21.2d, v8.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v8.16b, v20.16b, v21.16b
mov x6, #65280
movk x6, #65280, lsl #16
movk x6, #65280, lsl #32
movk x6, #65280, lsl #48
dup v22.2d, x6
rev16 v10.16b, v10.16b
rev16 v11.16b, v11.16b
rev16 v12.16b, v12.16b
rev16 v13.16b, v13.16b
rev16 v14.16b, v14.16b
mov x6, #61440
movk x6, #61440, lsl #16
movk x6, #61440, lsl #32
movk x6, #61440, lsl #48
dup v22.2d, x6
shl v20.2d, v15.2d, #12
ushr v21.2d, v15.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v15.16b, v20.16b, v21.16b
shl v20.2d, v16.2d, #12
ushr v21.2d, v16.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v16.16b, v20.16b, v21.16b
shl v20.2d, v17.2d, #12
ushr v21.2d, v17.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v17.16b, v20.16b, v21.16b
shl v20.2d, v18.2d, #12
ushr v21.2d, v18.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v18.16b, v20.16b, v21.16b
shl v20.2d, v19.2d, #12
ushr v21.2d, v19.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v19.16b, v20.16b, v21.16b
eor v0.16b, v0.16b, v9.16b
eor v1.16b, v1.16b, v5.16b
eor v2.16b, v2.16b, v6.16b
eor v3.16b, v3.16b, v7.16b
eor v4.16b, v4.16b, v8.16b
eor v10.16b, v10.16b, v15.16b
eor v11.16b, v11.16b, v16.16b
eor v12.16b, v12.16b, v17.16b
eor v13.16b, v13.16b, v18.16b
eor v14.16b, v14.16b, v19.16b
eor v9.16b, v9.16b, v10.16b
eor v5.16b, v5.16b, v11.16b
eor v6.16b, v6.16b, v12.16b
eor v7.16b, v7.16b, v13.16b
eor v8.16b, v8.16b, v14.16b
eor v15.16b, v15.16b, v4.16b
eor v16.16b, v16.16b, v0.16b
eor3 v17.16b, v17.16b, v1.16b, v4.16b
eor v18.16b, v18.16b, v2.16b
eor v19.16b, v19.16b, v3.16b
eor v5.16b, v5.16b, v8.16b
eor v10.16b, v10.16b, v19.16b
eor v11.16b, v11.16b, v15.16b
eor3 v12.16b, v12.16b, v16.16b, v19.16b
eor v13.16b, v13.16b, v17.16b
eor v14.16b, v14.16b, v18.16b
eor v0.16b, v0.16b, v8.16b
eor v1.16b, v1.16b, v9.16b
eor v2.16b, v2.16b, v5.16b
eor v3.16b, v3.16b, v6.16b
eor v4.16b, v4.16b, v7.16b
eor v15.16b, v15.16b, v0.16b
eor v16.16b, v16.16b, v1.16b
eor v17.16b, v17.16b, v2.16b
eor v18.16b, v18.16b, v3.16b
eor v19.16b, v19.16b, v4.16b
eor v8.16b, v8.16b, v10.16b
eor v9.16b, v9.16b, v11.16b
eor v5.16b, v5.16b, v12.16b
eor v6.16b, v6.16b, v13.16b
eor v7.16b, v7.16b, v14.16b
mov x6, #61440
movk x6, #61440, lsl #16
movk x6, #61440, lsl #32
movk x6, #61440, lsl #48
dup v22.2d, x6
shl v20.2d, v8.2d, #12
ushr v21.2d, v8.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v8.16b, v20.16b, v21.16b
shl v20.2d, v9.2d, #12
ushr v21.2d, v9.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v9.16b, v20.16b, v21.16b
shl v20.2d, v5.2d, #12
ushr v21.2d, v5.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v5.16b, v20.16b, v21.16b
shl v20.2d, v6.2d, #12
ushr v21.2d, v6.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v6.16b, v20.16b, v21.16b
shl v20.2d, v7.2d, #12
ushr v21.2d, v7.2d, #4
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v7.16b, v20.16b, v21.16b
mov x6, #65280
movk x6, #65280, lsl #16
movk x6, #65280, lsl #32
movk x6, #65280, lsl #48
dup v22.2d, x6
rev16 v10.16b, v10.16b
rev16 v11.16b, v11.16b
rev16 v12.16b, v12.16b
rev16 v13.16b, v13.16b
rev16 v14.16b, v14.16b
mov x6, #65520
movk x6, #65520, lsl #16
movk x6, #65520, lsl #32
movk x6, #65520, lsl #48
dup v22.2d, x6
shl v20.2d, v15.2d, #4
ushr v21.2d, v15.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v15.16b, v20.16b, v21.16b
shl v20.2d, v16.2d, #4
ushr v21.2d, v16.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v16.16b, v20.16b, v21.16b
shl v20.2d, v17.2d, #4
ushr v21.2d, v17.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v17.16b, v20.16b, v21.16b
shl v20.2d, v18.2d, #4
ushr v21.2d, v18.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v18.16b, v20.16b, v21.16b
shl v20.2d, v19.2d, #4
ushr v21.2d, v19.2d, #12
and v20.16b, v20.16b, v22.16b
bic v21.16b, v21.16b, v22.16b
orr v19.16b, v20.16b, v21.16b
ldr x6, [x3], #8
dup v20.2d, x6
eor v0.16b, v0.16b, v20.16b
mov v20.16b, v8.16b
mov v21.16b, v9.16b
mov v22.16b, v5.16b
mov v23.16b, v6.16b
mov v24.16b, v7.16b
mov v5.16b, v20.16b
mov v6.16b, v21.16b
mov v7.16b, v22.16b
mov v8.16b, v23.16b
mov v9.16b, v24.16b
add w0, w0, #1
cmp w0, w1
b.ge 8f
mov w5, #2
b 3f
3:
eor v20.16b, v0.16b, v1.16b
mvn v20.16b, v20.16b
eor v21.16b, v2.16b, v4.16b
orr v22.16b, v0.16b, v2.16b
eor v23.16b, v3.16b, v20.16b
and v24.16b, v1.16b, v4.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v0.16b, v4.16b
and v26.16b, v3.16b, v21.16b
and v27.16b, v2.16b, v23.16b
eor v28.16b, v3.16b, v24.16b
eor3 v29.16b, v1.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v2.16b, v26.16b, v31.16b
and v24.16b, v0.16b, v4.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v1.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v4.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v0.16b, v20.16b
mov v1.16b, v22.16b
mov v2.16b, v31.16b
mov v3.16b, v29.16b
mov v4.16b, v30.16b
eor v20.16b, v5.16b, v6.16b
mvn v20.16b, v20.16b
eor v21.16b, v7.16b, v9.16b
orr v22.16b, v5.16b, v7.16b
eor v23.16b, v8.16b, v20.16b
and v24.16b, v6.16b, v9.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v5.16b, v9.16b
and v26.16b, v8.16b, v21.16b
and v27.16b, v7.16b, v23.16b
eor v28.16b, v8.16b, v24.16b
eor3 v29.16b, v6.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v7.16b, v26.16b, v31.16b
and v24.16b, v5.16b, v9.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v6.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v9.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v5.16b, v20.16b
mov v6.16b, v22.16b
mov v7.16b, v31.16b
mov v8.16b, v29.16b
mov v9.16b, v30.16b
eor v20.16b, v10.16b, v11.16b
mvn v20.16b, v20.16b
eor v21.16b, v12.16b, v14.16b
orr v22.16b, v10.16b, v12.16b
eor v23.16b, v13.16b, v20.16b
and v24.16b, v11.16b, v14.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v10.16b, v14.16b
and v26.16b, v13.16b, v21.16b
and v27.16b, v12.16b, v23.16b
eor v28.16b, v13.16b, v24.16b
eor3 v29.16b, v11.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v12.16b, v26.16b, v31.16b
and v24.16b, v10.16b, v14.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v11.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v14.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v10.16b, v20.16b
mov v11.16b, v22.16b
mov v12.16b, v31.16b
mov v13.16b, v29.16b
mov v14.16b, v30.16b
eor v20.16b, v15.16b, v16.16b
mvn v20.16b, v20.16b
eor v21.16b, v17.16b, v19.16b
orr v22.16b, v15.16b, v17.16b
eor v23.16b, v18.16b, v20.16b
and v24.16b, v16.16b, v19.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v15.16b, v19.16b
and v26.16b, v18.16b, v21.16b
and v27.16b, v17.16b, v23.16b
eor v28.16b, v18.16b, v24.16b
eor3 v29.16b, v16.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v17.16b, v26.16b, v31.16b
and v24.16b, v15.16b, v19.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v16.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v19.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v15.16b, v20.16b
mov v16.16b, v22.16b
mov v17.16b, v31.16b
mov v18.16b, v29.16b
mov v19.16b, v30.16b
eor v0.16b, v0.16b, v5.16b
eor v1.16b, v1.16b, v6.16b
eor v2.16b, v2.16b, v7.16b
eor v3.16b, v3.16b, v8.16b
eor v4.16b, v4.16b, v9.16b
eor v10.16b, v10.16b, v15.16b
eor v11.16b, v11.16b, v16.16b
eor v12.16b, v12.16b, v17.16b
eor v13.16b, v13.16b, v18.16b
eor v14.16b, v14.16b, v19.16b
eor v5.16b, v5.16b, v10.16b
eor v6.16b, v6.16b, v11.16b
eor v7.16b, v7.16b, v12.16b
eor v8.16b, v8.16b, v13.16b
eor v9.16b, v9.16b, v14.16b
eor v15.16b, v15.16b, v4.16b
eor v16.16b, v16.16b, v0.16b
eor3 v17.16b, v17.16b, v1.16b, v4.16b
eor v18.16b, v18.16b, v2.16b
eor v19.16b, v19.16b, v3.16b
eor v6.16b, v6.16b, v9.16b
eor v10.16b, v10.16b, v19.16b
eor v11.16b, v11.16b, v15.16b
eor3 v12.16b, v12.16b, v16.16b, v19.16b
eor v13.16b, v13.16b, v17.16b
eor v14.16b, v14.16b, v18.16b
eor v0.16b, v0.16b, v9.16b
eor v1.16b, v1.16b, v5.16b
eor v2.16b, v2.16b, v6.16b
eor v3.16b, v3.16b, v7.16b
eor v4.16b, v4.16b, v8.16b
eor v15.16b, v15.16b, v0.16b
eor v16.16b, v16.16b, v1.16b
eor v17.16b, v17.16b, v2.16b
eor v18.16b, v18.16b, v3.16b
eor v19.16b, v19.16b, v4.16b
eor v9.16b, v9.16b, v10.16b
eor v5.16b, v5.16b, v11.16b
eor v6.16b, v6.16b, v12.16b
eor v7.16b, v7.16b, v13.16b
eor v8.16b, v8.16b, v14.16b
eor v20.16b, v0.16b, v1.16b
mvn v20.16b, v20.16b
eor v21.16b, v2.16b, v4.16b
orr v22.16b, v0.16b, v2.16b
eor v23.16b, v3.16b, v20.16b
and v24.16b, v1.16b, v4.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v0.16b, v4.16b
and v26.16b, v3.16b, v21.16b
and v27.16b, v2.16b, v23.16b
eor v28.16b, v3.16b, v24.16b
eor3 v29.16b, v1.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v2.16b, v26.16b, v31.16b
and v24.16b, v0.16b, v4.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v1.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v4.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v0.16b, v20.16b
mov v1.16b, v22.16b
mov v2.16b, v31.16b
mov v3.16b, v29.16b
mov v4.16b, v30.16b
eor v20.16b, v9.16b, v5.16b
mvn v20.16b, v20.16b
eor v21.16b, v6.16b, v8.16b
orr v22.16b, v9.16b, v6.16b
eor v23.16b, v7.16b, v20.16b
and v24.16b, v5.16b, v8.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v9.16b, v8.16b
and v26.16b, v7.16b, v21.16b
and v27.16b, v6.16b, v23.16b
eor v28.16b, v7.16b, v24.16b
eor3 v29.16b, v5.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v6.16b, v26.16b, v31.16b
and v24.16b, v9.16b, v8.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v5.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v8.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v9.16b, v20.16b
mov v5.16b, v22.16b
mov v6.16b, v31.16b
mov v7.16b, v29.16b
mov v8.16b, v30.16b
eor v20.16b, v10.16b, v11.16b
mvn v20.16b, v20.16b
eor v21.16b, v12.16b, v14.16b
orr v22.16b, v10.16b, v12.16b
eor v23.16b, v13.16b, v20.16b
and v24.16b, v11.16b, v14.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v10.16b, v14.16b
and v26.16b, v13.16b, v21.16b
and v27.16b, v12.16b, v23.16b
eor v28.16b, v13.16b, v24.16b
eor3 v29.16b, v11.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v12.16b, v26.16b, v31.16b
and v24.16b, v10.16b, v14.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v11.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v14.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v10.16b, v20.16b
mov v11.16b, v22.16b
mov v12.16b, v31.16b
mov v13.16b, v29.16b
mov v14.16b, v30.16b
eor v20.16b, v15.16b, v16.16b
mvn v20.16b, v20.16b
eor v21.16b, v17.16b, v19.16b
orr v22.16b, v15.16b, v17.16b
eor v23.16b, v18.16b, v20.16b
and v24.16b, v16.16b, v19.16b
eor v24.16b, v24.16b, v21.16b
eor v25.16b, v15.16b, v19.16b
and v26.16b, v18.16b, v21.16b
and v27.16b, v17.16b, v23.16b
eor v28.16b, v18.16b, v24.16b
eor3 v29.16b, v16.16b, v22.16b, v26.16b
eor v30.16b, v28.16b, v27.16b
orr v31.16b, v25.16b, v23.16b
eor3 v31.16b, v17.16b, v26.16b, v31.16b
and v24.16b, v15.16b, v19.16b
eor v22.16b, v22.16b, v24.16b
orr v24.16b, v16.16b, v28.16b
eor v22.16b, v22.16b, v24.16b
and v25.16b, v25.16b, v20.16b
and v21.16b, v19.16b, v21.16b
eor3 v20.16b, v25.16b, v21.16b, v27.16b
mov v15.16b, v20.16b
mov v16.16b, v22.16b
mov v17.16b, v31.16b
mov v18.16b, v29.16b
mov v19.16b, v30.16b
shl v20.2d, v9.2d, #16
ushr v21.2d, v9.2d, #48
orr v9.16b, v20.16b, v21.16b
shl v20.2d, v5.2d, #16
ushr v21.2d, v5.2d, #48
orr v5.16b, v20.16b, v21.16b
shl v20.2d, v6.2d, #16
ushr v21.2d, v6.2d, #48
orr v6.16b, v20.16b, v21.16b
shl v20.2d, v7.2d, #16
ushr v21.2d, v7.2d, #48
orr v7.16b, v20.16b, v21.16b
shl v20.2d, v8.2d, #16
ushr v21.2d, v8.2d, #48
orr v8.16b, v20.16b, v21.16b
shl v20.2d, v10.2d, #32
ushr v21.2d, v10.2d, #32
orr v10.16b, v20.16b, v21.16b
shl v20.2d, v11.2d, #32
ushr v21.2d, v11.2d, #32
orr v11.16b, v20.16b, v21.16b
shl v20.2d, v12.2d, #32
ushr v21.2d, v12.2d, #32
orr v12.16b, v20.16b, v21.16b
shl v20.2d, v13.2d, #32
ushr v21.2d, v13.2d, #32
orr v13.16b, v20.16b, v21.16b
shl v20.2d, v14.2d, #32
ushr v21.2d, v14.2d, #32
orr v14.16b, v20.16b, v21.16b
shl v20.2d, v15.2d, #48
ushr v21.2d, v15.2d, #16
orr v15.16b, v20.16b, v21.16b
shl v20.2d, v16.2d, #48
ushr v21.2d, v16.2d, #16
orr v16.16b, v20.16b, v21.16b
shl v20.2d, v17.2d, #48
ushr v21.2d, v17.2d, #16
orr v17.16b, v20.16b, v21.16b
shl v20.2d, v18.2d, #48
ushr v21.2d, v18.2d, #16
orr v18.16b, v20.16b, v21.16b
shl v20.2d, v19.2d, #48
ushr v21.2d, v19.2d, #16
orr v19.16b, v20.16b, v21.16b
eor v0.16b, v0.16b, v9.16b
eor v1.16b, v1.16b, v5.16b
eor v2.16b, v2.16b, v6.16b
eor v3.16b, v3.16b, v7.16b
eor v4.16b, v4.16b, v8.16b
eor v10.16b, v10.16b, v15.16b
eor v11.16b, v11.16b, v16.16b
eor v12.16b, v12.16b, v17.16b
eor v13.16b, v13.16b, v18.16b
eor v14.16b, v14.16b, v19.16b
eor v9.16b, v9.16b, v10.16b
eor v5.16b, v5.16b, v11.16b
eor v6.16b, v6.16b, v12.16b
eor v7.16b, v7.16b, v13.16b
eor v8.16b, v8.16b, v14.16b
eor v15.16b, v15.16b, v4.16b
eor v16.16b, v16.16b, v0.16b
eor3 v17.16b, v17.16b, v1.16b, v4.16b
eor v18.16b, v18.16b, v2.16b
eor v19.16b, v19.16b, v3.16b
eor v5.16b, v5.16b, v8.16b
eor v10.16b, v10.16b, v19.16b
eor v11.16b, v11.16b, v15.16b
eor3 v12.16b, v12.16b, v16.16b, v19.16b
eor v13.16b, v13.16b, v17.16b
eor v14.16b, v14.16b, v18.16b
eor v0.16b, v0.16b, v8.16b
eor v1.16b, v1.16b, v9.16b
eor v2.16b, v2.16b, v5.16b
eor v3.16b, v3.16b, v6.16b
eor v4.16b, v4.16b, v7.16b
eor v15.16b, v15.16b, v0.16b
eor v16.16b, v16.16b, v1.16b
eor v17.16b, v17.16b, v2.16b
eor v18.16b, v18.16b, v3.16b
eor v19.16b, v19.16b, v4.16b
eor v8.16b, v8.16b, v10.16b
eor v9.16b, v9.16b, v11.16b
eor v5.16b, v5.16b, v12.16b
eor v6.16b, v6.16b, v13.16b
eor v7.16b, v7.16b, v14.16b
shl v20.2d, v8.2d, #48
ushr v21.2d, v8.2d, #16
orr v8.16b, v20.16b, v21.16b
shl v20.2d, v9.2d, #48
ushr v21.2d, v9.2d, #16
orr v9.16b, v20.16b, v21.16b
shl v20.2d, v5.2d, #48
ushr v21.2d, v5.2d, #16
orr v5.16b, v20.16b, v21.16b
shl v20.2d, v6.2d, #48
ushr v21.2d, v6.2d, #16
orr v6.16b, v20.16b, v21.16b
shl v20.2d, v7.2d, #48
ushr v21.2d, v7.2d, #16
orr v7.16b, v20.16b, v21.16b
shl v20.2d, v10.2d, #32
ushr v21.2d, v10.2d, #32
orr v10.16b, v20.16b, v21.16b
shl v20.2d, v11.2d, #32
ushr v21.2d, v11.2d, #32
orr v11.16b, v20.16b, v21.16b
shl v20.2d, v12.2d, #32
ushr v21.2d, v12.2d, #32
orr v12.16b, v20.16b, v21.16b
shl v20.2d, v13.2d, #32
ushr v21.2d, v13.2d, #32
orr v13.16b, v20.16b, v21.16b
shl v20.2d, v14.2d, #32
ushr v21.2d, v14.2d, #32
orr v14.16b, v20.16b, v21.16b
shl v20.2d, v15.2d, #16
ushr v21.2d, v15.2d, #48
orr v15.16b, v20.16b, v21.16b
shl v20.2d, v16.2d, #16
ushr v21.2d, v16.2d, #48
orr v16.16b, v20.16b, v21.16b
shl v20.2d, v17.2d, #16
ushr v21.2d, v17.2d, #48
orr v17.16b, v20.16b, v21.16b
shl v20.2d, v18.2d, #16
ushr v21.2d, v18.2d, #48
orr v18.16b, v20.16b, v21.16b
shl v20.2d, v19.2d, #16
ushr v21.2d, v19.2d, #48
orr v19.16b, v20.16b, v21.16b
ldr x6, [x3], #8
dup v20.2d, x6
eor v0.16b, v0.16b, v20.16b
mov v20.16b, v8.16b
mov v21.16b, v9.16b
mov v22.16b, v5.16b
mov v23.16b, v6.16b
mov v24.16b, v7.16b
mov v5.16b, v20.16b
mov v6.16b, v21.16b
mov v7.16b, v22.16b
mov v8.16b, v23.16b
mov v9.16b, v24.16b
add w0, w0, #1
cmp w0, w1
b.ge 8f
mov w5, #0
b 1b
8:
str d0, [x2, #0]
str d1, [x2, #8]
str d2, [x2, #16]
str d3, [x2, #24]
str d4, [x2, #32]
str d5, [x2, #40]
str d6, [x2, #48]
str d7, [x2, #56]
str d8, [x2, #64]
str d9, [x2, #72]
str d10, [x2, #80]
str d11, [x2, #88]
str d12, [x2, #96]
str d13, [x2, #104]
str d14, [x2, #112]
str d15, [x2, #120]
str d16, [x2, #128]
str d17, [x2, #136]
str d18, [x2, #144]
str d19, [x2, #152]
ldp d8, d9, [sp, #0]
ldp d10, d11, [sp, #16]
ldp d12, d13, [sp, #32]
ldp d14, d15, [sp, #48]
add sp, sp, #64
9:
ret
