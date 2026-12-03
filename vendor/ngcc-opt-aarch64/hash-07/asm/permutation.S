#ifdef __APPLE__
#define FN _permutation
#else
#define FN permutation
#endif
.text
.p2align 4
.globl FN
FN:
sub sp, sp, #96
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
stp x27, x28, [sp, #64]
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x3, [x0, #16]
ldr x4, [x0, #24]
ldr x5, [x0, #32]
ldr x6, [x0, #40]
ldr x7, [x0, #48]
ldr x8, [x0, #56]
ldr x9, [x0, #64]
ldr x10, [x0, #72]
ldr x11, [x0, #80]
ldr x12, [x0, #88]
ldr x13, [x0, #96]
ldr x14, [x0, #104]
ldr x15, [x0, #112]
ldr x16, [x0, #120]
ldr x17, [x0, #128]
ldr x19, [x0, #136]
ldr x20, [x0, #144]
ldr x21, [x0, #152]
ldr x22, [x0, #160]
ldr x23, [x0, #168]
ldr x24, [x0, #176]
ldr x25, [x0, #184]
ldr x26, [x0, #192]
mov x27, #15
Ldragon_round:
eor x1, x1, x27
add x7, x7, x26
add x8, x8, x22
add x9, x9, x23
add x10, x10, x24
add x6, x6, x25
eor x20, x7, x20, ror #31
eor x21, x8, x21, ror #31
eor x16, x9, x16, ror #31
eor x17, x10, x17, ror #31
eor x19, x6, x19, ror #31
add x1, x1, x20
add x2, x2, x21
add x3, x3, x16
add x4, x4, x17
add x5, x5, x19
eor x13, x1, x13, ror #40
eor x14, x2, x14, ror #40
eor x15, x3, x15, ror #40
eor x11, x4, x11, ror #40
eor x12, x5, x12, ror #40
add x26, x26, x13
add x22, x22, x14
add x23, x23, x15
add x24, x24, x11
add x25, x25, x12
eor x7, x26, x7, ror #54
eor x8, x22, x8, ror #54
eor x9, x23, x9, ror #54
eor x10, x24, x10, ror #54
eor x6, x25, x6, ror #54
add x20, x20, x7
add x21, x21, x8
add x16, x16, x9
add x17, x17, x10
add x19, x19, x6
eor x1, x20, x1, ror #63
eor x2, x21, x2, ror #63
eor x3, x16, x3, ror #63
eor x4, x17, x4, ror #63
eor x5, x19, x5, ror #63
add x13, x13, x1
add x14, x14, x2
add x15, x15, x3
add x11, x11, x4
add x12, x12, x5
eor x26, x13, x26, ror #15
eor x22, x14, x22, ror #15
eor x23, x15, x23, ror #15
eor x24, x11, x24, ror #15
eor x25, x12, x25, ror #15
add x2, x2, x5
add x7, x7, x10
add x12, x12, x15
add x17, x17, x21
add x23, x23, x26
eor x4, x2, x4, ror #31
eor x9, x7, x9, ror #31
eor x14, x12, x14, ror #31
eor x20, x17, x20, ror #31
eor x25, x23, x25, ror #31
add x1, x1, x4
add x6, x6, x9
add x11, x11, x14
add x16, x16, x20
add x22, x22, x25
eor x3, x1, x3, ror #40
eor x8, x6, x8, ror #40
eor x13, x11, x13, ror #40
eor x19, x16, x19, ror #40
eor x24, x22, x24, ror #40
add x5, x5, x3
add x10, x10, x8
add x15, x15, x13
add x21, x21, x19
add x26, x26, x24
eor x2, x5, x2, ror #54
eor x7, x10, x7, ror #54
eor x12, x15, x12, ror #54
eor x17, x21, x17, ror #54
eor x23, x26, x23, ror #54
add x4, x4, x2
add x9, x9, x7
add x14, x14, x12
add x20, x20, x17
add x25, x25, x23
eor x1, x4, x1, ror #63
eor x6, x9, x6, ror #63
eor x11, x14, x11, ror #63
eor x16, x20, x16, ror #63
eor x22, x25, x22, ror #63
add x3, x3, x1
add x8, x8, x6
add x13, x13, x11
add x19, x19, x16
add x24, x24, x22
eor x5, x3, x5, ror #15
eor x10, x8, x10, ror #15
eor x15, x13, x15, ror #15
eor x21, x19, x21, ror #15
eor x26, x24, x26, ror #15
add x27, x27, #15
cmp x27, #255
b.ne Ldragon_round
str x1, [x0, #0]
str x2, [x0, #8]
str x3, [x0, #16]
str x4, [x0, #24]
str x5, [x0, #32]
str x6, [x0, #40]
str x7, [x0, #48]
str x8, [x0, #56]
str x9, [x0, #64]
str x10, [x0, #72]
str x11, [x0, #80]
str x12, [x0, #88]
str x13, [x0, #96]
str x14, [x0, #104]
str x15, [x0, #112]
str x16, [x0, #120]
str x17, [x0, #128]
str x19, [x0, #136]
str x20, [x0, #144]
str x21, [x0, #152]
str x22, [x0, #160]
str x23, [x0, #168]
str x24, [x0, #176]
str x25, [x0, #184]
str x26, [x0, #192]
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldp x27, x28, [sp, #64]
add sp, sp, #96
ret
