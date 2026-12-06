#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(phoenix_abi_probe)
SYM(phoenix_abi_probe):
    mov w6, #0
    b .Lsave
.globl SYM(phoenix_abi_probe5)
SYM(phoenix_abi_probe5):
    mov w6, #1
.Lsave:
    sub sp, sp, #176
    stp x19, x20, [sp]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp d8, d9, [sp, #80]
    stp d10, d11, [sp, #96]
    stp d12, d13, [sp, #112]
    stp d14, d15, [sp, #128]
    stp x29, x30, [sp, #144]
    mov x16, x0
    cbnz w6, .Lfive
    mov x0, x1
    mov x1, x2
    b .Lsentinels
.Lfive:
    mov x10, x1
    ldp x0, x1, [x10]
    ldp x2, x3, [x10, #16]
    ldr x4, [x10, #32]
.Lsentinels:
    mov x9, #0x5a5a
    .irp r,19,20,21,22,23,24,25,26,27,29
    mov x\r, x9
    .endr
    mov x28, sp
    .irp r,8,9,10,11,12,13,14,15
    fmov d\r, x9
    .endr
    blr x16
    mov w0, #0
    mov x9, #0x5a5a
    .irp r,19,20,21,22,23,24,25,26,27,29
    cmp x\r, x9
    b.ne 1f
    .endr
    mov x10, sp
    cmp x28, x10
    b.ne 1f
    .irp r,8,9,10,11,12,13,14,15
    fmov x10, d\r
    cmp x10, x9
    b.ne 1f
    .endr
    b 2f
1:
    mov w0, #1
2:
    ldp x19, x20, [sp]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp d8, d9, [sp, #80]
    ldp d10, d11, [sp, #96]
    ldp d12, d13, [sp, #112]
    ldp d14, d15, [sp, #128]
    ldp x29, x30, [sp, #144]
    add sp, sp, #176
    ret
