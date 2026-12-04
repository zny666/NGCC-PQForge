/* c03: published scalar arithmetic, stage ping-pong and paired reduction loads. */
#ifdef __APPLE__
#define FN _pqf_iphe
#define ROUNDS _pqf_iphe_rounds
#define ABSORB _pqf_iphe_absorb
#else
#define FN pqf_iphe
#define ROUNDS pqf_iphe_rounds
#define ABSORB pqf_iphe_absorb
#endif
.text
.p2align 4
.globl FN
FN:
    mov w2, #5
    b ROUNDS
.p2align 4
.globl ROUNDS
ROUNDS:
    cbz w2, L_iphe_return
    cmp w2, #5
    b.hi L_iphe_return
    sub sp, sp, #256
    mov x12, x0
    mov x3, sp
    mov w17, w2
    add x2, x1, #168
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
    ldp x4, x5, [x0, #0]
    add x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [x3, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [x3, #192]
    ldp x4, x5, [x0, #16]
    add x4, x4, x5
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #18
    str x10, [x3, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [x3, #200]
    ldp x4, x5, [x0, #32]
    add x4, x4, x5
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #36
    str x10, [x3, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [x3, #208]
    ldp x4, x5, [x0, #48]
    add x4, x4, x5
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #22
    str x10, [x3, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [x3, #216]
    ldp x4, x5, [x0, #64]
    add x4, x4, x5
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #40
    str x10, [x3, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [x3, #224]
    ldp x4, x5, [x0, #80]
    add x4, x4, x5
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #26
    str x10, [x3, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [x3, #232]
    ldp x4, x5, [x0, #96]
    add x4, x4, x5
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #44
    str x10, [x3, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [x3, #240]
    ldp x4, x5, [x0, #112]
    add x4, x4, x5
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #30
    str x10, [x3, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [x3, #248]
    ldp x4, x5, [x0, #128]
    add x4, x4, x5
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #24
    str x10, [x3, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [x3, #160]
    ldp x4, x5, [x0, #144]
    add x4, x4, x5
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #42
    str x10, [x3, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [x3, #168]
    ldp x4, x5, [x0, #160]
    add x4, x4, x5
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #28
    str x10, [x3, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [x3, #176]
    ldp x4, x5, [x0, #176]
    add x4, x4, x5
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #46
    str x10, [x3, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [x3, #184]
    ldp x4, x5, [x0, #192]
    add x4, x4, x5
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #20
    str x10, [x3, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [x3, #144]
    ldp x4, x5, [x0, #208]
    add x4, x4, x5
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #38
    str x10, [x3, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [x3, #152]
    ldp x4, x5, [x0, #224]
    add x4, x4, x5
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #34
    str x10, [x3, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [x3, #136]
    ldp x4, x5, [x0, #240]
    add x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [x3, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [x3, #128]
    mov x13, x0
    mov x0, x3
    mov x3, x13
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
    ldp x4, x5, [x0, #0]
    add x4, x4, x5
    ldp x5, x6, [x0, #16]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [x3, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [x3, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [x3, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [x3, #200]
    ldp x4, x5, [x0, #32]
    add x4, x4, x5
    ldp x5, x6, [x0, #48]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #36
    str x10, [x3, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [x3, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [x3, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [x3, #216]
    ldp x4, x5, [x0, #64]
    add x4, x4, x5
    ldp x5, x6, [x0, #80]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #40
    str x10, [x3, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [x3, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [x3, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [x3, #232]
    ldp x4, x5, [x0, #96]
    add x4, x4, x5
    ldp x5, x6, [x0, #112]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #44
    str x10, [x3, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [x3, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [x3, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [x3, #248]
    ldp x4, x5, [x0, #128]
    add x4, x4, x5
    ldp x5, x6, [x0, #144]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #24
    str x10, [x3, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [x3, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [x3, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [x3, #168]
    ldp x4, x5, [x0, #160]
    add x4, x4, x5
    ldp x5, x6, [x0, #176]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #28
    str x10, [x3, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [x3, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [x3, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [x3, #184]
    ldp x4, x5, [x0, #192]
    add x4, x4, x5
    ldp x5, x6, [x0, #208]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #20
    str x10, [x3, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [x3, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [x3, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [x3, #152]
    ldp x4, x5, [x0, #224]
    add x4, x4, x5
    ldp x5, x6, [x0, #240]
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [x3, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [x3, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [x3, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [x3, #136]
    mov x13, x0
    mov x0, x3
    mov x3, x13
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
    ldp x4, x5, [x0, #0]
    add x4, x4, x5
    ldp x5, x6, [x0, #16]
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #32]
    add x5, x5, x6
    ldp x6, x7, [x0, #48]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [x3, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [x3, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [x3, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [x3, #200]
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #36
    str x10, [x3, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [x3, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [x3, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [x3, #216]
    ldp x4, x5, [x0, #64]
    add x4, x4, x5
    ldp x5, x6, [x0, #80]
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #96]
    add x5, x5, x6
    ldp x6, x7, [x0, #112]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #40
    str x10, [x3, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [x3, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [x3, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [x3, #232]
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #44
    str x10, [x3, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [x3, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [x3, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [x3, #248]
    ldp x4, x5, [x0, #128]
    add x4, x4, x5
    ldp x5, x6, [x0, #144]
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #160]
    add x5, x5, x6
    ldp x6, x7, [x0, #176]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #24
    str x10, [x3, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [x3, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [x3, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [x3, #168]
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #28
    str x10, [x3, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [x3, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [x3, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [x3, #184]
    ldp x4, x5, [x0, #192]
    add x4, x4, x5
    ldp x5, x6, [x0, #208]
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #224]
    add x5, x5, x6
    ldp x6, x7, [x0, #240]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [x3, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [x3, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [x3, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [x3, #136]
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #20
    str x10, [x3, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [x3, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [x3, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [x3, #152]
    mov x13, x0
    mov x0, x3
    mov x3, x13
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
    ldp x4, x5, [x0, #0]
    add x4, x4, x5
    ldp x5, x6, [x0, #16]
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #32]
    add x5, x5, x6
    ldp x6, x7, [x0, #48]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldp x5, x6, [x0, #64]
    add x5, x5, x6
    ldp x6, x7, [x0, #80]
    add x6, x6, x7
    eor x5, x5, x6
    ldp x6, x7, [x0, #96]
    add x6, x6, x7
    ldp x7, x8, [x0, #112]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #32
    str x10, [x3, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [x3, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [x3, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [x3, #200]
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #36
    str x10, [x3, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [x3, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [x3, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [x3, #216]
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #9
    eor x10, x10, x11
    ror x10, x10, #40
    str x10, [x3, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #10
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [x3, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #11
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [x3, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #12
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [x3, #232]
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #13
    eor x10, x10, x11
    ror x10, x10, #44
    str x10, [x3, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #14
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [x3, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #15
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [x3, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #16
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [x3, #248]
    ldp x4, x5, [x0, #128]
    add x4, x4, x5
    ldp x5, x6, [x0, #144]
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #160]
    add x5, x5, x6
    ldp x6, x7, [x0, #176]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldp x5, x6, [x0, #192]
    add x5, x5, x6
    ldp x6, x7, [x0, #208]
    add x6, x6, x7
    eor x5, x5, x6
    ldp x6, x7, [x0, #224]
    add x6, x6, x7
    ldp x7, x8, [x0, #240]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    eor x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [x3, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [x3, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [x3, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [x3, #136]
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #20
    str x10, [x3, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [x3, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [x3, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [x3, #152]
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #9
    eor x10, x10, x11
    ror x10, x10, #24
    str x10, [x3, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #10
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [x3, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #11
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [x3, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #12
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [x3, #168]
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #13
    eor x10, x10, x11
    ror x10, x10, #28
    str x10, [x3, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #14
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [x3, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #15
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [x3, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #16
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [x3, #184]
    mov x13, x0
    mov x0, x3
    mov x3, x13
    ldr x15, [x1, #160]
    eor x15, x15, x16
    ldr x10, [x0, #0]
    ldr x11, [x1, #0]
    eor x10, x10, x11
    eor x10, x10, x15
    str x10, [x0, #0]
    ldp x4, x5, [x0, #0]
    add x4, x4, x5
    ldp x5, x6, [x0, #16]
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #32]
    add x5, x5, x6
    ldp x6, x7, [x0, #48]
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldp x5, x6, [x0, #64]
    add x5, x5, x6
    ldp x6, x7, [x0, #80]
    add x6, x6, x7
    eor x5, x5, x6
    ldp x6, x7, [x0, #96]
    add x6, x6, x7
    ldp x7, x8, [x0, #112]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    eor x4, x4, x5
    ldp x5, x6, [x0, #128]
    add x5, x5, x6
    ldp x6, x7, [x0, #144]
    add x6, x6, x7
    eor x5, x5, x6
    ldp x6, x7, [x0, #160]
    add x6, x6, x7
    ldp x7, x8, [x0, #176]
    add x7, x7, x8
    eor x6, x6, x7
    add x5, x5, x6
    ldp x6, x7, [x0, #192]
    add x6, x6, x7
    ldp x7, x8, [x0, #208]
    add x7, x7, x8
    eor x6, x6, x7
    ldp x7, x8, [x0, #224]
    add x7, x7, x8
    ldp x8, x9, [x0, #240]
    add x8, x8, x9
    eor x7, x7, x8
    add x6, x6, x7
    eor x5, x5, x6
    add x4, x4, x5
    ldr x10, [x0, #0]
    add x11, x4, x4, lsl #1
    add x10, x10, x11
    ror x10, x10, #48
    str x10, [x3, #0]
    ldr x10, [x0, #8]
    add x11, x4, x4, lsl #2
    eor x10, x10, x11
    ror x10, x10, #41
    str x10, [x3, #128]
    ldr x10, [x0, #16]
    add x11, x4, x4, lsl #3
    eor x10, x10, x11
    ror x10, x10, #34
    str x10, [x3, #8]
    ldr x10, [x0, #24]
    add x11, x4, x4, lsl #4
    eor x10, x10, x11
    ror x10, x10, #27
    str x10, [x3, #136]
    ldr x10, [x0, #32]
    add x11, x4, x4, lsl #5
    eor x10, x10, x11
    ror x10, x10, #20
    str x10, [x3, #16]
    ldr x10, [x0, #40]
    add x11, x4, x4, lsl #6
    eor x10, x10, x11
    ror x10, x10, #45
    str x10, [x3, #144]
    ldr x10, [x0, #48]
    add x11, x4, x4, lsl #7
    eor x10, x10, x11
    ror x10, x10, #38
    str x10, [x3, #24]
    ldr x10, [x0, #56]
    add x11, x4, x4, lsl #8
    eor x10, x10, x11
    ror x10, x10, #31
    str x10, [x3, #152]
    ldr x10, [x0, #64]
    add x11, x4, x4, lsl #9
    eor x10, x10, x11
    ror x10, x10, #24
    str x10, [x3, #32]
    ldr x10, [x0, #72]
    add x11, x4, x4, lsl #10
    eor x10, x10, x11
    ror x10, x10, #17
    str x10, [x3, #160]
    ldr x10, [x0, #80]
    add x11, x4, x4, lsl #11
    eor x10, x10, x11
    ror x10, x10, #42
    str x10, [x3, #40]
    ldr x10, [x0, #88]
    add x11, x4, x4, lsl #12
    eor x10, x10, x11
    ror x10, x10, #35
    str x10, [x3, #168]
    ldr x10, [x0, #96]
    add x11, x4, x4, lsl #13
    eor x10, x10, x11
    ror x10, x10, #28
    str x10, [x3, #48]
    ldr x10, [x0, #104]
    add x11, x4, x4, lsl #14
    eor x10, x10, x11
    ror x10, x10, #21
    str x10, [x3, #176]
    ldr x10, [x0, #112]
    add x11, x4, x4, lsl #15
    eor x10, x10, x11
    ror x10, x10, #46
    str x10, [x3, #56]
    ldr x10, [x0, #120]
    add x11, x4, x4, lsl #16
    eor x10, x10, x11
    ror x10, x10, #39
    str x10, [x3, #184]
    ldr x10, [x0, #128]
    add x11, x4, x4, lsl #17
    eor x10, x10, x11
    ror x10, x10, #32
    str x10, [x3, #64]
    ldr x10, [x0, #136]
    add x11, x4, x4, lsl #18
    eor x10, x10, x11
    ror x10, x10, #25
    str x10, [x3, #192]
    ldr x10, [x0, #144]
    add x11, x4, x4, lsl #19
    eor x10, x10, x11
    ror x10, x10, #18
    str x10, [x3, #72]
    ldr x10, [x0, #152]
    add x11, x4, x4, lsl #20
    eor x10, x10, x11
    ror x10, x10, #43
    str x10, [x3, #200]
    ldr x10, [x0, #160]
    add x11, x4, x4, lsl #21
    eor x10, x10, x11
    ror x10, x10, #36
    str x10, [x3, #80]
    ldr x10, [x0, #168]
    add x11, x4, x4, lsl #22
    eor x10, x10, x11
    ror x10, x10, #29
    str x10, [x3, #208]
    ldr x10, [x0, #176]
    add x11, x4, x4, lsl #23
    eor x10, x10, x11
    ror x10, x10, #22
    str x10, [x3, #88]
    ldr x10, [x0, #184]
    add x11, x4, x4, lsl #24
    eor x10, x10, x11
    ror x10, x10, #47
    str x10, [x3, #216]
    ldr x10, [x0, #192]
    add x11, x4, x4, lsl #25
    eor x10, x10, x11
    ror x10, x10, #40
    str x10, [x3, #96]
    ldr x10, [x0, #200]
    add x11, x4, x4, lsl #26
    eor x10, x10, x11
    ror x10, x10, #33
    str x10, [x3, #224]
    ldr x10, [x0, #208]
    add x11, x4, x4, lsl #27
    eor x10, x10, x11
    ror x10, x10, #26
    str x10, [x3, #104]
    ldr x10, [x0, #216]
    add x11, x4, x4, lsl #28
    eor x10, x10, x11
    ror x10, x10, #19
    str x10, [x3, #232]
    ldr x10, [x0, #224]
    add x11, x4, x4, lsl #29
    eor x10, x10, x11
    ror x10, x10, #44
    str x10, [x3, #112]
    ldr x10, [x0, #232]
    add x11, x4, x4, lsl #30
    eor x10, x10, x11
    ror x10, x10, #37
    str x10, [x3, #240]
    ldr x10, [x0, #240]
    add x11, x4, x4, lsl #31
    eor x10, x10, x11
    ror x10, x10, #30
    str x10, [x3, #120]
    ldr x10, [x0, #248]
    add x11, x4, x4, lsl #32
    eor x10, x10, x11
    ror x10, x10, #23
    str x10, [x3, #248]
    mov x13, x0
    mov x0, x3
    mov x3, x13
    subs w17, w17, #1
    b.ne L_iphe_round
    cmp x0, x12
    b.eq L_iphe_done
    ldp x10, x11, [x0, #0]
    stp x10, x11, [x12, #0]
    ldp x10, x11, [x0, #16]
    stp x10, x11, [x12, #16]
    ldp x10, x11, [x0, #32]
    stp x10, x11, [x12, #32]
    ldp x10, x11, [x0, #48]
    stp x10, x11, [x12, #48]
    ldp x10, x11, [x0, #64]
    stp x10, x11, [x12, #64]
    ldp x10, x11, [x0, #80]
    stp x10, x11, [x12, #80]
    ldp x10, x11, [x0, #96]
    stp x10, x11, [x12, #96]
    ldp x10, x11, [x0, #112]
    stp x10, x11, [x12, #112]
    ldp x10, x11, [x0, #128]
    stp x10, x11, [x12, #128]
    ldp x10, x11, [x0, #144]
    stp x10, x11, [x12, #144]
    ldp x10, x11, [x0, #160]
    stp x10, x11, [x12, #160]
    ldp x10, x11, [x0, #176]
    stp x10, x11, [x12, #176]
    ldp x10, x11, [x0, #192]
    stp x10, x11, [x12, #192]
    ldp x10, x11, [x0, #208]
    stp x10, x11, [x12, #208]
    ldp x10, x11, [x0, #224]
    stp x10, x11, [x12, #224]
    ldp x10, x11, [x0, #240]
    stp x10, x11, [x12, #240]
L_iphe_done:
    add sp, sp, #256
L_iphe_return:
    ret

/* Exact eight-byte reads, no speculative software look-ahead.
 * x0: state, x1: raw message, w2: words 0..23.
 * Buffers must be disjoint. RBIT + REV reverses bits within each byte.
 */
.p2align 4
.globl ABSORB
ABSORB:
    cbz w2, L_iphe_absorb_return
    cmp w2, #23
    b.hi L_iphe_absorb_return
L_iphe_absorb:
    ldr x4, [x1], #8
    ldr x5, [x0]
    rbit x4, x4
    rev x4, x4
    eor x5, x5, x4
    str x5, [x0], #8
    subs w2, w2, #1
    b.ne L_iphe_absorb
L_iphe_absorb_return:
    ret
