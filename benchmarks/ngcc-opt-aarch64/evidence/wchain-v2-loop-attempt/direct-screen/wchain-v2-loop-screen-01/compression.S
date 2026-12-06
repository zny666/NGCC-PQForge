#ifdef __APPLE__
#define F _pqf_wchain_v2_neon
#else
#define F pqf_wchain_v2_neon
#endif
.text
.p2align 4
.globl F
F:
sub sp, sp, #304
str d8, [sp, #288]
ldr d25, [x2, #0]
ldr x4, [x2, #72]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #0]
ldr d25, [x2, #8]
ldr x4, [x2, #80]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #16]
ldr d25, [x2, #16]
ldr x4, [x2, #88]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #32]
ldr d25, [x2, #24]
ldr x4, [x2, #96]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #48]
ldr d25, [x2, #32]
ldr x4, [x2, #104]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #64]
ldr d25, [x2, #40]
ldr x4, [x2, #112]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #80]
ldr d25, [x2, #48]
ldr x4, [x2, #120]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #96]
ldr d25, [x2, #56]
ldr x4, [x2, #128]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #112]
ldr d25, [x2, #64]
ldr x4, [x2, #136]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #128]
ldr d25, [x2, #144]
ldr x4, [x2, #216]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #144]
ldr d25, [x2, #152]
ldr x4, [x2, #224]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #160]
ldr d25, [x2, #160]
ldr x4, [x2, #232]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #176]
ldr d25, [x2, #168]
ldr x4, [x2, #240]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #192]
ldr d25, [x2, #176]
ldr x4, [x2, #248]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #208]
ldr d25, [x2, #184]
ldr x4, [x2, #256]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #224]
ldr d25, [x2, #192]
ldr x4, [x2, #264]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #240]
ldr d25, [x2, #200]
ldr x4, [x2, #272]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #256]
ldr d25, [x2, #208]
ldr x4, [x2, #280]
ins v25.d[1], x4
rev64 v25.16b, v25.16b
str q25, [sp, #272]
ldr d0, [x1, #0]
ldr x4, [x1, #72]
ins v0.d[1], x4
ldr d1, [x1, #8]
ldr x4, [x1, #80]
ins v1.d[1], x4
ldr d2, [x1, #16]
ldr x4, [x1, #88]
ins v2.d[1], x4
ldr d3, [x1, #24]
ldr x4, [x1, #96]
ins v3.d[1], x4
ldr d4, [x1, #32]
ldr x4, [x1, #104]
ins v4.d[1], x4
ldr d5, [x1, #40]
ldr x4, [x1, #112]
ins v5.d[1], x4
ldr d6, [x1, #48]
ldr x4, [x1, #120]
ins v6.d[1], x4
ldr d7, [x1, #56]
ldr x4, [x1, #128]
ins v7.d[1], x4
ldr d8, [x1, #64]
ldr x4, [x1, #136]
ins v8.d[1], x4
adr x5, L_v2_constants
mov w6, #24
mov x7, sp
add x8, sp, #144
L_v2_round:
cmp w6, #24
b.eq L_v2_first
cmp w6, #23
b.eq L_v2_second
ldr q25, [x8, #0]
mov v16.16b, v25.16b
ldr q25, [x8, #16]
shl v17.2d, v25.2d, #1
sri v17.2d, v25.2d, #63
ldr q25, [x8, #32]
shl v18.2d, v25.2d, #10
sri v18.2d, v25.2d, #54
ldr q25, [x8, #48]
shl v19.2d, v25.2d, #20
sri v19.2d, v25.2d, #44
ldr q25, [x8, #64]
shl v20.2d, v25.2d, #25
sri v20.2d, v25.2d, #39
ldr q25, [x8, #80]
shl v21.2d, v25.2d, #32
sri v21.2d, v25.2d, #32
ldr q25, [x8, #96]
shl v22.2d, v25.2d, #41
sri v22.2d, v25.2d, #23
ldr q25, [x8, #112]
shl v23.2d, v25.2d, #46
sri v23.2d, v25.2d, #18
ldr q25, [x8, #128]
shl v24.2d, v25.2d, #50
sri v24.2d, v25.2d, #14
orn v25.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v16.16b
ldr q26, [x7, #0]
eor v25.16b, v25.16b, v26.16b
eor v0.16b, v0.16b, v25.16b
str q25, [x7, #0]
orn v25.16b, v18.16b, v19.16b
eor v25.16b, v25.16b, v17.16b
ldr q26, [x7, #16]
eor v25.16b, v25.16b, v26.16b
eor v1.16b, v1.16b, v25.16b
str q25, [x7, #16]
orn v25.16b, v19.16b, v20.16b
eor v25.16b, v25.16b, v18.16b
ldr q26, [x7, #32]
eor v25.16b, v25.16b, v26.16b
eor v2.16b, v2.16b, v25.16b
str q25, [x7, #32]
orn v25.16b, v20.16b, v21.16b
eor v25.16b, v25.16b, v19.16b
ldr q26, [x7, #48]
eor v25.16b, v25.16b, v26.16b
eor v3.16b, v3.16b, v25.16b
str q25, [x7, #48]
orn v25.16b, v21.16b, v22.16b
eor v25.16b, v25.16b, v20.16b
ldr q26, [x7, #64]
eor v25.16b, v25.16b, v26.16b
eor v4.16b, v4.16b, v25.16b
str q25, [x7, #64]
orn v25.16b, v22.16b, v23.16b
eor v25.16b, v25.16b, v21.16b
ldr q26, [x7, #80]
eor v25.16b, v25.16b, v26.16b
eor v5.16b, v5.16b, v25.16b
str q25, [x7, #80]
orn v25.16b, v23.16b, v24.16b
eor v25.16b, v25.16b, v22.16b
ldr q26, [x7, #96]
eor v25.16b, v25.16b, v26.16b
eor v6.16b, v6.16b, v25.16b
str q25, [x7, #96]
orn v25.16b, v24.16b, v16.16b
eor v25.16b, v25.16b, v23.16b
ldr q26, [x7, #112]
eor v25.16b, v25.16b, v26.16b
eor v7.16b, v7.16b, v25.16b
str q25, [x7, #112]
orn v25.16b, v16.16b, v17.16b
eor v25.16b, v25.16b, v24.16b
ldr q26, [x7, #128]
eor v25.16b, v25.16b, v26.16b
eor v8.16b, v8.16b, v25.16b
str q25, [x7, #128]
mov x4, x7
mov x7, x8
mov x8, x4
b L_v2_core
L_v2_first:
mov x4, x7
b L_v2_inject
L_v2_second:
mov x4, x8
L_v2_inject:
ldr q25, [x4, #0]
eor v0.16b, v0.16b, v25.16b
ldr q25, [x4, #16]
eor v1.16b, v1.16b, v25.16b
ldr q25, [x4, #32]
eor v2.16b, v2.16b, v25.16b
ldr q25, [x4, #48]
eor v3.16b, v3.16b, v25.16b
ldr q25, [x4, #64]
eor v4.16b, v4.16b, v25.16b
ldr q25, [x4, #80]
eor v5.16b, v5.16b, v25.16b
ldr q25, [x4, #96]
eor v6.16b, v6.16b, v25.16b
ldr q25, [x4, #112]
eor v7.16b, v7.16b, v25.16b
ldr q25, [x4, #128]
eor v8.16b, v8.16b, v25.16b
L_v2_core:
ldrh w4, [x5], #2
dup v25.2d, x4
lsl x4, x4, #9
ins v25.d[1], x4
eor v0.16b, v0.16b, v25.16b
shl v26.2d, v25.2d, #1
eor v1.16b, v1.16b, v26.16b
shl v26.2d, v25.2d, #2
eor v2.16b, v2.16b, v26.16b
shl v26.2d, v25.2d, #3
eor v3.16b, v3.16b, v26.16b
shl v26.2d, v25.2d, #4
eor v4.16b, v4.16b, v26.16b
shl v26.2d, v25.2d, #5
eor v5.16b, v5.16b, v26.16b
shl v26.2d, v25.2d, #6
eor v6.16b, v6.16b, v26.16b
shl v26.2d, v25.2d, #7
eor v7.16b, v7.16b, v26.16b
shl v26.2d, v25.2d, #8
eor v8.16b, v8.16b, v26.16b
orn v16.16b, v1.16b, v2.16b
eor v16.16b, v16.16b, v0.16b
orn v17.16b, v2.16b, v3.16b
eor v17.16b, v17.16b, v1.16b
orn v18.16b, v3.16b, v4.16b
eor v18.16b, v18.16b, v2.16b
orn v19.16b, v4.16b, v5.16b
eor v19.16b, v19.16b, v3.16b
orn v20.16b, v5.16b, v6.16b
eor v20.16b, v20.16b, v4.16b
orn v21.16b, v6.16b, v7.16b
eor v21.16b, v21.16b, v5.16b
orn v22.16b, v7.16b, v8.16b
eor v22.16b, v22.16b, v6.16b
orn v23.16b, v8.16b, v0.16b
eor v23.16b, v23.16b, v7.16b
orn v24.16b, v0.16b, v1.16b
eor v24.16b, v24.16b, v8.16b
ext v16.16b, v16.16b, v16.16b, #8
ext v19.16b, v19.16b, v19.16b, #8
ext v20.16b, v20.16b, v20.16b, #8
ext v22.16b, v22.16b, v22.16b, #8
ext v23.16b, v23.16b, v23.16b, #8
shl v0.2d, v16.2d, #5
sri v0.2d, v16.2d, #59
shl v25.2d, v19.2d, #22
sri v25.2d, v19.2d, #42
eor v0.16b, v0.16b, v25.16b
shl v25.2d, v24.2d, #3
sri v25.2d, v24.2d, #61
eor v0.16b, v0.16b, v25.16b
shl v25.2d, v20.2d, #28
sri v25.2d, v20.2d, #36
eor v0.16b, v0.16b, v25.16b
shl v25.2d, v17.2d, #27
sri v25.2d, v17.2d, #37
eor v0.16b, v0.16b, v25.16b
umov x4, v0.d[1]
ror x4, x4, #53
ins v0.d[1], x4
shl v1.2d, v19.2d, #39
sri v1.2d, v19.2d, #25
shl v25.2d, v24.2d, #59
sri v25.2d, v24.2d, #5
eor v1.16b, v1.16b, v25.16b
shl v25.2d, v20.2d, #45
sri v25.2d, v20.2d, #19
eor v1.16b, v1.16b, v25.16b
shl v25.2d, v23.2d, #3
sri v25.2d, v23.2d, #61
eor v1.16b, v1.16b, v25.16b
shl v25.2d, v21.2d, #9
sri v25.2d, v21.2d, #55
eor v1.16b, v1.16b, v25.16b
umov x4, v1.d[1]
ror x4, x4, #43
ins v1.d[1], x4
shl v2.2d, v24.2d, #54
sri v2.2d, v24.2d, #10
shl v25.2d, v20.2d, #6
sri v25.2d, v20.2d, #58
eor v2.16b, v2.16b, v25.16b
shl v25.2d, v23.2d, #20
sri v25.2d, v23.2d, #44
eor v2.16b, v2.16b, v25.16b
shl v25.2d, v18.2d, #8
sri v25.2d, v18.2d, #56
eor v2.16b, v2.16b, v25.16b
shl v25.2d, v16.2d, #48
sri v25.2d, v16.2d, #16
eor v2.16b, v2.16b, v25.16b
umov x4, v2.d[1]
ror x4, x4, #45
ins v2.d[1], x4
mov v3.16b, v20.16b
shl v25.2d, v23.2d, #57
sri v25.2d, v23.2d, #7
eor v3.16b, v3.16b, v25.16b
shl v25.2d, v18.2d, #55
sri v25.2d, v18.2d, #9
eor v3.16b, v3.16b, v25.16b
shl v25.2d, v22.2d, #46
sri v25.2d, v22.2d, #18
eor v3.16b, v3.16b, v25.16b
shl v25.2d, v19.2d, #28
sri v25.2d, v19.2d, #36
eor v3.16b, v3.16b, v25.16b
umov x4, v3.d[1]
ror x4, x4, #43
ins v3.d[1], x4
shl v4.2d, v23.2d, #61
sri v4.2d, v23.2d, #3
shl v25.2d, v18.2d, #38
sri v25.2d, v18.2d, #26
eor v4.16b, v4.16b, v25.16b
mov v25.16b, v22.16b
eor v4.16b, v4.16b, v25.16b
shl v25.2d, v17.2d, #44
sri v25.2d, v17.2d, #20
eor v4.16b, v4.16b, v25.16b
shl v25.2d, v24.2d, #52
sri v25.2d, v24.2d, #12
eor v4.16b, v4.16b, v25.16b
umov x4, v4.d[1]
ror x4, x4, #21
ins v4.d[1], x4
shl v5.2d, v18.2d, #29
sri v5.2d, v18.2d, #35
shl v25.2d, v22.2d, #10
sri v25.2d, v22.2d, #54
eor v5.16b, v5.16b, v25.16b
shl v25.2d, v17.2d, #37
sri v25.2d, v17.2d, #27
eor v5.16b, v5.16b, v25.16b
shl v25.2d, v21.2d, #19
sri v25.2d, v21.2d, #45
eor v5.16b, v5.16b, v25.16b
shl v25.2d, v20.2d, #7
sri v25.2d, v20.2d, #57
eor v5.16b, v5.16b, v25.16b
umov x4, v5.d[1]
ror x4, x4, #59
ins v5.d[1], x4
shl v6.2d, v22.2d, #56
sri v6.2d, v22.2d, #8
shl v25.2d, v17.2d, #5
sri v25.2d, v17.2d, #59
eor v6.16b, v6.16b, v25.16b
shl v25.2d, v21.2d, #50
sri v25.2d, v21.2d, #14
eor v6.16b, v6.16b, v25.16b
shl v25.2d, v16.2d, #27
sri v25.2d, v16.2d, #37
eor v6.16b, v6.16b, v25.16b
shl v25.2d, v23.2d, #13
sri v25.2d, v23.2d, #51
eor v6.16b, v6.16b, v25.16b
umov x4, v6.d[1]
ror x4, x4, #61
ins v6.d[1], x4
shl v7.2d, v17.2d, #40
sri v7.2d, v17.2d, #24
shl v25.2d, v21.2d, #10
sri v25.2d, v21.2d, #54
eor v7.16b, v7.16b, v25.16b
shl v25.2d, v16.2d, #11
sri v25.2d, v16.2d, #53
eor v7.16b, v7.16b, v25.16b
shl v25.2d, v19.2d, #54
sri v25.2d, v19.2d, #10
eor v7.16b, v7.16b, v25.16b
shl v25.2d, v18.2d, #14
sri v25.2d, v18.2d, #50
eor v7.16b, v7.16b, v25.16b
umov x4, v7.d[1]
ror x4, x4, #54
ins v7.d[1], x4
shl v8.2d, v21.2d, #3
sri v8.2d, v21.2d, #61
shl v25.2d, v16.2d, #38
sri v25.2d, v16.2d, #26
eor v8.16b, v8.16b, v25.16b
shl v25.2d, v19.2d, #36
sri v25.2d, v19.2d, #28
eor v8.16b, v8.16b, v25.16b
shl v25.2d, v24.2d, #17
sri v25.2d, v24.2d, #47
eor v8.16b, v8.16b, v25.16b
shl v25.2d, v22.2d, #13
sri v25.2d, v22.2d, #51
eor v8.16b, v8.16b, v25.16b
umov x4, v8.d[1]
ror x4, x4, #59
ins v8.d[1], x4
subs w6, w6, #1
b.ne L_v2_round
ldr q25, [x8, #0]
mov v16.16b, v25.16b
ldr q25, [x8, #16]
shl v17.2d, v25.2d, #1
sri v17.2d, v25.2d, #63
ldr q25, [x8, #32]
shl v18.2d, v25.2d, #10
sri v18.2d, v25.2d, #54
ldr q25, [x8, #48]
shl v19.2d, v25.2d, #20
sri v19.2d, v25.2d, #44
ldr q25, [x8, #64]
shl v20.2d, v25.2d, #25
sri v20.2d, v25.2d, #39
ldr q25, [x8, #80]
shl v21.2d, v25.2d, #32
sri v21.2d, v25.2d, #32
ldr q25, [x8, #96]
shl v22.2d, v25.2d, #41
sri v22.2d, v25.2d, #23
ldr q25, [x8, #112]
shl v23.2d, v25.2d, #46
sri v23.2d, v25.2d, #18
ldr q25, [x8, #128]
shl v24.2d, v25.2d, #50
sri v24.2d, v25.2d, #14
orn v25.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v16.16b
ldr q26, [x7, #0]
eor v25.16b, v25.16b, v26.16b
eor v0.16b, v0.16b, v25.16b
orn v25.16b, v18.16b, v19.16b
eor v25.16b, v25.16b, v17.16b
ldr q26, [x7, #16]
eor v25.16b, v25.16b, v26.16b
eor v1.16b, v1.16b, v25.16b
orn v25.16b, v19.16b, v20.16b
eor v25.16b, v25.16b, v18.16b
ldr q26, [x7, #32]
eor v25.16b, v25.16b, v26.16b
eor v2.16b, v2.16b, v25.16b
orn v25.16b, v20.16b, v21.16b
eor v25.16b, v25.16b, v19.16b
ldr q26, [x7, #48]
eor v25.16b, v25.16b, v26.16b
eor v3.16b, v3.16b, v25.16b
orn v25.16b, v21.16b, v22.16b
eor v25.16b, v25.16b, v20.16b
ldr q26, [x7, #64]
eor v25.16b, v25.16b, v26.16b
eor v4.16b, v4.16b, v25.16b
orn v25.16b, v22.16b, v23.16b
eor v25.16b, v25.16b, v21.16b
ldr q26, [x7, #80]
eor v25.16b, v25.16b, v26.16b
eor v5.16b, v5.16b, v25.16b
orn v25.16b, v23.16b, v24.16b
eor v25.16b, v25.16b, v22.16b
ldr q26, [x7, #96]
eor v25.16b, v25.16b, v26.16b
eor v6.16b, v6.16b, v25.16b
orn v25.16b, v24.16b, v16.16b
eor v25.16b, v25.16b, v23.16b
ldr q26, [x7, #112]
eor v25.16b, v25.16b, v26.16b
eor v7.16b, v7.16b, v25.16b
orn v25.16b, v16.16b, v17.16b
eor v25.16b, v25.16b, v24.16b
ldr q26, [x7, #128]
eor v25.16b, v25.16b, v26.16b
eor v8.16b, v8.16b, v25.16b
ldr d25, [x1, #0]
ldr x4, [x1, #72]
ins v25.d[1], x4
eor v0.16b, v0.16b, v25.16b
ldr d25, [x1, #8]
ldr x4, [x1, #80]
ins v25.d[1], x4
eor v1.16b, v1.16b, v25.16b
ldr d25, [x1, #16]
ldr x4, [x1, #88]
ins v25.d[1], x4
eor v2.16b, v2.16b, v25.16b
ldr d25, [x1, #24]
ldr x4, [x1, #96]
ins v25.d[1], x4
eor v3.16b, v3.16b, v25.16b
ldr d25, [x1, #32]
ldr x4, [x1, #104]
ins v25.d[1], x4
eor v4.16b, v4.16b, v25.16b
ldr d25, [x1, #40]
ldr x4, [x1, #112]
ins v25.d[1], x4
eor v5.16b, v5.16b, v25.16b
ldr d25, [x1, #48]
ldr x4, [x1, #120]
ins v25.d[1], x4
eor v6.16b, v6.16b, v25.16b
ldr d25, [x1, #56]
ldr x4, [x1, #128]
ins v25.d[1], x4
eor v7.16b, v7.16b, v25.16b
ldr d25, [x1, #64]
ldr x4, [x1, #136]
ins v25.d[1], x4
eor v8.16b, v8.16b, v25.16b
str d0, [x0, #0]
umov x4, v0.d[1]
str x4, [x0, #72]
str d1, [x0, #8]
umov x4, v1.d[1]
str x4, [x0, #80]
str d2, [x0, #16]
umov x4, v2.d[1]
str x4, [x0, #88]
str d3, [x0, #24]
umov x4, v3.d[1]
str x4, [x0, #96]
str d4, [x0, #32]
umov x4, v4.d[1]
str x4, [x0, #104]
str d5, [x0, #40]
umov x4, v5.d[1]
str x4, [x0, #112]
str d6, [x0, #48]
umov x4, v6.d[1]
str x4, [x0, #120]
str d7, [x0, #56]
umov x4, v7.d[1]
str x4, [x0, #128]
str d8, [x0, #64]
umov x4, v8.d[1]
str x4, [x0, #136]
ldr d8, [sp, #288]
add sp, sp, #304
ret
.p2align 1
L_v2_constants:
.hword 0x243f,0x6a88,0x85a3,0x8d3,0x1319,0x8a2e,0x370,0x7344,0xa409,0x3822,0x299f,0x31d0,0x82e,0xfa98,0xec4e,0x6c89,0x4528,0x21e6,0x38d0,0x1377,0xbe54,0x66cf,0x34e9,0xc6c
