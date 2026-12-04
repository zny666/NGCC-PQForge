/* Test-only base PCS witness, no SME/SVCR instruction requirements. */
#ifdef __APPLE__
#define FN _pqf_hash06_abi_call
#else
#define FN pqf_hash06_abi_call
#endif
.text
.p2align 4
.globl FN
FN:
sub sp, sp, #176
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
stp x27, x28, [sp, #64]
stp x29, x30, [sp, #80]
stp d8, d9, [sp, #96]
stp d10, d11, [sp, #112]
stp d12, d13, [sp, #128]
stp d14, d15, [sp, #144]
mov x9, sp
str x9, [sp, #160]
mov x16, x0
mov x17, x1
mov x9, #0x5a5a
.irp r,19,20,21,22,23,24,25,26,27,28,29
mov x\r, x9
.endr
.irp r,8,9,10,11,12,13,14,15
fmov d\r, x9
.endr
ldp x0, x1, [x17, #0]
ldp x2, x3, [x17, #16]
ldp x4, x5, [x17, #32]
ldr x6, [x17, #48]
blr x16
mov x10, #0
mov x9, #0x5a5a
.irp r,19,20,21,22,23,24,25,26,27,28,29
cmp x\r, x9
cset x11, ne
orr x10, x10, x11
.endr
.irp r,8,9,10,11,12,13,14,15
fmov x12, d\r
cmp x12, x9
cset x11, ne
orr x10, x10, x11
.endr
mov x12, sp
ldr x9, [sp, #160]
cmp x12, x9
cset x11, ne
orr x0, x10, x11
ldp d8, d9, [sp, #96]
ldp d10, d11, [sp, #112]
ldp d12, d13, [sp, #128]
ldp d14, d15, [sp, #144]
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldp x27, x28, [sp, #64]
ldp x29, x30, [sp, #80]
add sp, sp, #176
ret
