#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
/* uint64_t compass_abi_call(void *fn, const uint64_t args[8]).
 * x18 is observed, never assigned, to respect Darwin's platform register.
 * A corrupted stack causing a fault is a failing subprocess, not a skip.
 */
.globl SYM(compass_abi_call)
SYM(compass_abi_call):
    mov x2, xzr
    b .Labi_entry
.globl SYM(compass_abi_invoke)
SYM(compass_abi_invoke):
.Labi_entry:
    stp x29, x30, [sp, #-176]!
    stp x19, x20, [sp, #16]
    stp x21, x22, [sp, #32]
    stp x23, x24, [sp, #48]
    stp x25, x26, [sp, #64]
    stp x27, x28, [sp, #80]
    stp d8, d9, [sp, #96]
    stp d10, d11, [sp, #112]
    stp d12, d13, [sp, #128]
    stp d14, d15, [sp, #144]
    str x18, [sp, #160]
    str x2, [sp, #168]
    mov x29, sp
    mov x16, x0
    mov x17, x1
    .irp r,19,20,21,22,23,24,25,26,27,28
        mov x\r, #\r
    .endr
    .irp r,8,9,10,11,12,13,14,15
        mov x9, #\r
        fmov d\r, x9
    .endr
    ldp x0, x1, [x17]
    ldp x2, x3, [x17, #16]
    ldp x4, x5, [x17, #32]
    ldp x6, x7, [x17, #48]
    blr x16
    ldr x9, [sp, #168]
    cbz x9, .Labi_noresult
    str x0, [x9]
.Labi_noresult:
    mov w0, #0
    mov x9, sp
    cmp x9, x29
    b.ne .Labi_fail
    tst x9, #15
    b.ne .Labi_fail
    ldr x9, [sp, #160]
    cmp x9, x18
    b.ne .Labi_fail
    .irp r,19,20,21,22,23,24,25,26,27,28
        cmp x\r, #\r
        b.ne .Labi_fail
    .endr
    .irp r,8,9,10,11,12,13,14,15
        fmov x9, d\r
        cmp x9, #\r
        b.ne .Labi_fail
    .endr
    b .Labi_restore
.Labi_fail:
    mov w0, #1
.Labi_restore:
    ldp x19, x20, [sp, #16]
    ldp x21, x22, [sp, #32]
    ldp x23, x24, [sp, #48]
    ldp x25, x26, [sp, #64]
    ldp x27, x28, [sp, #80]
    ldp d8, d9, [sp, #96]
    ldp d10, d11, [sp, #112]
    ldp d12, d13, [sp, #128]
    ldp d14, d15, [sp, #144]
    ldp x29, x30, [sp], #176
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
