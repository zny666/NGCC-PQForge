#ifdef __APPLE__
#define CNAME(x) _##x
#else
#define CNAME(x) x
#endif
.text
.p2align 2
.globl CNAME(pqf_aigis_fwd_s64)
CNAME(pqf_aigis_fwd_s64):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #128]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #128]
    ldr d0, [x0, #8]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #136]
    ldr d0, [x0, #16]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #144]
    ldr d0, [x0, #24]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #152]
    ldr d0, [x0, #32]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #160]
    ldr d0, [x0, #40]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #168]
    ldr d0, [x0, #48]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #176]
    ldr d0, [x0, #56]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #184]
    ldr d0, [x0, #64]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #192]
    ldr d0, [x0, #72]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #200]
    ldr d0, [x0, #80]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #208]
    ldr d0, [x0, #88]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #216]
    ldr d0, [x0, #96]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #224]
    ldr d0, [x0, #104]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #232]
    ldr d0, [x0, #112]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #240]
    ldr d0, [x0, #120]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #120]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_fwd_s32)
CNAME(pqf_aigis_fwd_s32):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #64]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #64]
    ldr d0, [x0, #8]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #72]
    ldr d0, [x0, #16]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #80]
    ldr d0, [x0, #24]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #88]
    ldr d0, [x0, #32]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #96]
    ldr d0, [x0, #40]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #104]
    ldr d0, [x0, #48]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #112]
    ldr d0, [x0, #56]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #192]
    ldr d0, [x0, #136]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #200]
    ldr d0, [x0, #144]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #208]
    ldr d0, [x0, #152]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #216]
    ldr d0, [x0, #160]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #224]
    ldr d0, [x0, #168]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #232]
    ldr d0, [x0, #176]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #240]
    ldr d0, [x0, #184]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #184]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_fwd_s16)
CNAME(pqf_aigis_fwd_s16):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #32]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #32]
    ldr d0, [x0, #8]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #40]
    ldr d0, [x0, #16]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #48]
    ldr d0, [x0, #24]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #96]
    ldr d0, [x0, #72]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #104]
    ldr d0, [x0, #80]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #112]
    ldr d0, [x0, #88]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #160]
    ldr d0, [x0, #136]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #168]
    ldr d0, [x0, #144]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #176]
    ldr d0, [x0, #152]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #224]
    ldr d0, [x0, #200]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #232]
    ldr d0, [x0, #208]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #240]
    ldr d0, [x0, #216]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #216]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_fwd_s8)
CNAME(pqf_aigis_fwd_s8):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #16]
    ldrsh w9, [x1, #16]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #16]
    ldr d0, [x0, #8]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #16]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #18]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #48]
    ldr d0, [x0, #40]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #18]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #20]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #80]
    ldr d0, [x0, #72]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #20]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #22]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #112]
    ldr d0, [x0, #104]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #22]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #24]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #144]
    ldr d0, [x0, #136]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #24]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #26]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #176]
    ldr d0, [x0, #168]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #26]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #28]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #208]
    ldr d0, [x0, #200]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #28]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #30]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #240]
    ldr d0, [x0, #232]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #30]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #232]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_fwd_s4)
CNAME(pqf_aigis_fwd_s4):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #8]
    ldrsh w9, [x1, #32]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #8]
    ldr d0, [x0, #16]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #34]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #36]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #40]
    ldr d0, [x0, #48]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #38]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #40]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #72]
    ldr d0, [x0, #80]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #42]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #44]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #104]
    ldr d0, [x0, #112]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #46]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #48]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #136]
    ldr d0, [x0, #144]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #50]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #52]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #168]
    ldr d0, [x0, #176]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #54]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #56]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #200]
    ldr d0, [x0, #208]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #58]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #60]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #232]
    ldr d0, [x0, #240]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #62]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #240]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_fwd_s2)
CNAME(pqf_aigis_fwd_s2):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    add x2, x0, #0
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #64]
    ins v2.s[0], w9
    ldrsh w9, [x1, #64]
    ins v2.s[1], w9
    ldrsh w9, [x1, #66]
    ins v2.s[2], w9
    ldrsh w9, [x1, #66]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #16
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #68]
    ins v2.s[0], w9
    ldrsh w9, [x1, #68]
    ins v2.s[1], w9
    ldrsh w9, [x1, #70]
    ins v2.s[2], w9
    ldrsh w9, [x1, #70]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #32
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #72]
    ins v2.s[0], w9
    ldrsh w9, [x1, #72]
    ins v2.s[1], w9
    ldrsh w9, [x1, #74]
    ins v2.s[2], w9
    ldrsh w9, [x1, #74]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #48
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #76]
    ins v2.s[0], w9
    ldrsh w9, [x1, #76]
    ins v2.s[1], w9
    ldrsh w9, [x1, #78]
    ins v2.s[2], w9
    ldrsh w9, [x1, #78]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #64
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #80]
    ins v2.s[0], w9
    ldrsh w9, [x1, #80]
    ins v2.s[1], w9
    ldrsh w9, [x1, #82]
    ins v2.s[2], w9
    ldrsh w9, [x1, #82]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #80
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #84]
    ins v2.s[0], w9
    ldrsh w9, [x1, #84]
    ins v2.s[1], w9
    ldrsh w9, [x1, #86]
    ins v2.s[2], w9
    ldrsh w9, [x1, #86]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #96
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #88]
    ins v2.s[0], w9
    ldrsh w9, [x1, #88]
    ins v2.s[1], w9
    ldrsh w9, [x1, #90]
    ins v2.s[2], w9
    ldrsh w9, [x1, #90]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #112
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #92]
    ins v2.s[0], w9
    ldrsh w9, [x1, #92]
    ins v2.s[1], w9
    ldrsh w9, [x1, #94]
    ins v2.s[2], w9
    ldrsh w9, [x1, #94]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #128
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #96]
    ins v2.s[0], w9
    ldrsh w9, [x1, #96]
    ins v2.s[1], w9
    ldrsh w9, [x1, #98]
    ins v2.s[2], w9
    ldrsh w9, [x1, #98]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #144
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #100]
    ins v2.s[0], w9
    ldrsh w9, [x1, #100]
    ins v2.s[1], w9
    ldrsh w9, [x1, #102]
    ins v2.s[2], w9
    ldrsh w9, [x1, #102]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #160
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #104]
    ins v2.s[0], w9
    ldrsh w9, [x1, #104]
    ins v2.s[1], w9
    ldrsh w9, [x1, #106]
    ins v2.s[2], w9
    ldrsh w9, [x1, #106]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #176
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #108]
    ins v2.s[0], w9
    ldrsh w9, [x1, #108]
    ins v2.s[1], w9
    ldrsh w9, [x1, #110]
    ins v2.s[2], w9
    ldrsh w9, [x1, #110]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #192
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #112]
    ins v2.s[0], w9
    ldrsh w9, [x1, #112]
    ins v2.s[1], w9
    ldrsh w9, [x1, #114]
    ins v2.s[2], w9
    ldrsh w9, [x1, #114]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #208
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #116]
    ins v2.s[0], w9
    ldrsh w9, [x1, #116]
    ins v2.s[1], w9
    ldrsh w9, [x1, #118]
    ins v2.s[2], w9
    ldrsh w9, [x1, #118]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #224
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #120]
    ins v2.s[0], w9
    ldrsh w9, [x1, #120]
    ins v2.s[1], w9
    ldrsh w9, [x1, #122]
    ins v2.s[2], w9
    ldrsh w9, [x1, #122]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #240
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #124]
    ins v2.s[0], w9
    ldrsh w9, [x1, #124]
    ins v2.s[1], w9
    ldrsh w9, [x1, #126]
    ins v2.s[2], w9
    ldrsh w9, [x1, #126]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    ret
.globl CNAME(pqf_aigis_fwd_s1)
CNAME(pqf_aigis_fwd_s1):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    add x2, x0, #0
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #128]
    ins v2.s[0], w9
    ldrsh w9, [x1, #130]
    ins v2.s[1], w9
    ldrsh w9, [x1, #132]
    ins v2.s[2], w9
    ldrsh w9, [x1, #134]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #16
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #136]
    ins v2.s[0], w9
    ldrsh w9, [x1, #138]
    ins v2.s[1], w9
    ldrsh w9, [x1, #140]
    ins v2.s[2], w9
    ldrsh w9, [x1, #142]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #32
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #144]
    ins v2.s[0], w9
    ldrsh w9, [x1, #146]
    ins v2.s[1], w9
    ldrsh w9, [x1, #148]
    ins v2.s[2], w9
    ldrsh w9, [x1, #150]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #48
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #152]
    ins v2.s[0], w9
    ldrsh w9, [x1, #154]
    ins v2.s[1], w9
    ldrsh w9, [x1, #156]
    ins v2.s[2], w9
    ldrsh w9, [x1, #158]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #64
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #160]
    ins v2.s[0], w9
    ldrsh w9, [x1, #162]
    ins v2.s[1], w9
    ldrsh w9, [x1, #164]
    ins v2.s[2], w9
    ldrsh w9, [x1, #166]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #80
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #168]
    ins v2.s[0], w9
    ldrsh w9, [x1, #170]
    ins v2.s[1], w9
    ldrsh w9, [x1, #172]
    ins v2.s[2], w9
    ldrsh w9, [x1, #174]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #96
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #176]
    ins v2.s[0], w9
    ldrsh w9, [x1, #178]
    ins v2.s[1], w9
    ldrsh w9, [x1, #180]
    ins v2.s[2], w9
    ldrsh w9, [x1, #182]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #112
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #184]
    ins v2.s[0], w9
    ldrsh w9, [x1, #186]
    ins v2.s[1], w9
    ldrsh w9, [x1, #188]
    ins v2.s[2], w9
    ldrsh w9, [x1, #190]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #128
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #192]
    ins v2.s[0], w9
    ldrsh w9, [x1, #194]
    ins v2.s[1], w9
    ldrsh w9, [x1, #196]
    ins v2.s[2], w9
    ldrsh w9, [x1, #198]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #144
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #200]
    ins v2.s[0], w9
    ldrsh w9, [x1, #202]
    ins v2.s[1], w9
    ldrsh w9, [x1, #204]
    ins v2.s[2], w9
    ldrsh w9, [x1, #206]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #160
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #208]
    ins v2.s[0], w9
    ldrsh w9, [x1, #210]
    ins v2.s[1], w9
    ldrsh w9, [x1, #212]
    ins v2.s[2], w9
    ldrsh w9, [x1, #214]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #176
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #216]
    ins v2.s[0], w9
    ldrsh w9, [x1, #218]
    ins v2.s[1], w9
    ldrsh w9, [x1, #220]
    ins v2.s[2], w9
    ldrsh w9, [x1, #222]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #192
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #224]
    ins v2.s[0], w9
    ldrsh w9, [x1, #226]
    ins v2.s[1], w9
    ldrsh w9, [x1, #228]
    ins v2.s[2], w9
    ldrsh w9, [x1, #230]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #208
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #232]
    ins v2.s[0], w9
    ldrsh w9, [x1, #234]
    ins v2.s[1], w9
    ldrsh w9, [x1, #236]
    ins v2.s[2], w9
    ldrsh w9, [x1, #238]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #224
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #240]
    ins v2.s[0], w9
    ldrsh w9, [x1, #242]
    ins v2.s[1], w9
    ldrsh w9, [x1, #244]
    ins v2.s[2], w9
    ldrsh w9, [x1, #246]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #240
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #248]
    ins v2.s[0], w9
    ldrsh w9, [x1, #250]
    ins v2.s[1], w9
    ldrsh w9, [x1, #252]
    ins v2.s[2], w9
    ldrsh w9, [x1, #254]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    ret
.globl CNAME(pqf_aigis_fwd128)
CNAME(pqf_aigis_fwd128):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #128]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #128]
    ldr d0, [x0, #8]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #136]
    ldr d0, [x0, #16]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #144]
    ldr d0, [x0, #24]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #152]
    ldr d0, [x0, #32]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #160]
    ldr d0, [x0, #40]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #168]
    ldr d0, [x0, #48]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #176]
    ldr d0, [x0, #56]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #184]
    ldr d0, [x0, #64]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #192]
    ldr d0, [x0, #72]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #200]
    ldr d0, [x0, #80]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #208]
    ldr d0, [x0, #88]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #216]
    ldr d0, [x0, #96]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #224]
    ldr d0, [x0, #104]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #232]
    ldr d0, [x0, #112]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #240]
    ldr d0, [x0, #120]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #2]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #120]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #64]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #64]
    ldr d0, [x0, #8]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #72]
    ldr d0, [x0, #16]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #80]
    ldr d0, [x0, #24]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #88]
    ldr d0, [x0, #32]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #96]
    ldr d0, [x0, #40]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #104]
    ldr d0, [x0, #48]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #112]
    ldr d0, [x0, #56]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #4]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #192]
    ldr d0, [x0, #136]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #200]
    ldr d0, [x0, #144]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #208]
    ldr d0, [x0, #152]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #216]
    ldr d0, [x0, #160]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #224]
    ldr d0, [x0, #168]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #232]
    ldr d0, [x0, #176]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #240]
    ldr d0, [x0, #184]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #6]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #184]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #32]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #32]
    ldr d0, [x0, #8]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #40]
    ldr d0, [x0, #16]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #48]
    ldr d0, [x0, #24]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #8]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #96]
    ldr d0, [x0, #72]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #104]
    ldr d0, [x0, #80]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #112]
    ldr d0, [x0, #88]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #10]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #160]
    ldr d0, [x0, #136]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #168]
    ldr d0, [x0, #144]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #176]
    ldr d0, [x0, #152]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #12]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #224]
    ldr d0, [x0, #200]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #232]
    ldr d0, [x0, #208]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #240]
    ldr d0, [x0, #216]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #14]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #216]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #16]
    ldrsh w9, [x1, #16]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #16]
    ldr d0, [x0, #8]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #16]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #18]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #48]
    ldr d0, [x0, #40]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #18]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #20]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #80]
    ldr d0, [x0, #72]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #20]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #22]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #112]
    ldr d0, [x0, #104]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #22]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #24]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #144]
    ldr d0, [x0, #136]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #24]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #26]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #176]
    ldr d0, [x0, #168]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #26]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #28]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #208]
    ldr d0, [x0, #200]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #28]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #30]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #240]
    ldr d0, [x0, #232]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #30]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #232]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #8]
    ldrsh w9, [x1, #32]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #8]
    ldr d0, [x0, #16]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #34]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #36]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #40]
    ldr d0, [x0, #48]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #38]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #40]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #72]
    ldr d0, [x0, #80]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #42]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #44]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #104]
    ldr d0, [x0, #112]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #46]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #48]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #136]
    ldr d0, [x0, #144]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #50]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #52]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #168]
    ldr d0, [x0, #176]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #54]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #56]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #200]
    ldr d0, [x0, #208]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #58]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #60]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #232]
    ldr d0, [x0, #240]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #62]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #240]
    str d1, [x0, #248]
    add x2, x0, #0
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #64]
    ins v2.s[0], w9
    ldrsh w9, [x1, #64]
    ins v2.s[1], w9
    ldrsh w9, [x1, #66]
    ins v2.s[2], w9
    ldrsh w9, [x1, #66]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #16
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #68]
    ins v2.s[0], w9
    ldrsh w9, [x1, #68]
    ins v2.s[1], w9
    ldrsh w9, [x1, #70]
    ins v2.s[2], w9
    ldrsh w9, [x1, #70]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #32
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #72]
    ins v2.s[0], w9
    ldrsh w9, [x1, #72]
    ins v2.s[1], w9
    ldrsh w9, [x1, #74]
    ins v2.s[2], w9
    ldrsh w9, [x1, #74]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #48
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #76]
    ins v2.s[0], w9
    ldrsh w9, [x1, #76]
    ins v2.s[1], w9
    ldrsh w9, [x1, #78]
    ins v2.s[2], w9
    ldrsh w9, [x1, #78]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #64
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #80]
    ins v2.s[0], w9
    ldrsh w9, [x1, #80]
    ins v2.s[1], w9
    ldrsh w9, [x1, #82]
    ins v2.s[2], w9
    ldrsh w9, [x1, #82]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #80
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #84]
    ins v2.s[0], w9
    ldrsh w9, [x1, #84]
    ins v2.s[1], w9
    ldrsh w9, [x1, #86]
    ins v2.s[2], w9
    ldrsh w9, [x1, #86]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #96
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #88]
    ins v2.s[0], w9
    ldrsh w9, [x1, #88]
    ins v2.s[1], w9
    ldrsh w9, [x1, #90]
    ins v2.s[2], w9
    ldrsh w9, [x1, #90]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #112
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #92]
    ins v2.s[0], w9
    ldrsh w9, [x1, #92]
    ins v2.s[1], w9
    ldrsh w9, [x1, #94]
    ins v2.s[2], w9
    ldrsh w9, [x1, #94]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #128
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #96]
    ins v2.s[0], w9
    ldrsh w9, [x1, #96]
    ins v2.s[1], w9
    ldrsh w9, [x1, #98]
    ins v2.s[2], w9
    ldrsh w9, [x1, #98]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #144
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #100]
    ins v2.s[0], w9
    ldrsh w9, [x1, #100]
    ins v2.s[1], w9
    ldrsh w9, [x1, #102]
    ins v2.s[2], w9
    ldrsh w9, [x1, #102]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #160
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #104]
    ins v2.s[0], w9
    ldrsh w9, [x1, #104]
    ins v2.s[1], w9
    ldrsh w9, [x1, #106]
    ins v2.s[2], w9
    ldrsh w9, [x1, #106]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #176
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #108]
    ins v2.s[0], w9
    ldrsh w9, [x1, #108]
    ins v2.s[1], w9
    ldrsh w9, [x1, #110]
    ins v2.s[2], w9
    ldrsh w9, [x1, #110]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #192
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #112]
    ins v2.s[0], w9
    ldrsh w9, [x1, #112]
    ins v2.s[1], w9
    ldrsh w9, [x1, #114]
    ins v2.s[2], w9
    ldrsh w9, [x1, #114]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #208
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #116]
    ins v2.s[0], w9
    ldrsh w9, [x1, #116]
    ins v2.s[1], w9
    ldrsh w9, [x1, #118]
    ins v2.s[2], w9
    ldrsh w9, [x1, #118]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #224
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #120]
    ins v2.s[0], w9
    ldrsh w9, [x1, #120]
    ins v2.s[1], w9
    ldrsh w9, [x1, #122]
    ins v2.s[2], w9
    ldrsh w9, [x1, #122]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #240
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #124]
    ins v2.s[0], w9
    ldrsh w9, [x1, #124]
    ins v2.s[1], w9
    ldrsh w9, [x1, #126]
    ins v2.s[2], w9
    ldrsh w9, [x1, #126]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #0
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #128]
    ins v2.s[0], w9
    ldrsh w9, [x1, #130]
    ins v2.s[1], w9
    ldrsh w9, [x1, #132]
    ins v2.s[2], w9
    ldrsh w9, [x1, #134]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #16
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #136]
    ins v2.s[0], w9
    ldrsh w9, [x1, #138]
    ins v2.s[1], w9
    ldrsh w9, [x1, #140]
    ins v2.s[2], w9
    ldrsh w9, [x1, #142]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #32
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #144]
    ins v2.s[0], w9
    ldrsh w9, [x1, #146]
    ins v2.s[1], w9
    ldrsh w9, [x1, #148]
    ins v2.s[2], w9
    ldrsh w9, [x1, #150]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #48
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #152]
    ins v2.s[0], w9
    ldrsh w9, [x1, #154]
    ins v2.s[1], w9
    ldrsh w9, [x1, #156]
    ins v2.s[2], w9
    ldrsh w9, [x1, #158]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #64
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #160]
    ins v2.s[0], w9
    ldrsh w9, [x1, #162]
    ins v2.s[1], w9
    ldrsh w9, [x1, #164]
    ins v2.s[2], w9
    ldrsh w9, [x1, #166]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #80
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #168]
    ins v2.s[0], w9
    ldrsh w9, [x1, #170]
    ins v2.s[1], w9
    ldrsh w9, [x1, #172]
    ins v2.s[2], w9
    ldrsh w9, [x1, #174]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #96
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #176]
    ins v2.s[0], w9
    ldrsh w9, [x1, #178]
    ins v2.s[1], w9
    ldrsh w9, [x1, #180]
    ins v2.s[2], w9
    ldrsh w9, [x1, #182]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #112
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #184]
    ins v2.s[0], w9
    ldrsh w9, [x1, #186]
    ins v2.s[1], w9
    ldrsh w9, [x1, #188]
    ins v2.s[2], w9
    ldrsh w9, [x1, #190]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #128
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #192]
    ins v2.s[0], w9
    ldrsh w9, [x1, #194]
    ins v2.s[1], w9
    ldrsh w9, [x1, #196]
    ins v2.s[2], w9
    ldrsh w9, [x1, #198]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #144
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #200]
    ins v2.s[0], w9
    ldrsh w9, [x1, #202]
    ins v2.s[1], w9
    ldrsh w9, [x1, #204]
    ins v2.s[2], w9
    ldrsh w9, [x1, #206]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #160
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #208]
    ins v2.s[0], w9
    ldrsh w9, [x1, #210]
    ins v2.s[1], w9
    ldrsh w9, [x1, #212]
    ins v2.s[2], w9
    ldrsh w9, [x1, #214]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #176
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #216]
    ins v2.s[0], w9
    ldrsh w9, [x1, #218]
    ins v2.s[1], w9
    ldrsh w9, [x1, #220]
    ins v2.s[2], w9
    ldrsh w9, [x1, #222]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #192
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #224]
    ins v2.s[0], w9
    ldrsh w9, [x1, #226]
    ins v2.s[1], w9
    ldrsh w9, [x1, #228]
    ins v2.s[2], w9
    ldrsh w9, [x1, #230]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #208
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #232]
    ins v2.s[0], w9
    ldrsh w9, [x1, #234]
    ins v2.s[1], w9
    ldrsh w9, [x1, #236]
    ins v2.s[2], w9
    ldrsh w9, [x1, #238]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #224
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #240]
    ins v2.s[0], w9
    ldrsh w9, [x1, #242]
    ins v2.s[1], w9
    ldrsh w9, [x1, #244]
    ins v2.s[2], w9
    ldrsh w9, [x1, #246]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #240
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #248]
    ins v2.s[0], w9
    ldrsh w9, [x1, #250]
    ins v2.s[1], w9
    ldrsh w9, [x1, #252]
    ins v2.s[2], w9
    ldrsh w9, [x1, #254]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    mul v1.4s, v1.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mov v1.16b, v3.16b
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    mul v27.4s, v1.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v1.4s, v27.4s, v28.4s
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    ret
.globl CNAME(pqf_aigis_inv_s1)
CNAME(pqf_aigis_inv_s1):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    add x2, x0, #0
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #0]
    ins v2.s[0], w9
    ldrsh w9, [x1, #2]
    ins v2.s[1], w9
    ldrsh w9, [x1, #4]
    ins v2.s[2], w9
    ldrsh w9, [x1, #6]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #16
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #8]
    ins v2.s[0], w9
    ldrsh w9, [x1, #10]
    ins v2.s[1], w9
    ldrsh w9, [x1, #12]
    ins v2.s[2], w9
    ldrsh w9, [x1, #14]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #32
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #16]
    ins v2.s[0], w9
    ldrsh w9, [x1, #18]
    ins v2.s[1], w9
    ldrsh w9, [x1, #20]
    ins v2.s[2], w9
    ldrsh w9, [x1, #22]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #48
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #24]
    ins v2.s[0], w9
    ldrsh w9, [x1, #26]
    ins v2.s[1], w9
    ldrsh w9, [x1, #28]
    ins v2.s[2], w9
    ldrsh w9, [x1, #30]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #64
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #32]
    ins v2.s[0], w9
    ldrsh w9, [x1, #34]
    ins v2.s[1], w9
    ldrsh w9, [x1, #36]
    ins v2.s[2], w9
    ldrsh w9, [x1, #38]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #80
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #40]
    ins v2.s[0], w9
    ldrsh w9, [x1, #42]
    ins v2.s[1], w9
    ldrsh w9, [x1, #44]
    ins v2.s[2], w9
    ldrsh w9, [x1, #46]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #96
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #48]
    ins v2.s[0], w9
    ldrsh w9, [x1, #50]
    ins v2.s[1], w9
    ldrsh w9, [x1, #52]
    ins v2.s[2], w9
    ldrsh w9, [x1, #54]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #112
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #56]
    ins v2.s[0], w9
    ldrsh w9, [x1, #58]
    ins v2.s[1], w9
    ldrsh w9, [x1, #60]
    ins v2.s[2], w9
    ldrsh w9, [x1, #62]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #128
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #64]
    ins v2.s[0], w9
    ldrsh w9, [x1, #66]
    ins v2.s[1], w9
    ldrsh w9, [x1, #68]
    ins v2.s[2], w9
    ldrsh w9, [x1, #70]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #144
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #72]
    ins v2.s[0], w9
    ldrsh w9, [x1, #74]
    ins v2.s[1], w9
    ldrsh w9, [x1, #76]
    ins v2.s[2], w9
    ldrsh w9, [x1, #78]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #160
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #80]
    ins v2.s[0], w9
    ldrsh w9, [x1, #82]
    ins v2.s[1], w9
    ldrsh w9, [x1, #84]
    ins v2.s[2], w9
    ldrsh w9, [x1, #86]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #176
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #88]
    ins v2.s[0], w9
    ldrsh w9, [x1, #90]
    ins v2.s[1], w9
    ldrsh w9, [x1, #92]
    ins v2.s[2], w9
    ldrsh w9, [x1, #94]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #192
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #96]
    ins v2.s[0], w9
    ldrsh w9, [x1, #98]
    ins v2.s[1], w9
    ldrsh w9, [x1, #100]
    ins v2.s[2], w9
    ldrsh w9, [x1, #102]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #208
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #104]
    ins v2.s[0], w9
    ldrsh w9, [x1, #106]
    ins v2.s[1], w9
    ldrsh w9, [x1, #108]
    ins v2.s[2], w9
    ldrsh w9, [x1, #110]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #224
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #112]
    ins v2.s[0], w9
    ldrsh w9, [x1, #114]
    ins v2.s[1], w9
    ldrsh w9, [x1, #116]
    ins v2.s[2], w9
    ldrsh w9, [x1, #118]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #240
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #120]
    ins v2.s[0], w9
    ldrsh w9, [x1, #122]
    ins v2.s[1], w9
    ldrsh w9, [x1, #124]
    ins v2.s[2], w9
    ldrsh w9, [x1, #126]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    ret
.globl CNAME(pqf_aigis_inv_s2)
CNAME(pqf_aigis_inv_s2):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    add x2, x0, #0
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #128]
    ins v2.s[0], w9
    ldrsh w9, [x1, #128]
    ins v2.s[1], w9
    ldrsh w9, [x1, #130]
    ins v2.s[2], w9
    ldrsh w9, [x1, #130]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #16
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #132]
    ins v2.s[0], w9
    ldrsh w9, [x1, #132]
    ins v2.s[1], w9
    ldrsh w9, [x1, #134]
    ins v2.s[2], w9
    ldrsh w9, [x1, #134]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #32
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #136]
    ins v2.s[0], w9
    ldrsh w9, [x1, #136]
    ins v2.s[1], w9
    ldrsh w9, [x1, #138]
    ins v2.s[2], w9
    ldrsh w9, [x1, #138]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #48
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #140]
    ins v2.s[0], w9
    ldrsh w9, [x1, #140]
    ins v2.s[1], w9
    ldrsh w9, [x1, #142]
    ins v2.s[2], w9
    ldrsh w9, [x1, #142]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #64
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #144]
    ins v2.s[0], w9
    ldrsh w9, [x1, #144]
    ins v2.s[1], w9
    ldrsh w9, [x1, #146]
    ins v2.s[2], w9
    ldrsh w9, [x1, #146]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #80
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #148]
    ins v2.s[0], w9
    ldrsh w9, [x1, #148]
    ins v2.s[1], w9
    ldrsh w9, [x1, #150]
    ins v2.s[2], w9
    ldrsh w9, [x1, #150]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #96
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #152]
    ins v2.s[0], w9
    ldrsh w9, [x1, #152]
    ins v2.s[1], w9
    ldrsh w9, [x1, #154]
    ins v2.s[2], w9
    ldrsh w9, [x1, #154]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #112
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #156]
    ins v2.s[0], w9
    ldrsh w9, [x1, #156]
    ins v2.s[1], w9
    ldrsh w9, [x1, #158]
    ins v2.s[2], w9
    ldrsh w9, [x1, #158]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #128
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #160]
    ins v2.s[0], w9
    ldrsh w9, [x1, #160]
    ins v2.s[1], w9
    ldrsh w9, [x1, #162]
    ins v2.s[2], w9
    ldrsh w9, [x1, #162]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #144
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #164]
    ins v2.s[0], w9
    ldrsh w9, [x1, #164]
    ins v2.s[1], w9
    ldrsh w9, [x1, #166]
    ins v2.s[2], w9
    ldrsh w9, [x1, #166]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #160
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #168]
    ins v2.s[0], w9
    ldrsh w9, [x1, #168]
    ins v2.s[1], w9
    ldrsh w9, [x1, #170]
    ins v2.s[2], w9
    ldrsh w9, [x1, #170]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #176
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #172]
    ins v2.s[0], w9
    ldrsh w9, [x1, #172]
    ins v2.s[1], w9
    ldrsh w9, [x1, #174]
    ins v2.s[2], w9
    ldrsh w9, [x1, #174]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #192
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #176]
    ins v2.s[0], w9
    ldrsh w9, [x1, #176]
    ins v2.s[1], w9
    ldrsh w9, [x1, #178]
    ins v2.s[2], w9
    ldrsh w9, [x1, #178]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #208
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #180]
    ins v2.s[0], w9
    ldrsh w9, [x1, #180]
    ins v2.s[1], w9
    ldrsh w9, [x1, #182]
    ins v2.s[2], w9
    ldrsh w9, [x1, #182]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #224
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #184]
    ins v2.s[0], w9
    ldrsh w9, [x1, #184]
    ins v2.s[1], w9
    ldrsh w9, [x1, #186]
    ins v2.s[2], w9
    ldrsh w9, [x1, #186]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #240
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #188]
    ins v2.s[0], w9
    ldrsh w9, [x1, #188]
    ins v2.s[1], w9
    ldrsh w9, [x1, #190]
    ins v2.s[2], w9
    ldrsh w9, [x1, #190]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    ret
.globl CNAME(pqf_aigis_inv_s4)
CNAME(pqf_aigis_inv_s4):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #8]
    ldrsh w9, [x1, #192]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #8]
    ldr d0, [x0, #16]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #194]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #196]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #40]
    ldr d0, [x0, #48]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #198]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #200]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #72]
    ldr d0, [x0, #80]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #202]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #204]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #104]
    ldr d0, [x0, #112]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #206]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #208]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #136]
    ldr d0, [x0, #144]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #210]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #212]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #168]
    ldr d0, [x0, #176]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #214]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #216]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #200]
    ldr d0, [x0, #208]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #218]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #220]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #232]
    ldr d0, [x0, #240]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #222]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #240]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_inv_s8)
CNAME(pqf_aigis_inv_s8):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #16]
    ldrsh w9, [x1, #224]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #16]
    ldr d0, [x0, #8]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #224]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #226]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #48]
    ldr d0, [x0, #40]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #226]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #228]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #80]
    ldr d0, [x0, #72]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #228]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #230]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #112]
    ldr d0, [x0, #104]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #230]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #232]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #144]
    ldr d0, [x0, #136]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #232]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #234]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #176]
    ldr d0, [x0, #168]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #234]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #236]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #208]
    ldr d0, [x0, #200]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #236]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #238]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #240]
    ldr d0, [x0, #232]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #238]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #232]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_inv_s16)
CNAME(pqf_aigis_inv_s16):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #32]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #32]
    ldr d0, [x0, #8]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #40]
    ldr d0, [x0, #16]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #48]
    ldr d0, [x0, #24]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #96]
    ldr d0, [x0, #72]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #104]
    ldr d0, [x0, #80]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #112]
    ldr d0, [x0, #88]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #160]
    ldr d0, [x0, #136]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #168]
    ldr d0, [x0, #144]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #176]
    ldr d0, [x0, #152]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #224]
    ldr d0, [x0, #200]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #232]
    ldr d0, [x0, #208]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #240]
    ldr d0, [x0, #216]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #216]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_inv_s32)
CNAME(pqf_aigis_inv_s32):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #64]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #64]
    ldr d0, [x0, #8]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #72]
    ldr d0, [x0, #16]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #80]
    ldr d0, [x0, #24]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #88]
    ldr d0, [x0, #32]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #96]
    ldr d0, [x0, #40]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #104]
    ldr d0, [x0, #48]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #112]
    ldr d0, [x0, #56]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #192]
    ldr d0, [x0, #136]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #200]
    ldr d0, [x0, #144]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #208]
    ldr d0, [x0, #152]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #216]
    ldr d0, [x0, #160]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #224]
    ldr d0, [x0, #168]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #232]
    ldr d0, [x0, #176]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #240]
    ldr d0, [x0, #184]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #184]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_inv_s64)
CNAME(pqf_aigis_inv_s64):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    ldr d0, [x0, #0]
    ldr d1, [x0, #128]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #128]
    ldr d0, [x0, #8]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #136]
    ldr d0, [x0, #16]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #144]
    ldr d0, [x0, #24]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #152]
    ldr d0, [x0, #32]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #160]
    ldr d0, [x0, #40]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #168]
    ldr d0, [x0, #48]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #176]
    ldr d0, [x0, #56]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #184]
    ldr d0, [x0, #64]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #192]
    ldr d0, [x0, #72]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #200]
    ldr d0, [x0, #80]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #208]
    ldr d0, [x0, #88]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #216]
    ldr d0, [x0, #96]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #224]
    ldr d0, [x0, #104]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #232]
    ldr d0, [x0, #112]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #240]
    ldr d0, [x0, #120]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #120]
    str d1, [x0, #248]
    ret
.globl CNAME(pqf_aigis_inv128)
CNAME(pqf_aigis_inv128):
    mov w9, #3329
    dup v28.4s, w9
    mov w9, #62209
    dup v29.4s, w9
    mov w9, #9
    dup v30.4s, w9
    mov w9, #16384
    dup v31.4s, w9
    add x2, x0, #0
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #0]
    ins v2.s[0], w9
    ldrsh w9, [x1, #2]
    ins v2.s[1], w9
    ldrsh w9, [x1, #4]
    ins v2.s[2], w9
    ldrsh w9, [x1, #6]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #16
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #8]
    ins v2.s[0], w9
    ldrsh w9, [x1, #10]
    ins v2.s[1], w9
    ldrsh w9, [x1, #12]
    ins v2.s[2], w9
    ldrsh w9, [x1, #14]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #32
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #16]
    ins v2.s[0], w9
    ldrsh w9, [x1, #18]
    ins v2.s[1], w9
    ldrsh w9, [x1, #20]
    ins v2.s[2], w9
    ldrsh w9, [x1, #22]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #48
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #24]
    ins v2.s[0], w9
    ldrsh w9, [x1, #26]
    ins v2.s[1], w9
    ldrsh w9, [x1, #28]
    ins v2.s[2], w9
    ldrsh w9, [x1, #30]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #64
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #32]
    ins v2.s[0], w9
    ldrsh w9, [x1, #34]
    ins v2.s[1], w9
    ldrsh w9, [x1, #36]
    ins v2.s[2], w9
    ldrsh w9, [x1, #38]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #80
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #40]
    ins v2.s[0], w9
    ldrsh w9, [x1, #42]
    ins v2.s[1], w9
    ldrsh w9, [x1, #44]
    ins v2.s[2], w9
    ldrsh w9, [x1, #46]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #96
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #48]
    ins v2.s[0], w9
    ldrsh w9, [x1, #50]
    ins v2.s[1], w9
    ldrsh w9, [x1, #52]
    ins v2.s[2], w9
    ldrsh w9, [x1, #54]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #112
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #56]
    ins v2.s[0], w9
    ldrsh w9, [x1, #58]
    ins v2.s[1], w9
    ldrsh w9, [x1, #60]
    ins v2.s[2], w9
    ldrsh w9, [x1, #62]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #128
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #64]
    ins v2.s[0], w9
    ldrsh w9, [x1, #66]
    ins v2.s[1], w9
    ldrsh w9, [x1, #68]
    ins v2.s[2], w9
    ldrsh w9, [x1, #70]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #144
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #72]
    ins v2.s[0], w9
    ldrsh w9, [x1, #74]
    ins v2.s[1], w9
    ldrsh w9, [x1, #76]
    ins v2.s[2], w9
    ldrsh w9, [x1, #78]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #160
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #80]
    ins v2.s[0], w9
    ldrsh w9, [x1, #82]
    ins v2.s[1], w9
    ldrsh w9, [x1, #84]
    ins v2.s[2], w9
    ldrsh w9, [x1, #86]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #176
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #88]
    ins v2.s[0], w9
    ldrsh w9, [x1, #90]
    ins v2.s[1], w9
    ldrsh w9, [x1, #92]
    ins v2.s[2], w9
    ldrsh w9, [x1, #94]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #192
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #96]
    ins v2.s[0], w9
    ldrsh w9, [x1, #98]
    ins v2.s[1], w9
    ldrsh w9, [x1, #100]
    ins v2.s[2], w9
    ldrsh w9, [x1, #102]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #208
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #104]
    ins v2.s[0], w9
    ldrsh w9, [x1, #106]
    ins v2.s[1], w9
    ldrsh w9, [x1, #108]
    ins v2.s[2], w9
    ldrsh w9, [x1, #110]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #224
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #112]
    ins v2.s[0], w9
    ldrsh w9, [x1, #114]
    ins v2.s[1], w9
    ldrsh w9, [x1, #116]
    ins v2.s[2], w9
    ldrsh w9, [x1, #118]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #240
    ld2 {v0.4h, v1.4h}, [x2]
    ldrsh w9, [x1, #120]
    ins v2.s[0], w9
    ldrsh w9, [x1, #122]
    ins v2.s[1], w9
    ldrsh w9, [x1, #124]
    ins v2.s[2], w9
    ldrsh w9, [x1, #126]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.4h, v1.4h}, [x2]
    add x2, x0, #0
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #128]
    ins v2.s[0], w9
    ldrsh w9, [x1, #128]
    ins v2.s[1], w9
    ldrsh w9, [x1, #130]
    ins v2.s[2], w9
    ldrsh w9, [x1, #130]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #16
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #132]
    ins v2.s[0], w9
    ldrsh w9, [x1, #132]
    ins v2.s[1], w9
    ldrsh w9, [x1, #134]
    ins v2.s[2], w9
    ldrsh w9, [x1, #134]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #32
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #136]
    ins v2.s[0], w9
    ldrsh w9, [x1, #136]
    ins v2.s[1], w9
    ldrsh w9, [x1, #138]
    ins v2.s[2], w9
    ldrsh w9, [x1, #138]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #48
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #140]
    ins v2.s[0], w9
    ldrsh w9, [x1, #140]
    ins v2.s[1], w9
    ldrsh w9, [x1, #142]
    ins v2.s[2], w9
    ldrsh w9, [x1, #142]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #64
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #144]
    ins v2.s[0], w9
    ldrsh w9, [x1, #144]
    ins v2.s[1], w9
    ldrsh w9, [x1, #146]
    ins v2.s[2], w9
    ldrsh w9, [x1, #146]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #80
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #148]
    ins v2.s[0], w9
    ldrsh w9, [x1, #148]
    ins v2.s[1], w9
    ldrsh w9, [x1, #150]
    ins v2.s[2], w9
    ldrsh w9, [x1, #150]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #96
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #152]
    ins v2.s[0], w9
    ldrsh w9, [x1, #152]
    ins v2.s[1], w9
    ldrsh w9, [x1, #154]
    ins v2.s[2], w9
    ldrsh w9, [x1, #154]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #112
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #156]
    ins v2.s[0], w9
    ldrsh w9, [x1, #156]
    ins v2.s[1], w9
    ldrsh w9, [x1, #158]
    ins v2.s[2], w9
    ldrsh w9, [x1, #158]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #128
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #160]
    ins v2.s[0], w9
    ldrsh w9, [x1, #160]
    ins v2.s[1], w9
    ldrsh w9, [x1, #162]
    ins v2.s[2], w9
    ldrsh w9, [x1, #162]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #144
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #164]
    ins v2.s[0], w9
    ldrsh w9, [x1, #164]
    ins v2.s[1], w9
    ldrsh w9, [x1, #166]
    ins v2.s[2], w9
    ldrsh w9, [x1, #166]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #160
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #168]
    ins v2.s[0], w9
    ldrsh w9, [x1, #168]
    ins v2.s[1], w9
    ldrsh w9, [x1, #170]
    ins v2.s[2], w9
    ldrsh w9, [x1, #170]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #176
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #172]
    ins v2.s[0], w9
    ldrsh w9, [x1, #172]
    ins v2.s[1], w9
    ldrsh w9, [x1, #174]
    ins v2.s[2], w9
    ldrsh w9, [x1, #174]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #192
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #176]
    ins v2.s[0], w9
    ldrsh w9, [x1, #176]
    ins v2.s[1], w9
    ldrsh w9, [x1, #178]
    ins v2.s[2], w9
    ldrsh w9, [x1, #178]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #208
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #180]
    ins v2.s[0], w9
    ldrsh w9, [x1, #180]
    ins v2.s[1], w9
    ldrsh w9, [x1, #182]
    ins v2.s[2], w9
    ldrsh w9, [x1, #182]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #224
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #184]
    ins v2.s[0], w9
    ldrsh w9, [x1, #184]
    ins v2.s[1], w9
    ldrsh w9, [x1, #186]
    ins v2.s[2], w9
    ldrsh w9, [x1, #186]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    add x2, x0, #240
    ld2 {v0.2s, v1.2s}, [x2]
    ldrsh w9, [x1, #188]
    ins v2.s[0], w9
    ldrsh w9, [x1, #188]
    ins v2.s[1], w9
    ldrsh w9, [x1, #190]
    ins v2.s[2], w9
    ldrsh w9, [x1, #190]
    ins v2.s[3], w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    st2 {v0.2s, v1.2s}, [x2]
    ldr d0, [x0, #0]
    ldr d1, [x0, #8]
    ldrsh w9, [x1, #192]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #8]
    ldr d0, [x0, #16]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #194]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #196]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #40]
    ldr d0, [x0, #48]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #198]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #200]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #72]
    ldr d0, [x0, #80]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #202]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #204]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #104]
    ldr d0, [x0, #112]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #206]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #208]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #136]
    ldr d0, [x0, #144]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #210]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #212]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #168]
    ldr d0, [x0, #176]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #214]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #216]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #200]
    ldr d0, [x0, #208]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #218]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #220]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #232]
    ldr d0, [x0, #240]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #222]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #240]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #16]
    ldrsh w9, [x1, #224]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #16]
    ldr d0, [x0, #8]
    ldr d1, [x0, #24]
    ldrsh w9, [x1, #224]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #24]
    ldr d0, [x0, #32]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #226]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #48]
    ldr d0, [x0, #40]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #226]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #228]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #80]
    ldr d0, [x0, #72]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #228]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #88]
    ldr d0, [x0, #96]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #230]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #112]
    ldr d0, [x0, #104]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #230]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #232]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #144]
    ldr d0, [x0, #136]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #232]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #152]
    ldr d0, [x0, #160]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #234]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #176]
    ldr d0, [x0, #168]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #234]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #236]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #208]
    ldr d0, [x0, #200]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #236]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #216]
    ldr d0, [x0, #224]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #238]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #224]
    str d1, [x0, #240]
    ldr d0, [x0, #232]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #238]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #232]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #32]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #32]
    ldr d0, [x0, #8]
    ldr d1, [x0, #40]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #40]
    ldr d0, [x0, #16]
    ldr d1, [x0, #48]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #48]
    ldr d0, [x0, #24]
    ldr d1, [x0, #56]
    ldrsh w9, [x1, #240]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #56]
    ldr d0, [x0, #64]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #96]
    ldr d0, [x0, #72]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #104]
    ldr d0, [x0, #80]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #112]
    ldr d0, [x0, #88]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #242]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #160]
    ldr d0, [x0, #136]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #168]
    ldr d0, [x0, #144]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #176]
    ldr d0, [x0, #152]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #244]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #184]
    ldr d0, [x0, #192]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #192]
    str d1, [x0, #224]
    ldr d0, [x0, #200]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #200]
    str d1, [x0, #232]
    ldr d0, [x0, #208]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #208]
    str d1, [x0, #240]
    ldr d0, [x0, #216]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #246]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #216]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #64]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #64]
    ldr d0, [x0, #8]
    ldr d1, [x0, #72]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #72]
    ldr d0, [x0, #16]
    ldr d1, [x0, #80]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #80]
    ldr d0, [x0, #24]
    ldr d1, [x0, #88]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #88]
    ldr d0, [x0, #32]
    ldr d1, [x0, #96]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #96]
    ldr d0, [x0, #40]
    ldr d1, [x0, #104]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #104]
    ldr d0, [x0, #48]
    ldr d1, [x0, #112]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #112]
    ldr d0, [x0, #56]
    ldr d1, [x0, #120]
    ldrsh w9, [x1, #248]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #120]
    ldr d0, [x0, #128]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #128]
    str d1, [x0, #192]
    ldr d0, [x0, #136]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #136]
    str d1, [x0, #200]
    ldr d0, [x0, #144]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #144]
    str d1, [x0, #208]
    ldr d0, [x0, #152]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #152]
    str d1, [x0, #216]
    ldr d0, [x0, #160]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #160]
    str d1, [x0, #224]
    ldr d0, [x0, #168]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #168]
    str d1, [x0, #232]
    ldr d0, [x0, #176]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #176]
    str d1, [x0, #240]
    ldr d0, [x0, #184]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #250]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mul v27.4s, v0.4s, v30.4s
    add v27.4s, v27.4s, v31.4s
    sshr v27.4s, v27.4s, #15
    mls v0.4s, v27.4s, v28.4s
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #184]
    str d1, [x0, #248]
    ldr d0, [x0, #0]
    ldr d1, [x0, #128]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #0]
    str d1, [x0, #128]
    ldr d0, [x0, #8]
    ldr d1, [x0, #136]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #8]
    str d1, [x0, #136]
    ldr d0, [x0, #16]
    ldr d1, [x0, #144]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #16]
    str d1, [x0, #144]
    ldr d0, [x0, #24]
    ldr d1, [x0, #152]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #24]
    str d1, [x0, #152]
    ldr d0, [x0, #32]
    ldr d1, [x0, #160]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #32]
    str d1, [x0, #160]
    ldr d0, [x0, #40]
    ldr d1, [x0, #168]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #40]
    str d1, [x0, #168]
    ldr d0, [x0, #48]
    ldr d1, [x0, #176]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #48]
    str d1, [x0, #176]
    ldr d0, [x0, #56]
    ldr d1, [x0, #184]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #56]
    str d1, [x0, #184]
    ldr d0, [x0, #64]
    ldr d1, [x0, #192]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #64]
    str d1, [x0, #192]
    ldr d0, [x0, #72]
    ldr d1, [x0, #200]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #72]
    str d1, [x0, #200]
    ldr d0, [x0, #80]
    ldr d1, [x0, #208]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #80]
    str d1, [x0, #208]
    ldr d0, [x0, #88]
    ldr d1, [x0, #216]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #88]
    str d1, [x0, #216]
    ldr d0, [x0, #96]
    ldr d1, [x0, #224]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #96]
    str d1, [x0, #224]
    ldr d0, [x0, #104]
    ldr d1, [x0, #232]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #104]
    str d1, [x0, #232]
    ldr d0, [x0, #112]
    ldr d1, [x0, #240]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #112]
    str d1, [x0, #240]
    ldr d0, [x0, #120]
    ldr d1, [x0, #248]
    ldrsh w9, [x1, #252]
    dup v2.4s, w9
    sxtl v0.4s, v0.4h
    sxtl v1.4s, v1.4h
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mul v1.4s, v3.4s, v2.4s
    mul v27.4s, v1.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v1.4s, v27.4s, v28.4s
    sshr v1.4s, v1.4s, #16
    shl v1.4s, v1.4s, #16
    sshr v1.4s, v1.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    mov w9, #512
    dup v2.4s, w9
    mul v0.4s, v0.4s, v2.4s
    mul v27.4s, v0.4s, v29.4s
    shl v27.4s, v27.4s, #16
    sshr v27.4s, v27.4s, #16
    mls v0.4s, v27.4s, v28.4s
    sshr v0.4s, v0.4s, #16
    shl v0.4s, v0.4s, #16
    sshr v0.4s, v0.4s, #16
    xtn v0.4h, v0.4s
    xtn v1.4h, v1.4s
    str d0, [x0, #120]
    str d1, [x0, #248]
    ret
