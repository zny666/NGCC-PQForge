#ifdef __APPLE__
#define FN _pqf_champ_mul512
#else
#define FN pqf_champ_mul512
#endif
.text
.p2align 4
.globl FN
FN:
ldp x3, x4, [x1]
ldp x5, x6, [x2]
mul x7, x3, x5
umulh x8, x3, x5
mul x9, x3, x6
umulh x10, x3, x6
mul x11, x4, x5
umulh x12, x4, x5
mul x13, x4, x6
umulh x14, x4, x6
adds x8, x8, x9
adc x10, x10, xzr
adds x8, x8, x11
adc x12, x12, xzr
adds x13, x13, x10
adc x14, x14, xzr
adds x13, x13, x12
adc x14, x14, xzr
mov x3, #15449
mul x4, x13, x3
umulh x5, x13, x3
mul x6, x14, x3
umulh x9, x14, x3
adds x6, x6, x5
adc x9, x9, xzr
adds x7, x7, x4
adcs x8, x8, x6
adc x9, x9, xzr
mul x9, x9, x3
adds x7, x7, x9
adcs x8, x8, xzr
csel x9, x3, xzr, cs
adds x7, x7, x9
adcs x8, x8, xzr
adds x10, x7, x3
adcs x11, x8, xzr
csel x7, x10, x7, cs
csel x8, x11, x8, cs
stp x7, x8, [x0]
ret
