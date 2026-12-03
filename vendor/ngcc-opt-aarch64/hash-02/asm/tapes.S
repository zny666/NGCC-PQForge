#ifdef __APPLE__
#define FN _pqf_axis_block32
#else
#define FN pqf_axis_block32
#endif
.text
.p2align 4
.globl FN
FN:
sub sp, sp, #256
stp d8, d9, [sp, #192]
stp d10, d11, [sp, #208]
stp d12, d13, [sp, #224]
stp d14, d15, [sp, #240]
movi v31.2d, #0x00000000ffffffff
ldr x2, [x0, #0]
ins v12.d[0], x2
ldr x2, [x0, #8]
ins v12.d[1], x2
and v12.16b, v12.16b, v31.16b
ldr x2, [x0, #0]
lsr x2, x2, #12
ins v13.d[0], x2
ldr x2, [x0, #8]
lsr x2, x2, #12
ins v13.d[1], x2
and v13.16b, v13.16b, v31.16b
ldr x2, [x0, #0]
lsr x2, x2, #32
ins v14.d[0], x2
ldr x2, [x0, #8]
lsr x2, x2, #32
ins v14.d[1], x2
and v14.16b, v14.16b, v31.16b
ldr x2, [x0, #64]
lsr x2, x2, #32
ins v15.d[0], x2
ldr x2, [x0, #72]
lsr x2, x2, #32
ins v15.d[1], x2
and v15.16b, v15.16b, v31.16b
ldr x2, [x0, #64]
lsr x2, x2, #43
ldr x3, [x0, #128]
orr x2, x2, x3, lsl #21
ins v16.d[0], x2
ldr x2, [x0, #72]
lsr x2, x2, #43
ldr x3, [x0, #136]
orr x2, x2, x3, lsl #21
ins v16.d[1], x2
and v16.16b, v16.16b, v31.16b
ldr x2, [x0, #64]
lsr x2, x2, #61
ldr x3, [x0, #128]
orr x2, x2, x3, lsl #3
ins v17.d[0], x2
ldr x2, [x0, #72]
lsr x2, x2, #61
ldr x3, [x0, #136]
orr x2, x2, x3, lsl #3
ins v17.d[1], x2
and v17.16b, v17.16b, v31.16b
ldr w2, [x1, #0]
ldr w3, [x1, #4]
ins v18.d[0], x2
ins v18.d[1], x3
and v19.16b, v17.16b, v14.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v16.16b, v13.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v15.16b, v12.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #104]
lsr x2, x2, #32
ins v19.d[0], x2
ldr x2, [x0, #112]
lsr x2, x2, #32
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #40]
lsr x2, x2, #32
ins v20.d[0], x2
ldr x2, [x0, #48]
lsr x2, x2, #32
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #88]
lsr x2, x2, #61
ldr x3, [x0, #152]
orr x2, x2, x3, lsl #3
ins v19.d[0], x2
ldr x2, [x0, #96]
lsr x2, x2, #61
ldr x3, [x0, #160]
orr x2, x2, x3, lsl #3
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #24]
lsr x2, x2, #12
ins v20.d[0], x2
ldr x2, [x0, #32]
lsr x2, x2, #12
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #72]
lsr x2, x2, #43
ldr x3, [x0, #136]
orr x2, x2, x3, lsl #21
ins v19.d[0], x2
ldr x2, [x0, #80]
lsr x2, x2, #43
ldr x3, [x0, #144]
orr x2, x2, x3, lsl #21
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #8]
ins v20.d[0], x2
ldr x2, [x0, #16]
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #56]
lsr x2, x2, #11
ins v19.d[0], x2
ldr x2, [x0, #0]
lsr x2, x2, #12
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
eor v18.16b, v18.16b, v19.16b
eor v12.16b, v12.16b, v13.16b
eor v12.16b, v12.16b, v14.16b
eor v12.16b, v12.16b, v18.16b
eor v15.16b, v15.16b, v16.16b
eor v15.16b, v15.16b, v17.16b
eor v15.16b, v15.16b, v18.16b
ldr q0, [x0, #0]
ldr q1, [x0, #64]
ldr q2, [x0, #128]
ushr v3.2d, v0.2d, #32
shl v19.2d, v1.2d, #32
orr v3.16b, v3.16b, v19.16b
ushr v4.2d, v1.2d, #32
shl v19.2d, v2.2d, #32
orr v4.16b, v4.16b, v19.16b
ushr v5.2d, v2.2d, #32
shl v19.2d, v0.2d, #32
orr v5.16b, v5.16b, v19.16b
shl v19.2d, v15.2d, #58
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #43
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #34
eor v3.16b, v3.16b, v19.16b
str q3, [sp, #0]
ushr v19.2d, v15.2d, #6
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #21
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #30
eor v4.16b, v4.16b, v19.16b
str q4, [sp, #64]
shl v19.2d, v12.2d, #28
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #18
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #2
eor v5.16b, v5.16b, v19.16b
str q5, [sp, #128]
ldr x2, [x0, #16]
ins v12.d[0], x2
ldr x2, [x0, #24]
ins v12.d[1], x2
and v12.16b, v12.16b, v31.16b
ldr x2, [x0, #16]
lsr x2, x2, #12
ins v13.d[0], x2
ldr x2, [x0, #24]
lsr x2, x2, #12
ins v13.d[1], x2
and v13.16b, v13.16b, v31.16b
ldr x2, [x0, #16]
lsr x2, x2, #32
ins v14.d[0], x2
ldr x2, [x0, #24]
lsr x2, x2, #32
ins v14.d[1], x2
and v14.16b, v14.16b, v31.16b
ldr x2, [x0, #80]
lsr x2, x2, #32
ins v15.d[0], x2
ldr x2, [x0, #88]
lsr x2, x2, #32
ins v15.d[1], x2
and v15.16b, v15.16b, v31.16b
ldr x2, [x0, #80]
lsr x2, x2, #43
ldr x3, [x0, #144]
orr x2, x2, x3, lsl #21
ins v16.d[0], x2
ldr x2, [x0, #88]
lsr x2, x2, #43
ldr x3, [x0, #152]
orr x2, x2, x3, lsl #21
ins v16.d[1], x2
and v16.16b, v16.16b, v31.16b
ldr x2, [x0, #80]
lsr x2, x2, #61
ldr x3, [x0, #144]
orr x2, x2, x3, lsl #3
ins v17.d[0], x2
ldr x2, [x0, #88]
lsr x2, x2, #61
ldr x3, [x0, #152]
orr x2, x2, x3, lsl #3
ins v17.d[1], x2
and v17.16b, v17.16b, v31.16b
ldr w2, [x1, #8]
ldr w3, [x1, #12]
ins v18.d[0], x2
ins v18.d[1], x3
and v19.16b, v17.16b, v14.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v16.16b, v13.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v15.16b, v12.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #120]
lsr x2, x2, #32
ins v19.d[0], x2
ldr x2, [x0, #64]
lsr x2, x2, #33
ldr x3, [x0, #128]
orr x2, x2, x3, lsl #31
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #56]
lsr x2, x2, #32
ins v20.d[0], x2
ldr x2, [x0, #0]
lsr x2, x2, #33
ldr x3, [x0, #64]
orr x2, x2, x3, lsl #31
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #104]
lsr x2, x2, #61
ldr x3, [x0, #168]
orr x2, x2, x3, lsl #3
ins v19.d[0], x2
ldr x2, [x0, #112]
lsr x2, x2, #61
ldr x3, [x0, #176]
orr x2, x2, x3, lsl #3
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #40]
lsr x2, x2, #12
ins v20.d[0], x2
ldr x2, [x0, #48]
lsr x2, x2, #12
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #88]
lsr x2, x2, #43
ldr x3, [x0, #152]
orr x2, x2, x3, lsl #21
ins v19.d[0], x2
ldr x2, [x0, #96]
lsr x2, x2, #43
ldr x3, [x0, #160]
orr x2, x2, x3, lsl #21
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #24]
ins v20.d[0], x2
ldr x2, [x0, #32]
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #8]
lsr x2, x2, #12
ins v19.d[0], x2
ldr x2, [x0, #16]
lsr x2, x2, #12
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
eor v18.16b, v18.16b, v19.16b
eor v12.16b, v12.16b, v13.16b
eor v12.16b, v12.16b, v14.16b
eor v12.16b, v12.16b, v18.16b
eor v15.16b, v15.16b, v16.16b
eor v15.16b, v15.16b, v17.16b
eor v15.16b, v15.16b, v18.16b
ldr q0, [x0, #16]
ldr q1, [x0, #80]
ldr q2, [x0, #144]
ushr v3.2d, v0.2d, #32
shl v19.2d, v1.2d, #32
orr v3.16b, v3.16b, v19.16b
ushr v4.2d, v1.2d, #32
shl v19.2d, v2.2d, #32
orr v4.16b, v4.16b, v19.16b
ushr v5.2d, v2.2d, #32
shl v19.2d, v0.2d, #32
orr v5.16b, v5.16b, v19.16b
shl v19.2d, v15.2d, #58
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #43
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #34
eor v3.16b, v3.16b, v19.16b
str q3, [sp, #16]
ushr v19.2d, v15.2d, #6
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #21
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #30
eor v4.16b, v4.16b, v19.16b
str q4, [sp, #80]
shl v19.2d, v12.2d, #28
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #18
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #2
eor v5.16b, v5.16b, v19.16b
str q5, [sp, #144]
ldr x2, [x0, #32]
ins v12.d[0], x2
ldr x2, [x0, #40]
ins v12.d[1], x2
and v12.16b, v12.16b, v31.16b
ldr x2, [x0, #32]
lsr x2, x2, #12
ins v13.d[0], x2
ldr x2, [x0, #40]
lsr x2, x2, #12
ins v13.d[1], x2
and v13.16b, v13.16b, v31.16b
ldr x2, [x0, #32]
lsr x2, x2, #32
ins v14.d[0], x2
ldr x2, [x0, #40]
lsr x2, x2, #32
ins v14.d[1], x2
and v14.16b, v14.16b, v31.16b
ldr x2, [x0, #96]
lsr x2, x2, #32
ins v15.d[0], x2
ldr x2, [x0, #104]
lsr x2, x2, #32
ins v15.d[1], x2
and v15.16b, v15.16b, v31.16b
ldr x2, [x0, #96]
lsr x2, x2, #43
ldr x3, [x0, #160]
orr x2, x2, x3, lsl #21
ins v16.d[0], x2
ldr x2, [x0, #104]
lsr x2, x2, #43
ldr x3, [x0, #168]
orr x2, x2, x3, lsl #21
ins v16.d[1], x2
and v16.16b, v16.16b, v31.16b
ldr x2, [x0, #96]
lsr x2, x2, #61
ldr x3, [x0, #160]
orr x2, x2, x3, lsl #3
ins v17.d[0], x2
ldr x2, [x0, #104]
lsr x2, x2, #61
ldr x3, [x0, #168]
orr x2, x2, x3, lsl #3
ins v17.d[1], x2
and v17.16b, v17.16b, v31.16b
ldr w2, [x1, #16]
ldr w3, [x1, #20]
ins v18.d[0], x2
ins v18.d[1], x3
and v19.16b, v17.16b, v14.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v16.16b, v13.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v15.16b, v12.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #72]
lsr x2, x2, #33
ldr x3, [x0, #136]
orr x2, x2, x3, lsl #31
ins v19.d[0], x2
ldr x2, [x0, #80]
lsr x2, x2, #33
ldr x3, [x0, #144]
orr x2, x2, x3, lsl #31
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #8]
lsr x2, x2, #33
ldr x3, [x0, #72]
orr x2, x2, x3, lsl #31
ins v20.d[0], x2
ldr x2, [x0, #16]
lsr x2, x2, #33
ldr x3, [x0, #80]
orr x2, x2, x3, lsl #31
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #120]
lsr x2, x2, #61
ldr x3, [x0, #184]
orr x2, x2, x3, lsl #3
ins v19.d[0], x2
ldr x2, [x0, #64]
lsr x2, x2, #62
ldr x3, [x0, #128]
orr x2, x2, x3, lsl #2
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #56]
lsr x2, x2, #12
ins v20.d[0], x2
ldr x2, [x0, #0]
lsr x2, x2, #13
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #104]
lsr x2, x2, #43
ldr x3, [x0, #168]
orr x2, x2, x3, lsl #21
ins v19.d[0], x2
ldr x2, [x0, #112]
lsr x2, x2, #43
ldr x3, [x0, #176]
orr x2, x2, x3, lsl #21
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #40]
ins v20.d[0], x2
ldr x2, [x0, #48]
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #24]
lsr x2, x2, #12
ins v19.d[0], x2
ldr x2, [x0, #32]
lsr x2, x2, #12
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
eor v18.16b, v18.16b, v19.16b
eor v12.16b, v12.16b, v13.16b
eor v12.16b, v12.16b, v14.16b
eor v12.16b, v12.16b, v18.16b
eor v15.16b, v15.16b, v16.16b
eor v15.16b, v15.16b, v17.16b
eor v15.16b, v15.16b, v18.16b
ldr q0, [x0, #32]
ldr q1, [x0, #96]
ldr q2, [x0, #160]
ushr v3.2d, v0.2d, #32
shl v19.2d, v1.2d, #32
orr v3.16b, v3.16b, v19.16b
ushr v4.2d, v1.2d, #32
shl v19.2d, v2.2d, #32
orr v4.16b, v4.16b, v19.16b
ushr v5.2d, v2.2d, #32
shl v19.2d, v0.2d, #32
orr v5.16b, v5.16b, v19.16b
shl v19.2d, v15.2d, #58
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #43
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #34
eor v3.16b, v3.16b, v19.16b
str q3, [sp, #32]
ushr v19.2d, v15.2d, #6
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #21
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #30
eor v4.16b, v4.16b, v19.16b
str q4, [sp, #96]
shl v19.2d, v12.2d, #28
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #18
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #2
eor v5.16b, v5.16b, v19.16b
str q5, [sp, #160]
ldr x2, [x0, #48]
ins v12.d[0], x2
ldr x2, [x0, #56]
ins v12.d[1], x2
and v12.16b, v12.16b, v31.16b
ldr x2, [x0, #48]
lsr x2, x2, #12
ins v13.d[0], x2
ldr x2, [x0, #56]
lsr x2, x2, #12
ins v13.d[1], x2
and v13.16b, v13.16b, v31.16b
ldr x2, [x0, #48]
lsr x2, x2, #32
ins v14.d[0], x2
ldr x2, [x0, #56]
lsr x2, x2, #32
ins v14.d[1], x2
and v14.16b, v14.16b, v31.16b
ldr x2, [x0, #112]
lsr x2, x2, #32
ins v15.d[0], x2
ldr x2, [x0, #120]
lsr x2, x2, #32
ins v15.d[1], x2
and v15.16b, v15.16b, v31.16b
ldr x2, [x0, #112]
lsr x2, x2, #43
ldr x3, [x0, #176]
orr x2, x2, x3, lsl #21
ins v16.d[0], x2
ldr x2, [x0, #120]
lsr x2, x2, #43
ldr x3, [x0, #184]
orr x2, x2, x3, lsl #21
ins v16.d[1], x2
and v16.16b, v16.16b, v31.16b
ldr x2, [x0, #112]
lsr x2, x2, #61
ldr x3, [x0, #176]
orr x2, x2, x3, lsl #3
ins v17.d[0], x2
ldr x2, [x0, #120]
lsr x2, x2, #61
ldr x3, [x0, #184]
orr x2, x2, x3, lsl #3
ins v17.d[1], x2
and v17.16b, v17.16b, v31.16b
ldr w2, [x1, #24]
ldr w3, [x1, #28]
ins v18.d[0], x2
ins v18.d[1], x3
and v19.16b, v17.16b, v14.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v16.16b, v13.16b
eor v18.16b, v18.16b, v19.16b
and v19.16b, v15.16b, v12.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #88]
lsr x2, x2, #33
ldr x3, [x0, #152]
orr x2, x2, x3, lsl #31
ins v19.d[0], x2
ldr x2, [x0, #96]
lsr x2, x2, #33
ldr x3, [x0, #160]
orr x2, x2, x3, lsl #31
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #24]
lsr x2, x2, #33
ldr x3, [x0, #88]
orr x2, x2, x3, lsl #31
ins v20.d[0], x2
ldr x2, [x0, #32]
lsr x2, x2, #33
ldr x3, [x0, #96]
orr x2, x2, x3, lsl #31
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #72]
lsr x2, x2, #62
ldr x3, [x0, #136]
orr x2, x2, x3, lsl #2
ins v19.d[0], x2
ldr x2, [x0, #80]
lsr x2, x2, #62
ldr x3, [x0, #144]
orr x2, x2, x3, lsl #2
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #8]
lsr x2, x2, #13
ins v20.d[0], x2
ldr x2, [x0, #16]
lsr x2, x2, #13
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #120]
lsr x2, x2, #43
ldr x3, [x0, #184]
orr x2, x2, x3, lsl #21
ins v19.d[0], x2
ldr x2, [x0, #64]
lsr x2, x2, #44
ldr x3, [x0, #128]
orr x2, x2, x3, lsl #20
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
ldr x2, [x0, #56]
ins v20.d[0], x2
ldr x2, [x0, #0]
lsr x2, x2, #1
ins v20.d[1], x2
and v20.16b, v20.16b, v31.16b
and v19.16b, v19.16b, v20.16b
eor v18.16b, v18.16b, v19.16b
ldr x2, [x0, #40]
lsr x2, x2, #12
ins v19.d[0], x2
ldr x2, [x0, #48]
lsr x2, x2, #12
ins v19.d[1], x2
and v19.16b, v19.16b, v31.16b
eor v18.16b, v18.16b, v19.16b
eor v12.16b, v12.16b, v13.16b
eor v12.16b, v12.16b, v14.16b
eor v12.16b, v12.16b, v18.16b
eor v15.16b, v15.16b, v16.16b
eor v15.16b, v15.16b, v17.16b
eor v15.16b, v15.16b, v18.16b
ldr q0, [x0, #48]
ldr q1, [x0, #112]
ldr q2, [x0, #176]
ushr v3.2d, v0.2d, #32
shl v19.2d, v1.2d, #32
orr v3.16b, v3.16b, v19.16b
ushr v4.2d, v1.2d, #32
shl v19.2d, v2.2d, #32
orr v4.16b, v4.16b, v19.16b
ushr v5.2d, v2.2d, #32
shl v19.2d, v0.2d, #32
orr v5.16b, v5.16b, v19.16b
shl v19.2d, v15.2d, #58
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #43
eor v3.16b, v3.16b, v19.16b
shl v19.2d, v15.2d, #34
eor v3.16b, v3.16b, v19.16b
str q3, [sp, #48]
ushr v19.2d, v15.2d, #6
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #21
eor v4.16b, v4.16b, v19.16b
ushr v19.2d, v15.2d, #30
eor v4.16b, v4.16b, v19.16b
str q4, [sp, #112]
shl v19.2d, v12.2d, #28
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #18
eor v5.16b, v5.16b, v19.16b
shl v19.2d, v12.2d, #2
eor v5.16b, v5.16b, v19.16b
str q5, [sp, #176]
ldr q0, [sp, #0]
str q0, [x0, #0]
ldr q0, [sp, #16]
str q0, [x0, #16]
ldr q0, [sp, #32]
str q0, [x0, #32]
ldr q0, [sp, #48]
str q0, [x0, #48]
ldr q0, [sp, #64]
str q0, [x0, #64]
ldr q0, [sp, #80]
str q0, [x0, #80]
ldr q0, [sp, #96]
str q0, [x0, #96]
ldr q0, [sp, #112]
str q0, [x0, #112]
ldr q0, [sp, #128]
str q0, [x0, #128]
ldr q0, [sp, #144]
str q0, [x0, #144]
ldr q0, [sp, #160]
str q0, [x0, #160]
ldr q0, [sp, #176]
str q0, [x0, #176]
ldp d8, d9, [sp, #192]
ldp d10, d11, [sp, #208]
ldp d12, d13, [sp, #224]
ldp d14, d15, [sp, #240]
add sp, sp, #256
ret
