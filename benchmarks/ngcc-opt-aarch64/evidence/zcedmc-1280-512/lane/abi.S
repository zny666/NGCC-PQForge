#ifdef __APPLE__
#define PROBE _pqf_abi_probe
#define LEAF _pqf_zcedmc1280_rounds
#else
#define PROBE pqf_abi_probe
#define LEAF pqf_zcedmc1280_rounds
#endif
.text
.p2align 4
.globl PROBE
.macro CHECK reg, value
    cmp \reg, #\value
    cset w9, ne
    orr w10, w10, w9
.endm
PROBE:
    stp x29, x30, [sp, #-96]!
    stp x19, x20, [sp, #16]
    stp x21, x22, [sp, #32]
    stp x23, x24, [sp, #48]
    stp x25, x26, [sp, #64]
    stp x27, x28, [sp, #80]
    mov x19, #19
    mov x20, #20
    mov x21, #21
    mov x22, #22
    mov x23, #23
    mov x24, #24
    mov x25, #25
    mov x26, #26
    mov x27, #27
    mov x28, #28
    mov x29, #29
    bl LEAF
    mov w10, #0
    CHECK x19, 19
    CHECK x20, 20
    CHECK x21, 21
    CHECK x22, 22
    CHECK x23, 23
    CHECK x24, 24
    CHECK x25, 25
    CHECK x26, 26
    CHECK x27, 27
    CHECK x28, 28
    CHECK x29, 29
    mov w0, w10
    ldp x19, x20, [sp, #16]
    ldp x21, x22, [sp, #32]
    ldp x23, x24, [sp, #48]
    ldp x25, x26, [sp, #64]
    ldp x27, x28, [sp, #80]
    ldp x29, x30, [sp], #96
    ret
