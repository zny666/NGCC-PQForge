/* NIIKE-lv128 exact reference Montgomery schedule, radix52. */
.text
.p2align 4
.globl _pqf_niike128_mul
_pqf_niike128_mul:
sub sp, sp, #80
stp x19, x20, [sp]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
str x27, [sp, #64]
ldp x3, x4, [x1]
ldp x5, x6, [x1, #16]
ldr x7, [x1, #32]
ldp x8, x9, [x2]
ldp x10, x11, [x2, #16]
ldr x12, [x2, #32]
mov x13, #0
mov x14, #0
movz x19, #65527
movk x19, #64622, lsl #16
movk x19, #19846, lsl #32
movk x19, #12, lsl #48
movz x20, #22933
movk x20, #9974, lsl #16
movk x20, #10911, lsl #32
movk x20, #4, lsl #48
movz x21, #2294
movk x21, #1920, lsl #16
movk x21, #53786, lsl #32
movk x21, #8, lsl #48
movz x22, #24596
movk x22, #60887, lsl #16
movk x22, #7075, lsl #32
movk x22, #12, lsl #48
movz x23, #48576
movk x23, #49374, lsl #16
movk x23, #21457, lsl #32
movz x24, #36409
movk x24, #63906, lsl #16
movk x24, #42561, lsl #32
movk x24, #3, lsl #48
mul x15, x3, x8
umulh x16, x3, x8
adds x13, x13, x15
adc x14, x14, x16
mul x1, x13, x24
and x1, x1, #0xfffffffffffff
mul x15, x1, x19
umulh x16, x1, x19
adds x13, x13, x15
adc x14, x14, x16
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x3, x9
umulh x16, x3, x9
adds x13, x13, x15
adc x14, x14, x16
mul x15, x4, x8
umulh x16, x4, x8
adds x13, x13, x15
adc x14, x14, x16
mov x25, x1
mul x15, x25, x20
umulh x16, x25, x20
adds x13, x13, x15
adc x14, x14, x16
mul x2, x13, x24
and x2, x2, #0xfffffffffffff
mul x15, x2, x19
umulh x16, x2, x19
adds x13, x13, x15
adc x14, x14, x16
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x3, x10
umulh x16, x3, x10
adds x13, x13, x15
adc x14, x14, x16
mul x15, x4, x9
umulh x16, x4, x9
adds x13, x13, x15
adc x14, x14, x16
mul x15, x5, x8
umulh x16, x5, x8
adds x13, x13, x15
adc x14, x14, x16
mov x25, x1
mul x15, x25, x21
umulh x16, x25, x21
adds x13, x13, x15
adc x14, x14, x16
mov x25, x2
mul x15, x25, x20
umulh x16, x25, x20
adds x13, x13, x15
adc x14, x14, x16
mul x17, x13, x24
and x17, x17, #0xfffffffffffff
mul x15, x17, x19
umulh x16, x17, x19
adds x13, x13, x15
adc x14, x14, x16
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x3, x11
umulh x16, x3, x11
adds x13, x13, x15
adc x14, x14, x16
mul x15, x4, x10
umulh x16, x4, x10
adds x13, x13, x15
adc x14, x14, x16
mul x15, x5, x9
umulh x16, x5, x9
adds x13, x13, x15
adc x14, x14, x16
mul x15, x6, x8
umulh x16, x6, x8
adds x13, x13, x15
adc x14, x14, x16
mov x25, x1
mul x15, x25, x22
umulh x16, x25, x22
adds x13, x13, x15
adc x14, x14, x16
mov x25, x2
mul x15, x25, x21
umulh x16, x25, x21
adds x13, x13, x15
adc x14, x14, x16
mov x25, x17
mul x15, x25, x20
umulh x16, x25, x20
adds x13, x13, x15
adc x14, x14, x16
mul x26, x13, x24
and x26, x26, #0xfffffffffffff
mul x15, x26, x19
umulh x16, x26, x19
adds x13, x13, x15
adc x14, x14, x16
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x3, x12
umulh x16, x3, x12
adds x13, x13, x15
adc x14, x14, x16
mul x15, x4, x11
umulh x16, x4, x11
adds x13, x13, x15
adc x14, x14, x16
mul x15, x5, x10
umulh x16, x5, x10
adds x13, x13, x15
adc x14, x14, x16
mul x15, x6, x9
umulh x16, x6, x9
adds x13, x13, x15
adc x14, x14, x16
mul x15, x7, x8
umulh x16, x7, x8
adds x13, x13, x15
adc x14, x14, x16
mov x25, x1
mul x15, x25, x23
umulh x16, x25, x23
adds x13, x13, x15
adc x14, x14, x16
mov x25, x2
mul x15, x25, x22
umulh x16, x25, x22
adds x13, x13, x15
adc x14, x14, x16
mov x25, x17
mul x15, x25, x21
umulh x16, x25, x21
adds x13, x13, x15
adc x14, x14, x16
mov x25, x26
mul x15, x25, x20
umulh x16, x25, x20
adds x13, x13, x15
adc x14, x14, x16
mul x27, x13, x24
and x27, x27, #0xfffffffffffff
mul x15, x27, x19
umulh x16, x27, x19
adds x13, x13, x15
adc x14, x14, x16
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x4, x12
umulh x16, x4, x12
adds x13, x13, x15
adc x14, x14, x16
mul x15, x5, x11
umulh x16, x5, x11
adds x13, x13, x15
adc x14, x14, x16
mul x15, x6, x10
umulh x16, x6, x10
adds x13, x13, x15
adc x14, x14, x16
mul x15, x7, x9
umulh x16, x7, x9
adds x13, x13, x15
adc x14, x14, x16
mov x25, x2
mul x15, x25, x23
umulh x16, x25, x23
adds x13, x13, x15
adc x14, x14, x16
mov x25, x17
mul x15, x25, x22
umulh x16, x25, x22
adds x13, x13, x15
adc x14, x14, x16
mov x25, x26
mul x15, x25, x21
umulh x16, x25, x21
adds x13, x13, x15
adc x14, x14, x16
mov x25, x27
mul x15, x25, x20
umulh x16, x25, x20
adds x13, x13, x15
adc x14, x14, x16
and x15, x13, #0xfffffffffffff
str x15, [x0, #0]
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x5, x12
umulh x16, x5, x12
adds x13, x13, x15
adc x14, x14, x16
mul x15, x6, x11
umulh x16, x6, x11
adds x13, x13, x15
adc x14, x14, x16
mul x15, x7, x10
umulh x16, x7, x10
adds x13, x13, x15
adc x14, x14, x16
mov x25, x17
mul x15, x25, x23
umulh x16, x25, x23
adds x13, x13, x15
adc x14, x14, x16
mov x25, x26
mul x15, x25, x22
umulh x16, x25, x22
adds x13, x13, x15
adc x14, x14, x16
mov x25, x27
mul x15, x25, x21
umulh x16, x25, x21
adds x13, x13, x15
adc x14, x14, x16
and x15, x13, #0xfffffffffffff
str x15, [x0, #8]
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x6, x12
umulh x16, x6, x12
adds x13, x13, x15
adc x14, x14, x16
mul x15, x7, x11
umulh x16, x7, x11
adds x13, x13, x15
adc x14, x14, x16
mov x25, x26
mul x15, x25, x23
umulh x16, x25, x23
adds x13, x13, x15
adc x14, x14, x16
mov x25, x27
mul x15, x25, x22
umulh x16, x25, x22
adds x13, x13, x15
adc x14, x14, x16
and x15, x13, #0xfffffffffffff
str x15, [x0, #16]
extr x13, x14, x13, #52
lsr x14, x14, #52
mul x15, x7, x12
umulh x16, x7, x12
adds x13, x13, x15
adc x14, x14, x16
mov x25, x27
mul x15, x25, x23
umulh x16, x25, x23
adds x13, x13, x15
adc x14, x14, x16
and x15, x13, #0xfffffffffffff
str x15, [x0, #24]
extr x13, x14, x13, #52
lsr x14, x14, #52
str x13, [x0, #32]
ldp x19, x20, [sp]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldr x27, [sp, #64]
add sp, sp, #80
ret
