#ifdef __APPLE__
#define FN _pqf_iphe
#else
#define FN pqf_iphe
#endif
.text
.p2align 4
.globl FN
FN:
    sub sp, sp, #256
    add x2, x1, #168
    mov w17, #5
L_iphe_round:
    ldr x16, [x2], #8
    ldr x15, [x1, #128]
    eor x15, x15, x16
    ldr x10, [x0, #0]
    ldr x11, [x1, #0]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #0]
    ldr x10, [x0, #16]
    ldr x11, [x1, #8]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #16]
    ldr x10, [x0, #32]
    ldr x11, [x1, #16]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #32]
    ldr x10, [x0, #48]
    ldr x11, [x1, #24]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #48]
    ldr x10, [x0, #64]
    ldr x11, [x1, #32]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #64]
    ldr x10, [x0, #80]
    ldr x11, [x1, #40]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #80]
    ldr x10, [x0, #96]
    ldr x11, [x1, #48]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #96]
    ldr x10, [x0, #112]
    ldr x11, [x1, #56]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #112]
    ldr x10, [x0, #128]
    ldr x11, [x1, #64]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #128]
    ldr x10, [x0, #144]
    ldr x11, [x1, #72]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #144]
    ldr x10, [x0, #160]
    ldr x11, [x1, #80]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #160]
    ldr x10, [x0, #176]
    ldr x11, [x1, #88]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #176]
    ldr x10, [x0, #192]
    ldr x11, [x1, #96]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #192]
    ldr x10, [x0, #208]
    ldr x11, [x1, #104]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #208]
    ldr x10, [x0, #224]
    ldr x11, [x1, #112]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #224]
    ldr x10, [x0, #240]
    ldr x11, [x1, #120]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #240]
    ldr x4, [x0, #0]
    ldr x5, [x0, #8]
    add x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [sp, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [sp, #192]
    ldr x4, [x0, #16]
    ldr x5, [x0, #24]
    add x4, x4, x5
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #18
    str x10, [sp, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [sp, #200]
    ldr x4, [x0, #32]
    ldr x5, [x0, #40]
    add x4, x4, x5
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #36
    str x10, [sp, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [sp, #208]
    ldr x4, [x0, #48]
    ldr x5, [x0, #56]
    add x4, x4, x5
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #22
    str x10, [sp, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [sp, #216]
    ldr x4, [x0, #64]
    ldr x5, [x0, #72]
    add x4, x4, x5
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #40
    str x10, [sp, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [sp, #224]
    ldr x4, [x0, #80]
    ldr x5, [x0, #88]
    add x4, x4, x5
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #26
    str x10, [sp, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [sp, #232]
    ldr x4, [x0, #96]
    ldr x5, [x0, #104]
    add x4, x4, x5
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #44
    str x10, [sp, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [sp, #240]
    ldr x4, [x0, #112]
    ldr x5, [x0, #120]
    add x4, x4, x5
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #30
    str x10, [sp, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [sp, #248]
    ldr x4, [x0, #128]
    ldr x5, [x0, #136]
    add x4, x4, x5
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #24
    str x10, [sp, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [sp, #160]
    ldr x4, [x0, #144]
    ldr x5, [x0, #152]
    add x4, x4, x5
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #42
    str x10, [sp, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [sp, #168]
    ldr x4, [x0, #160]
    ldr x5, [x0, #168]
    add x4, x4, x5
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #28
    str x10, [sp, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [sp, #176]
    ldr x4, [x0, #176]
    ldr x5, [x0, #184]
    add x4, x4, x5
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #46
    str x10, [sp, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [sp, #184]
    ldr x4, [x0, #192]
    ldr x5, [x0, #200]
    add x4, x4, x5
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #20
    str x10, [sp, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [sp, #144]
    ldr x4, [x0, #208]
    ldr x5, [x0, #216]
    add x4, x4, x5
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #38
    str x10, [sp, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [sp, #152]
    ldr x4, [x0, #224]
    ldr x5, [x0, #232]
    add x4, x4, x5
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #34
    str x10, [sp, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [sp, #136]
    ldr x4, [x0, #240]
    ldr x5, [x0, #248]
    add x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [sp, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [sp, #128]
    ldp x10, x11, [sp, #0]
    stp x10, x11, [x0, #0]
    ldp x10, x11, [sp, #16]
    stp x10, x11, [x0, #16]
    ldp x10, x11, [sp, #32]
    stp x10, x11, [x0, #32]
    ldp x10, x11, [sp, #48]
    stp x10, x11, [x0, #48]
    ldp x10, x11, [sp, #64]
    stp x10, x11, [x0, #64]
    ldp x10, x11, [sp, #80]
    stp x10, x11, [x0, #80]
    ldp x10, x11, [sp, #96]
    stp x10, x11, [x0, #96]
    ldp x10, x11, [sp, #112]
    stp x10, x11, [x0, #112]
    ldp x10, x11, [sp, #128]
    stp x10, x11, [x0, #128]
    ldp x10, x11, [sp, #144]
    stp x10, x11, [x0, #144]
    ldp x10, x11, [sp, #160]
    stp x10, x11, [x0, #160]
    ldp x10, x11, [sp, #176]
    stp x10, x11, [x0, #176]
    ldp x10, x11, [sp, #192]
    stp x10, x11, [x0, #192]
    ldp x10, x11, [sp, #208]
    stp x10, x11, [x0, #208]
    ldp x10, x11, [sp, #224]
    stp x10, x11, [x0, #224]
    ldp x10, x11, [sp, #240]
    stp x10, x11, [x0, #240]
    ldr x15, [x1, #136]
    eor x15, x15, x16
    ldr x10, [x0, #0]
    ldr x11, [x1, #0]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #0]
    ldr x10, [x0, #32]
    ldr x11, [x1, #8]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #32]
    ldr x10, [x0, #64]
    ldr x11, [x1, #16]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #64]
    ldr x10, [x0, #96]
    ldr x11, [x1, #24]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #96]
    ldr x10, [x0, #128]
    ldr x11, [x1, #32]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #128]
    ldr x10, [x0, #160]
    ldr x11, [x1, #40]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #160]
    ldr x10, [x0, #192]
    ldr x11, [x1, #48]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #192]
    ldr x10, [x0, #224]
    ldr x11, [x1, #56]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #224]
    ldr x4, [x0, #0]
    ldr x5, [x0, #8]
    add x4, x4, x5
    ldr x5, [x0, #16]
    ldr x6, [x0, #24]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [sp, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [sp, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [sp, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [sp, #200]
    ldr x4, [x0, #32]
    ldr x5, [x0, #40]
    add x4, x4, x5
    ldr x5, [x0, #48]
    ldr x6, [x0, #56]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #36
    str x10, [sp, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [sp, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [sp, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [sp, #216]
    ldr x4, [x0, #64]
    ldr x5, [x0, #72]
    add x4, x4, x5
    ldr x5, [x0, #80]
    ldr x6, [x0, #88]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #40
    str x10, [sp, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [sp, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [sp, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [sp, #232]
    ldr x4, [x0, #96]
    ldr x5, [x0, #104]
    add x4, x4, x5
    ldr x5, [x0, #112]
    ldr x6, [x0, #120]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #44
    str x10, [sp, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [sp, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [sp, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [sp, #248]
    ldr x4, [x0, #128]
    ldr x5, [x0, #136]
    add x4, x4, x5
    ldr x5, [x0, #144]
    ldr x6, [x0, #152]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #24
    str x10, [sp, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [sp, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [sp, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [sp, #168]
    ldr x4, [x0, #160]
    ldr x5, [x0, #168]
    add x4, x4, x5
    ldr x5, [x0, #176]
    ldr x6, [x0, #184]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #28
    str x10, [sp, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [sp, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [sp, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [sp, #184]
    ldr x4, [x0, #192]
    ldr x5, [x0, #200]
    add x4, x4, x5
    ldr x5, [x0, #208]
    ldr x6, [x0, #216]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #20
    str x10, [sp, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [sp, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [sp, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [sp, #152]
    ldr x4, [x0, #224]
    ldr x5, [x0, #232]
    add x4, x4, x5
    ldr x5, [x0, #240]
    ldr x6, [x0, #248]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [sp, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [sp, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [sp, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [sp, #136]
    ldp x10, x11, [sp, #0]
    stp x10, x11, [x0, #0]
    ldp x10, x11, [sp, #16]
    stp x10, x11, [x0, #16]
    ldp x10, x11, [sp, #32]
    stp x10, x11, [x0, #32]
    ldp x10, x11, [sp, #48]
    stp x10, x11, [x0, #48]
    ldp x10, x11, [sp, #64]
    stp x10, x11, [x0, #64]
    ldp x10, x11, [sp, #80]
    stp x10, x11, [x0, #80]
    ldp x10, x11, [sp, #96]
    stp x10, x11, [x0, #96]
    ldp x10, x11, [sp, #112]
    stp x10, x11, [x0, #112]
    ldp x10, x11, [sp, #128]
    stp x10, x11, [x0, #128]
    ldp x10, x11, [sp, #144]
    stp x10, x11, [x0, #144]
    ldp x10, x11, [sp, #160]
    stp x10, x11, [x0, #160]
    ldp x10, x11, [sp, #176]
    stp x10, x11, [x0, #176]
    ldp x10, x11, [sp, #192]
    stp x10, x11, [x0, #192]
    ldp x10, x11, [sp, #208]
    stp x10, x11, [x0, #208]
    ldp x10, x11, [sp, #224]
    stp x10, x11, [x0, #224]
    ldp x10, x11, [sp, #240]
    stp x10, x11, [x0, #240]
    ldr x15, [x1, #144]
    eor x15, x15, x16
    ldr x10, [x0, #0]
    ldr x11, [x1, #0]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #0]
    ldr x10, [x0, #64]
    ldr x11, [x1, #8]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #64]
    ldr x10, [x0, #128]
    ldr x11, [x1, #16]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #128]
    ldr x10, [x0, #192]
    ldr x11, [x1, #24]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #192]
    ldr x4, [x0, #0]
    ldr x5, [x0, #8]
    add x4, x4, x5
    ldr x5, [x0, #16]
    ldr x6, [x0, #24]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #32]
    ldr x6, [x0, #40]
    add x5, x5, x6
    ldr x6, [x0, #48]
    ldr x7, [x0, #56]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [sp, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [sp, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [sp, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [sp, #200]
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #36
    str x10, [sp, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [sp, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [sp, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [sp, #216]
    ldr x4, [x0, #64]
    ldr x5, [x0, #72]
    add x4, x4, x5
    ldr x5, [x0, #80]
    ldr x6, [x0, #88]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #96]
    ldr x6, [x0, #104]
    add x5, x5, x6
    ldr x6, [x0, #112]
    ldr x7, [x0, #120]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #40
    str x10, [sp, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [sp, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [sp, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [sp, #232]
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #44
    str x10, [sp, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [sp, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [sp, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [sp, #248]
    ldr x4, [x0, #128]
    ldr x5, [x0, #136]
    add x4, x4, x5
    ldr x5, [x0, #144]
    ldr x6, [x0, #152]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #160]
    ldr x6, [x0, #168]
    add x5, x5, x6
    ldr x6, [x0, #176]
    ldr x7, [x0, #184]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #24
    str x10, [sp, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [sp, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [sp, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [sp, #168]
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #28
    str x10, [sp, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [sp, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [sp, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [sp, #184]
    ldr x4, [x0, #192]
    ldr x5, [x0, #200]
    add x4, x4, x5
    ldr x5, [x0, #208]
    ldr x6, [x0, #216]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #224]
    ldr x6, [x0, #232]
    add x5, x5, x6
    ldr x6, [x0, #240]
    ldr x7, [x0, #248]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [sp, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [sp, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [sp, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [sp, #136]
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #20
    str x10, [sp, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [sp, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [sp, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [sp, #152]
    ldp x10, x11, [sp, #0]
    stp x10, x11, [x0, #0]
    ldp x10, x11, [sp, #16]
    stp x10, x11, [x0, #16]
    ldp x10, x11, [sp, #32]
    stp x10, x11, [x0, #32]
    ldp x10, x11, [sp, #48]
    stp x10, x11, [x0, #48]
    ldp x10, x11, [sp, #64]
    stp x10, x11, [x0, #64]
    ldp x10, x11, [sp, #80]
    stp x10, x11, [x0, #80]
    ldp x10, x11, [sp, #96]
    stp x10, x11, [x0, #96]
    ldp x10, x11, [sp, #112]
    stp x10, x11, [x0, #112]
    ldp x10, x11, [sp, #128]
    stp x10, x11, [x0, #128]
    ldp x10, x11, [sp, #144]
    stp x10, x11, [x0, #144]
    ldp x10, x11, [sp, #160]
    stp x10, x11, [x0, #160]
    ldp x10, x11, [sp, #176]
    stp x10, x11, [x0, #176]
    ldp x10, x11, [sp, #192]
    stp x10, x11, [x0, #192]
    ldp x10, x11, [sp, #208]
    stp x10, x11, [x0, #208]
    ldp x10, x11, [sp, #224]
    stp x10, x11, [x0, #224]
    ldp x10, x11, [sp, #240]
    stp x10, x11, [x0, #240]
    ldr x15, [x1, #152]
    eor x15, x15, x16
    ldr x10, [x0, #0]
    ldr x11, [x1, #0]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #0]
    ldr x10, [x0, #128]
    ldr x11, [x1, #8]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #128]
    ldr x4, [x0, #0]
    ldr x5, [x0, #8]
    add x4, x4, x5
    ldr x5, [x0, #16]
    ldr x6, [x0, #24]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #32]
    ldr x6, [x0, #40]
    add x5, x5, x6
    ldr x6, [x0, #48]
    ldr x7, [x0, #56]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x5, [x0, #64]
    ldr x6, [x0, #72]
    add x5, x5, x6
    ldr x6, [x0, #80]
    ldr x7, [x0, #88]
    add x6, x6, x7
    eor x5, x5, x6
    ldr x6, [x0, #96]
    ldr x7, [x0, #104]
    add x6, x6, x7
    ldr x7, [x0, #112]
    ldr x8, [x0, #120]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [sp, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [sp, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [sp, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [sp, #200]
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #36
    str x10, [sp, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [sp, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [sp, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [sp, #216]
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #9
    eor x10, x10, x11
    ror x10, x10, #40
    str x10, [sp, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #10
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [sp, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #11
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [sp, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #12
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [sp, #232]
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #13
    eor x10, x10, x11
    ror x10, x10, #44
    str x10, [sp, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #14
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [sp, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #15
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [sp, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #16
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [sp, #248]
    ldr x4, [x0, #128]
    ldr x5, [x0, #136]
    add x4, x4, x5
    ldr x5, [x0, #144]
    ldr x6, [x0, #152]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #160]
    ldr x6, [x0, #168]
    add x5, x5, x6
    ldr x6, [x0, #176]
    ldr x7, [x0, #184]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x5, [x0, #192]
    ldr x6, [x0, #200]
    add x5, x5, x6
    ldr x6, [x0, #208]
    ldr x7, [x0, #216]
    add x6, x6, x7
    eor x5, x5, x6
    ldr x6, [x0, #224]
    ldr x7, [x0, #232]
    add x6, x6, x7
    ldr x7, [x0, #240]
    ldr x8, [x0, #248]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [sp, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [sp, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [sp, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [sp, #136]
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #20
    str x10, [sp, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [sp, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [sp, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [sp, #152]
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #9
    eor x10, x10, x11
    ror x10, x10, #24
    str x10, [sp, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #10
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [sp, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #11
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [sp, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #12
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [sp, #168]
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #13
    eor x10, x10, x11
    ror x10, x10, #28
    str x10, [sp, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #14
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [sp, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #15
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [sp, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #16
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [sp, #184]
    ldp x10, x11, [sp, #0]
    stp x10, x11, [x0, #0]
    ldp x10, x11, [sp, #16]
    stp x10, x11, [x0, #16]
    ldp x10, x11, [sp, #32]
    stp x10, x11, [x0, #32]
    ldp x10, x11, [sp, #48]
    stp x10, x11, [x0, #48]
    ldp x10, x11, [sp, #64]
    stp x10, x11, [x0, #64]
    ldp x10, x11, [sp, #80]
    stp x10, x11, [x0, #80]
    ldp x10, x11, [sp, #96]
    stp x10, x11, [x0, #96]
    ldp x10, x11, [sp, #112]
    stp x10, x11, [x0, #112]
    ldp x10, x11, [sp, #128]
    stp x10, x11, [x0, #128]
    ldp x10, x11, [sp, #144]
    stp x10, x11, [x0, #144]
    ldp x10, x11, [sp, #160]
    stp x10, x11, [x0, #160]
    ldp x10, x11, [sp, #176]
    stp x10, x11, [x0, #176]
    ldp x10, x11, [sp, #192]
    stp x10, x11, [x0, #192]
    ldp x10, x11, [sp, #208]
    stp x10, x11, [x0, #208]
    ldp x10, x11, [sp, #224]
    stp x10, x11, [x0, #224]
    ldp x10, x11, [sp, #240]
    stp x10, x11, [x0, #240]
    ldr x15, [x1, #160]
    eor x15, x15, x16
    ldr x10, [x0, #0]
    ldr x11, [x1, #0]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #0]
    ldr x4, [x0, #0]
    ldr x5, [x0, #8]
    add x4, x4, x5
    ldr x5, [x0, #16]
    ldr x6, [x0, #24]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #32]
    ldr x6, [x0, #40]
    add x5, x5, x6
    ldr x6, [x0, #48]
    ldr x7, [x0, #56]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x5, [x0, #64]
    ldr x6, [x0, #72]
    add x5, x5, x6
    ldr x6, [x0, #80]
    ldr x7, [x0, #88]
    add x6, x6, x7
    eor x5, x5, x6
    ldr x6, [x0, #96]
    ldr x7, [x0, #104]
    add x6, x6, x7
    ldr x7, [x0, #112]
    ldr x8, [x0, #120]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    eor x4, x4, x5
    ldr x5, [x0, #128]
    ldr x6, [x0, #136]
    add x5, x5, x6
    ldr x6, [x0, #144]
    ldr x7, [x0, #152]
    add x6, x6, x7
    eor x5, x5, x6
    ldr x6, [x0, #160]
    ldr x7, [x0, #168]
    add x6, x6, x7
    ldr x7, [x0, #176]
    ldr x8, [x0, #184]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    ldr x6, [x0, #192]
    ldr x7, [x0, #200]
    add x6, x6, x7
    ldr x7, [x0, #208]
    ldr x8, [x0, #216]
    add x7, x7, x8
    eor x6, x6, x7
    ldr x7, [x0, #224]
    ldr x8, [x0, #232]
    add x7, x7, x8
    ldr x8, [x0, #240]
    ldr x9, [x0, #248]
    add x8, x8, x9
    eor x7, x7, x8
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [sp, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [sp, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [sp, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [sp, #136]
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #20
    str x10, [sp, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [sp, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [sp, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [sp, #152]
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #9
    eor x10, x10, x11
    ror x10, x10, #24
    str x10, [sp, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #10
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [sp, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #11
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [sp, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #12
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [sp, #168]
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #13
    eor x10, x10, x11
    ror x10, x10, #28
    str x10, [sp, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #14
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [sp, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #15
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [sp, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #16
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [sp, #184]
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #17
    eor x10, x10, x11
    ror x10, x10, #32
    str x10, [sp, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #18
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [sp, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #19
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [sp, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #20
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [sp, #200]
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #21
    eor x10, x10, x11
    ror x10, x10, #36
    str x10, [sp, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #22
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [sp, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #23
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [sp, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #24
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [sp, #216]
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #25
    eor x10, x10, x11
    ror x10, x10, #40
    str x10, [sp, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #26
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [sp, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #27
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [sp, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #28
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [sp, #232]
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #29
    eor x10, x10, x11
    ror x10, x10, #44
    str x10, [sp, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #30
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [sp, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #31
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [sp, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #32
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [sp, #248]
    ldp x10, x11, [sp, #0]
    stp x10, x11, [x0, #0]
    ldp x10, x11, [sp, #16]
    stp x10, x11, [x0, #16]
    ldp x10, x11, [sp, #32]
    stp x10, x11, [x0, #32]
    ldp x10, x11, [sp, #48]
    stp x10, x11, [x0, #48]
    ldp x10, x11, [sp, #64]
    stp x10, x11, [x0, #64]
    ldp x10, x11, [sp, #80]
    stp x10, x11, [x0, #80]
    ldp x10, x11, [sp, #96]
    stp x10, x11, [x0, #96]
    ldp x10, x11, [sp, #112]
    stp x10, x11, [x0, #112]
    ldp x10, x11, [sp, #128]
    stp x10, x11, [x0, #128]
    ldp x10, x11, [sp, #144]
    stp x10, x11, [x0, #144]
    ldp x10, x11, [sp, #160]
    stp x10, x11, [x0, #160]
    ldp x10, x11, [sp, #176]
    stp x10, x11, [x0, #176]
    ldp x10, x11, [sp, #192]
    stp x10, x11, [x0, #192]
    ldp x10, x11, [sp, #208]
    stp x10, x11, [x0, #208]
    ldp x10, x11, [sp, #224]
    stp x10, x11, [x0, #224]
    ldp x10, x11, [sp, #240]
    stp x10, x11, [x0, #240]
    subs w17, w17, #1
    b.ne L_iphe_round
    add sp, sp, #256
    ret
