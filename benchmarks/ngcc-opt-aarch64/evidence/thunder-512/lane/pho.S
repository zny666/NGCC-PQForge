#if defined(__APPLE__)
#define PHO _pho_step
#else
#define PHO pho_step
#endif
.text
.p2align 2
.globl PHO
#if !defined(__APPLE__)
.type PHO,%function
#endif
PHO:
    // Fixed lane offsets and rotations; only caller-saved x1/x2 are used.
    ldp x1, x2, [x0, #0]
    ror x1, x1, #45
    ror x2, x2, #33
    stp x1, x2, [x0, #0]
    ldp x1, x2, [x0, #16]
    ror x1, x1, #13
    ror x2, x2, #1
    stp x1, x2, [x0, #16]
    ldp x1, x2, [x0, #32]
    ror x1, x1, #27
    ror x2, x2, #40
    stp x1, x2, [x0, #32]
    ldp x1, x2, [x0, #48]
    ror x1, x1, #52
    ror x2, x2, #19
    stp x1, x2, [x0, #48]
    ldp x1, x2, [x0, #64]
    ror x1, x1, #47
    ror x2, x2, #9
    stp x1, x2, [x0, #64]
    ldp x1, x2, [x0, #80]
    ror x1, x1, #34
    ror x2, x2, #5
    stp x1, x2, [x0, #80]
    ldp x1, x2, [x0, #96]
    ror x2, x2, #2
    stp x1, x2, [x0, #96]
    ldp x1, x2, [x0, #112]
    ror x1, x1, #37
    ror x2, x2, #48
    stp x1, x2, [x0, #112]
    ldp x1, x2, [x0, #128]
    ror x1, x1, #30
    ror x2, x2, #61
    stp x1, x2, [x0, #128]
    ldp x1, x2, [x0, #144]
    ror x1, x1, #8
    ror x2, x2, #38
    stp x1, x2, [x0, #144]
    ldp x1, x2, [x0, #160]
    ror x1, x1, #6
    ror x2, x2, #18
    stp x1, x2, [x0, #160]
    ldp x1, x2, [x0, #176]
    ror x1, x1, #49
    ror x2, x2, #17
    stp x1, x2, [x0, #176]
    ldr x1, [x0, #192]
    ror x1, x1, #43
    str x1, [x0, #192]
    ret
#if !defined(__APPLE__)
.size PHO,.-PHO
.section .note.GNU-stack,"",%progbits
#endif
