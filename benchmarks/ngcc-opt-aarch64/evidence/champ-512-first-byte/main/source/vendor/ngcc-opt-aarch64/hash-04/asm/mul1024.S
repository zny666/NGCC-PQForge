#ifdef __APPLE__
#define FN _pqf_champ_mul1024
#else
#define FN pqf_champ_mul1024
#endif
.text
.p2align 4
.globl FN
FN:
sub sp, sp, #128
str xzr, [sp, #0]
str xzr, [sp, #8]
str xzr, [sp, #16]
str xzr, [sp, #24]
str xzr, [sp, #32]
str xzr, [sp, #40]
str xzr, [sp, #48]
str xzr, [sp, #56]
ldr x3, [x1, #0]
mov x4, #0
ldr x5, [x2, #0]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #0]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #0]
ldr x5, [x2, #8]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #8]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #8]
ldr x5, [x2, #16]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #16]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #16]
ldr x5, [x2, #24]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #24]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #24]
str x4, [sp, #32]
ldr x3, [x1, #8]
mov x4, #0
ldr x5, [x2, #0]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #8]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #8]
ldr x5, [x2, #8]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #16]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #16]
ldr x5, [x2, #16]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #24]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #24]
ldr x5, [x2, #24]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #32]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #32]
str x4, [sp, #40]
ldr x3, [x1, #16]
mov x4, #0
ldr x5, [x2, #0]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #16]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #16]
ldr x5, [x2, #8]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #24]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #24]
ldr x5, [x2, #16]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #32]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #32]
ldr x5, [x2, #24]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #40]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #40]
str x4, [sp, #48]
ldr x3, [x1, #24]
mov x4, #0
ldr x5, [x2, #0]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #24]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #24]
ldr x5, [x2, #8]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #32]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #32]
ldr x5, [x2, #16]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #40]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #40]
ldr x5, [x2, #24]
mul x6, x3, x5
umulh x7, x3, x5
ldr x8, [sp, #48]
adds x8, x8, x4
adc x7, x7, xzr
adds x8, x8, x6
adc x4, x7, xzr
str x8, [sp, #48]
str x4, [sp, #56]
mov x3, #36113
mov x4, #0
mov x9, #0
ldr x5, [sp, #32]
mul x6, x5, x3
umulh x7, x5, x3
adds x6, x6, x4
adc x4, x7, xzr
ldr x8, [sp, #0]
adds x8, x8, x9
cset x9, cs
adds x8, x8, x6
cinc x9, x9, cs
str x8, [sp, #0]
ldr x5, [sp, #40]
mul x6, x5, x3
umulh x7, x5, x3
adds x6, x6, x4
adc x4, x7, xzr
ldr x8, [sp, #8]
adds x8, x8, x9
cset x9, cs
adds x8, x8, x6
cinc x9, x9, cs
str x8, [sp, #8]
ldr x5, [sp, #48]
mul x6, x5, x3
umulh x7, x5, x3
adds x6, x6, x4
adc x4, x7, xzr
ldr x8, [sp, #16]
adds x8, x8, x9
cset x9, cs
adds x8, x8, x6
cinc x9, x9, cs
str x8, [sp, #16]
ldr x5, [sp, #56]
mul x6, x5, x3
umulh x7, x5, x3
adds x6, x6, x4
adc x4, x7, xzr
ldr x8, [sp, #24]
adds x8, x8, x9
cset x9, cs
adds x8, x8, x6
cinc x9, x9, cs
str x8, [sp, #24]
add x4, x4, x9
mul x4, x4, x3
ldr x5, [sp, #0]
adds x5, x5, x4
ldr x6, [sp, #8]
adcs x6, x6, xzr
ldr x7, [sp, #16]
adcs x7, x7, xzr
ldr x8, [sp, #24]
adcs x8, x8, xzr
csel x4, x3, xzr, cs
adds x5, x5, x4
adcs x6, x6, xzr
adcs x7, x7, xzr
adcs x8, x8, xzr
adds x10, x5, x3
adcs x11, x6, xzr
adcs x12, x7, xzr
adcs x13, x8, xzr
csel x5, x10, x5, cs
str x5, [x0, #0]
csel x6, x11, x6, cs
str x6, [x0, #8]
csel x7, x12, x7, cs
str x7, [x0, #16]
csel x8, x13, x8, cs
str x8, [x0, #24]
add sp, sp, #128
ret
