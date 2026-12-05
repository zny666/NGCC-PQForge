/* Fixed 5x4 lanes; iota, chi, rho, theta, rho. No calls or x18 use. */
#ifdef __APPLE__
#define FN _ZuD1280_plain_Permute_12rounds
#else
#define FN ZuD1280_plain_Permute_12rounds
#endif
.text
.p2align 2
.globl FN
FN:
sub sp, sp, #80
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
stp x27, x28, [sp, #64]
ldp x1, x2, [x0, #0]
ldp x3, x4, [x0, #16]
ldp x5, x6, [x0, #32]
ldp x7, x8, [x0, #48]
ldp x9, x10, [x0, #64]
ldp x11, x12, [x0, #80]
ldp x13, x14, [x0, #96]
ldp x15, x16, [x0, #112]
ldp x17, x19, [x0, #128]
ldp x20, x21, [x0, #144]
adr x27, Lconstants
mov w28, #12
Lround:
ldr x26, [x27], #8
eor x1, x1, x26
bic x22, x9, x5
bic x23, x13, x9
bic x24, x17, x13
bic x25, x1, x17
bic x26, x5, x1
eor x1, x1, x22
eor x5, x5, x23
eor x9, x9, x24
eor x13, x13, x25
eor x17, x17, x26
bic x22, x10, x6
bic x23, x14, x10
bic x24, x19, x14
bic x25, x2, x19
bic x26, x6, x2
eor x2, x2, x22
eor x6, x6, x23
eor x10, x10, x24
eor x14, x14, x25
eor x19, x19, x26
bic x22, x11, x7
bic x23, x15, x11
bic x24, x20, x15
bic x25, x3, x20
bic x26, x7, x3
eor x3, x3, x22
eor x7, x7, x23
eor x11, x11, x24
eor x15, x15, x25
eor x20, x20, x26
bic x22, x12, x8
bic x23, x16, x12
bic x24, x21, x16
bic x25, x4, x21
bic x26, x8, x4
eor x4, x4, x22
eor x8, x8, x23
eor x12, x12, x24
eor x16, x16, x25
eor x21, x21, x26
ror x22, x8, #59
ror x23, x5, #59
ror x24, x6, #59
ror x25, x7, #59
mov x5, x22
mov x6, x23
mov x7, x24
mov x8, x25
ror x22, x10, #40
ror x23, x11, #40
ror x24, x12, #40
ror x25, x9, #40
mov x9, x22
mov x10, x23
mov x11, x24
mov x12, x25
ror x22, x13, #63
ror x23, x14, #63
ror x24, x15, #63
ror x25, x16, #63
mov x13, x22
mov x14, x23
mov x15, x24
mov x16, x25
ror x22, x20, #61
ror x23, x21, #61
ror x24, x17, #61
ror x25, x19, #61
mov x17, x22
mov x19, x23
mov x20, x24
mov x21, x25
eor x22, x1, x5
eor x22, x22, x9
eor x22, x22, x13
eor x22, x22, x17
eor x23, x2, x6
eor x23, x23, x10
eor x23, x23, x14
eor x23, x23, x19
eor x24, x3, x7
eor x24, x24, x11
eor x24, x24, x15
eor x24, x24, x20
eor x25, x4, x8
eor x25, x25, x12
eor x25, x25, x16
eor x25, x25, x21
ror x26, x25, #59
eor x26, x26, x25, ror #50
eor x1, x1, x26
eor x5, x5, x26
eor x9, x9, x26
eor x13, x13, x26
eor x17, x17, x26
ror x26, x22, #59
eor x26, x26, x22, ror #50
eor x2, x2, x26
eor x6, x6, x26
eor x10, x10, x26
eor x14, x14, x26
eor x19, x19, x26
ror x26, x23, #59
eor x26, x26, x23, ror #50
eor x3, x3, x26
eor x7, x7, x26
eor x11, x11, x26
eor x15, x15, x26
eor x20, x20, x26
ror x26, x24, #59
eor x26, x26, x24, ror #50
eor x4, x4, x26
eor x8, x8, x26
eor x12, x12, x26
eor x16, x16, x26
eor x21, x21, x26
ror x22, x8, #59
ror x23, x5, #59
ror x24, x6, #59
ror x25, x7, #59
mov x5, x22
mov x6, x23
mov x7, x24
mov x8, x25
ror x22, x10, #40
ror x23, x11, #40
ror x24, x12, #40
ror x25, x9, #40
mov x9, x22
mov x10, x23
mov x11, x24
mov x12, x25
ror x22, x13, #63
ror x23, x14, #63
ror x24, x15, #63
ror x25, x16, #63
mov x13, x22
mov x14, x23
mov x15, x24
mov x16, x25
ror x22, x20, #61
ror x23, x21, #61
ror x24, x17, #61
ror x25, x19, #61
mov x17, x22
mov x19, x23
mov x20, x24
mov x21, x25
subs w28, w28, #1
b.ne Lround
stp x1, x2, [x0, #0]
stp x3, x4, [x0, #16]
stp x5, x6, [x0, #32]
stp x7, x8, [x0, #48]
stp x9, x10, [x0, #64]
stp x11, x12, [x0, #80]
stp x13, x14, [x0, #96]
stp x15, x16, [x0, #112]
stp x17, x19, [x0, #128]
stp x20, x21, [x0, #144]
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldp x27, x28, [sp, #64]
add sp, sp, #80
ret
.p2align 3
Lconstants:
.quad 0x58, 0x38, 0x3c0, 0xd0, 0x120, 0x14
.quad 0x60, 0x2c, 0x380, 0xf0, 0x1a0, 0x12
