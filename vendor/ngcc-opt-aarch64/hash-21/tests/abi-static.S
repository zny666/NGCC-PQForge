/* Test-only ABI probe, built into a separate cache-resident library after release. */
#ifdef __APPLE__
#define FN _pqf_check_abi
#else
#define FN pqf_check_abi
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
    str x18, [sp, #160]
    mov x29, sp
    mov x16, x0
    mov x0, x1
    mov x1, x2
    mov x2, x3
    mov x3, x4
    .irp reg,19,20,21,22,23,24,25,26,27,28
    mov x\reg, #0x123
    .endr
    mov x9, #0x567
    .irp reg,8,9,10,11,12,13,14,15
    fmov d\reg, x9
    .endr
    blr x16
    mov x0, #1
    cmp sp, x29
    b.ne L_abi_done
    ldr x9, [sp, #160]
    cmp x18, x9
    b.ne L_abi_done
    .irp reg,19,20,21,22,23,24,25,26,27,28
    cmp x\reg, #0x123
    b.ne L_abi_done
    .endr
    .irp reg,8,9,10,11,12,13,14,15
    fmov x9, d\reg
    cmp x9, #0x567
    b.ne L_abi_done
    .endr
    mov x0, #0
L_abi_done:
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    ldp d8, d9, [sp, #96]
    ldp d10, d11, [sp, #112]
    ldp d12, d13, [sp, #128]
    ldp d14, d15, [sp, #144]
    add sp, sp, #176
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif

/* Test-only: invoke a batch function with nonzero unspecified count high bits.
 * Arguments: function pointer, output, input, uint32_t count.
 */
.text
.p2align 4
#ifdef __APPLE__
.globl _pqf_nl_dirty_count
_pqf_nl_dirty_count:
#else
.globl pqf_nl_dirty_count
pqf_nl_dirty_count:
#endif
    mov x16, x0
    mov x0, x1
    mov x1, x2
    mov w2, w3
    orr x2, x2, #0x100000000
    br x16
