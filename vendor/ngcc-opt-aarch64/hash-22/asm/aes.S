/* Native AES round: AESE with zero, AESMC, then post-round XOR. */
#ifdef __APPLE__
#define FN _pavelor_paff
#else
#define FN pavelor_paff
#endif
.text
.p2align 4
.globl FN
FN:
    sub sp, sp, #320
    mov w2, #24
    movi v7.16b, #0
1:
    ldr q6, [x1], #16
    ldr q0, [x0, #304]
    ldr q1, [x0, #16]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #0]
    ldr q0, [x0, #64]
    ldr q1, [x0, #0]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #16]
    ldr q0, [x0, #96]
    ldr q1, [x0, #48]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #32]
    ldr q0, [x0, #272]
    ldr q1, [x0, #64]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #48]
    ldr q0, [x0, #144]
    ldr q1, [x0, #80]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #64]
    ldr q0, [x0, #0]
    ldr q1, [x0, #32]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #80]
    ldr q0, [x0, #208]
    ldr q1, [x0, #112]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #96]
    ldr q0, [x0, #128]
    eor v0.16b, v0.16b, v6.16b
    str q0, [sp, #112]
    ldr q0, [x0, #128]
    ldr q1, [x0, #144]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #128]
    ldr q0, [x0, #80]
    ldr q1, [x0, #160]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #144]
    ldr q0, [x0, #240]
    ldr q1, [x0, #96]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #160]
    ldr q0, [x0, #160]
    ldr q1, [x0, #192]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #176]
    ldr q0, [x0, #256]
    ldr q1, [x0, #208]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #192]
    ldr q0, [x0, #48]
    ldr q1, [x0, #224]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #208]
    ldr q0, [x0, #192]
    ldr q1, [x0, #240]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #224]
    ldr q0, [x0, #224]
    ldr q1, [x0, #256]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #240]
    ldr q0, [x0, #288]
    ldr q1, [x0, #272]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #256]
    ldr q0, [x0, #112]
    ldr q1, [x0, #288]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #272]
    ldr q0, [x0, #32]
    ldr q1, [x0, #304]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #288]
    ldr q0, [x0, #16]
    ldr q1, [x0, #176]
    aese v0.16b, v7.16b
    aesmc v0.16b, v0.16b
    eor v0.16b, v0.16b, v1.16b
    str q0, [sp, #304]
    ldp q0, q1, [sp, #0]
    stp q0, q1, [x0, #0]
    ldp q0, q1, [sp, #32]
    stp q0, q1, [x0, #32]
    ldp q0, q1, [sp, #64]
    stp q0, q1, [x0, #64]
    ldp q0, q1, [sp, #96]
    stp q0, q1, [x0, #96]
    ldp q0, q1, [sp, #128]
    stp q0, q1, [x0, #128]
    ldp q0, q1, [sp, #160]
    stp q0, q1, [x0, #160]
    ldp q0, q1, [sp, #192]
    stp q0, q1, [x0, #192]
    ldp q0, q1, [sp, #224]
    stp q0, q1, [x0, #224]
    ldp q0, q1, [sp, #256]
    stp q0, q1, [x0, #256]
    ldp q0, q1, [sp, #288]
    stp q0, q1, [x0, #288]
    subs w2, w2, #1
    b.ne 1b
    add sp, sp, #320
    ret
