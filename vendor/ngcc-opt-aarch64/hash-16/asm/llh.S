/* Generated fixed-layout NEON core; no SVE or streaming mode. */
#ifdef __APPLE__
#define FN(x) _##x
#else
#define FN(x) x
#endif
.text
.p2align 4
.globl FN(pqf_llh32)
FN(pqf_llh32):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    adr x3, .Lllh32_indices
    ldr q12, [x3, #0]
    ldr q13, [x3, #16]
    ldr q14, [x3, #32]
    ldr q15, [x3, #48]
    ldr q16, [x3, #64]
    ldr q17, [x3, #80]
    ldr q18, [x3, #96]
    ldr q19, [x3, #112]
    ldr q20, [x3, #128]
    ldr q21, [x3, #144]
    ldr q22, [x3, #160]
    ldr q23, [x3, #176]
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    adr x4, .Lllh32_shifts
.Lllh32_round:
    and v6.16b, v1.16b, v3.16b
    eor v6.16b, v6.16b, v2.16b
    eor v6.16b, v6.16b, v0.16b
    mvn v6.16b, v6.16b
    and v7.16b, v2.16b, v4.16b
    eor v7.16b, v7.16b, v3.16b
    eor v7.16b, v7.16b, v1.16b
    mvn v7.16b, v7.16b
    and v8.16b, v3.16b, v5.16b
    eor v8.16b, v8.16b, v4.16b
    eor v8.16b, v8.16b, v2.16b
    and v9.16b, v4.16b, v0.16b
    eor v9.16b, v9.16b, v5.16b
    eor v9.16b, v9.16b, v3.16b
    mvn v9.16b, v9.16b
    and v10.16b, v5.16b, v1.16b
    eor v10.16b, v10.16b, v0.16b
    eor v10.16b, v10.16b, v4.16b
    mvn v10.16b, v10.16b
    and v11.16b, v0.16b, v2.16b
    eor v11.16b, v11.16b, v1.16b
    eor v11.16b, v11.16b, v5.16b
    tbl v24.16b, {v6.16b, v7.16b, v8.16b, v9.16b}, v12.16b
    tbl v25.16b, {v10.16b, v11.16b}, v13.16b
    orr v24.16b, v24.16b, v25.16b
    ext v25.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v24.16b
    ext v26.16b, v25.16b, v25.16b, #4
    eor v25.16b, v25.16b, v26.16b
    eor v0.16b, v25.16b, v24.16b
    ldr q26, [x4, #0]
    ldr q27, [x4, #16]
    ushl v24.4s, v0.4s, v26.4s
    ushl v25.4s, v0.4s, v27.4s
    orr v0.16b, v24.16b, v25.16b
    tbl v24.16b, {v6.16b, v7.16b, v8.16b, v9.16b}, v14.16b
    tbl v25.16b, {v10.16b, v11.16b}, v15.16b
    orr v24.16b, v24.16b, v25.16b
    ext v25.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v24.16b
    ext v26.16b, v25.16b, v25.16b, #4
    eor v25.16b, v25.16b, v26.16b
    eor v1.16b, v25.16b, v24.16b
    ldr q26, [x4, #32]
    ldr q27, [x4, #48]
    ushl v24.4s, v1.4s, v26.4s
    ushl v25.4s, v1.4s, v27.4s
    orr v1.16b, v24.16b, v25.16b
    tbl v24.16b, {v6.16b, v7.16b, v8.16b, v9.16b}, v16.16b
    tbl v25.16b, {v10.16b, v11.16b}, v17.16b
    orr v24.16b, v24.16b, v25.16b
    ext v25.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v24.16b
    ext v26.16b, v25.16b, v25.16b, #4
    eor v25.16b, v25.16b, v26.16b
    eor v2.16b, v25.16b, v24.16b
    ldr q26, [x4, #64]
    ldr q27, [x4, #80]
    ushl v24.4s, v2.4s, v26.4s
    ushl v25.4s, v2.4s, v27.4s
    orr v2.16b, v24.16b, v25.16b
    tbl v24.16b, {v6.16b, v7.16b, v8.16b, v9.16b}, v18.16b
    tbl v25.16b, {v10.16b, v11.16b}, v19.16b
    orr v24.16b, v24.16b, v25.16b
    ext v25.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v24.16b
    ext v26.16b, v25.16b, v25.16b, #4
    eor v25.16b, v25.16b, v26.16b
    eor v3.16b, v25.16b, v24.16b
    ldr q26, [x4, #96]
    ldr q27, [x4, #112]
    ushl v24.4s, v3.4s, v26.4s
    ushl v25.4s, v3.4s, v27.4s
    orr v3.16b, v24.16b, v25.16b
    tbl v24.16b, {v6.16b, v7.16b, v8.16b, v9.16b}, v20.16b
    tbl v25.16b, {v10.16b, v11.16b}, v21.16b
    orr v24.16b, v24.16b, v25.16b
    ext v25.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v24.16b
    ext v26.16b, v25.16b, v25.16b, #4
    eor v25.16b, v25.16b, v26.16b
    eor v4.16b, v25.16b, v24.16b
    ldr q26, [x4, #128]
    ldr q27, [x4, #144]
    ushl v24.4s, v4.4s, v26.4s
    ushl v25.4s, v4.4s, v27.4s
    orr v4.16b, v24.16b, v25.16b
    tbl v24.16b, {v6.16b, v7.16b, v8.16b, v9.16b}, v22.16b
    tbl v25.16b, {v10.16b, v11.16b}, v23.16b
    orr v24.16b, v24.16b, v25.16b
    ext v25.16b, v24.16b, v24.16b, #8
    eor v25.16b, v25.16b, v24.16b
    ext v26.16b, v25.16b, v25.16b, #4
    eor v25.16b, v25.16b, v26.16b
    eor v5.16b, v25.16b, v24.16b
    ldr q26, [x4, #160]
    ldr q27, [x4, #176]
    ushl v24.4s, v5.4s, v26.4s
    ushl v25.4s, v5.4s, v27.4s
    orr v5.16b, v24.16b, v25.16b
    ldr w3, [x1], #4
    movi v24.16b, #0
    ins v24.s[3], w3
    eor v5.16b, v5.16b, v24.16b
    subs w2, w2, #1
    b.ne .Lllh32_round
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.Lllh32_indices:
    .byte 16, 17, 18, 19, 36, 37, 38, 39, 255, 255, 255, 255, 255, 255, 255, 255
    .byte 255, 255, 255, 255, 255, 255, 255, 255, 8, 9, 10, 11, 28, 29, 30, 31
    .byte 32, 33, 34, 35, 4, 5, 6, 7, 255, 255, 255, 255, 60, 61, 62, 63
    .byte 255, 255, 255, 255, 255, 255, 255, 255, 24, 25, 26, 27, 255, 255, 255, 255
    .byte 48, 49, 50, 51, 255, 255, 255, 255, 24, 25, 26, 27, 12, 13, 14, 15
    .byte 255, 255, 255, 255, 4, 5, 6, 7, 255, 255, 255, 255, 255, 255, 255, 255
    .byte 255, 255, 255, 255, 20, 21, 22, 23, 40, 41, 42, 43, 255, 255, 255, 255
    .byte 16, 17, 18, 19, 255, 255, 255, 255, 255, 255, 255, 255, 12, 13, 14, 15
    .byte 0, 1, 2, 3, 255, 255, 255, 255, 56, 57, 58, 59, 44, 45, 46, 47
    .byte 255, 255, 255, 255, 20, 21, 22, 23, 255, 255, 255, 255, 255, 255, 255, 255
    .byte 255, 255, 255, 255, 52, 53, 54, 55, 8, 9, 10, 11, 28, 29, 30, 31
    .byte 0, 1, 2, 3, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255
.Lllh32_shifts:
    .word 3, 16, 13, 26
    .word -29, -16, -19, -6
    .word 8, 29, 2, 23
    .word -24, -3, -30, -9
    .word 21, 18, 31, 28
    .word -11, -14, -1, -4
    .word 10, 15, 4, 9
    .word -22, -17, -28, -23
    .word 7, 20, 17, 30
    .word -25, -12, -15, -2
    .word 12, 1, 6, 27
    .word -20, -31, -26, -5
.p2align 4
.globl FN(pqf_llh64)
FN(pqf_llh64):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    sub sp, sp, #384
    ldr d0, [x0, #0]
    ldr d1, [x0, #8]
    ldr d2, [x0, #16]
    ldr d3, [x0, #24]
    ldr d4, [x0, #32]
    ldr d5, [x0, #40]
    ldr d6, [x0, #48]
    ldr d7, [x0, #56]
    ldr d8, [x0, #64]
    ldr d9, [x0, #72]
    ldr d10, [x0, #80]
    ldr d11, [x0, #88]
    ldr d12, [x0, #96]
    ldr d13, [x0, #104]
    ldr d14, [x0, #112]
    ldr d15, [x0, #120]
    ldr d16, [x0, #128]
    ldr d17, [x0, #136]
    ldr d18, [x0, #144]
    ldr d19, [x0, #152]
    ldr d20, [x0, #160]
    ldr d21, [x0, #168]
    ldr d22, [x0, #176]
    ldr d23, [x0, #184]
.Lllh64_round:
    and v24.16b, v4.16b, v12.16b
    eor v24.16b, v24.16b, v8.16b
    eor v24.16b, v24.16b, v0.16b
    mvn v24.16b, v24.16b
    and v25.16b, v8.16b, v16.16b
    eor v25.16b, v25.16b, v12.16b
    eor v25.16b, v25.16b, v4.16b
    mvn v25.16b, v25.16b
    and v26.16b, v12.16b, v20.16b
    eor v26.16b, v26.16b, v16.16b
    eor v26.16b, v26.16b, v8.16b
    and v27.16b, v16.16b, v0.16b
    eor v27.16b, v27.16b, v20.16b
    eor v27.16b, v27.16b, v12.16b
    mvn v27.16b, v27.16b
    and v28.16b, v20.16b, v4.16b
    eor v28.16b, v28.16b, v0.16b
    eor v28.16b, v28.16b, v16.16b
    mvn v28.16b, v28.16b
    and v29.16b, v0.16b, v8.16b
    eor v29.16b, v29.16b, v4.16b
    eor v29.16b, v29.16b, v20.16b
    str q24, [sp, #0]
    str q25, [sp, #64]
    str q26, [sp, #128]
    str q27, [sp, #192]
    str q28, [sp, #256]
    str q29, [sp, #320]
    and v24.16b, v5.16b, v13.16b
    eor v24.16b, v24.16b, v9.16b
    eor v24.16b, v24.16b, v1.16b
    mvn v24.16b, v24.16b
    and v25.16b, v9.16b, v17.16b
    eor v25.16b, v25.16b, v13.16b
    eor v25.16b, v25.16b, v5.16b
    mvn v25.16b, v25.16b
    and v26.16b, v13.16b, v21.16b
    eor v26.16b, v26.16b, v17.16b
    eor v26.16b, v26.16b, v9.16b
    and v27.16b, v17.16b, v1.16b
    eor v27.16b, v27.16b, v21.16b
    eor v27.16b, v27.16b, v13.16b
    mvn v27.16b, v27.16b
    and v28.16b, v21.16b, v5.16b
    eor v28.16b, v28.16b, v1.16b
    eor v28.16b, v28.16b, v17.16b
    mvn v28.16b, v28.16b
    and v29.16b, v1.16b, v9.16b
    eor v29.16b, v29.16b, v5.16b
    eor v29.16b, v29.16b, v21.16b
    str q24, [sp, #16]
    str q25, [sp, #80]
    str q26, [sp, #144]
    str q27, [sp, #208]
    str q28, [sp, #272]
    str q29, [sp, #336]
    and v24.16b, v6.16b, v14.16b
    eor v24.16b, v24.16b, v10.16b
    eor v24.16b, v24.16b, v2.16b
    mvn v24.16b, v24.16b
    and v25.16b, v10.16b, v18.16b
    eor v25.16b, v25.16b, v14.16b
    eor v25.16b, v25.16b, v6.16b
    mvn v25.16b, v25.16b
    and v26.16b, v14.16b, v22.16b
    eor v26.16b, v26.16b, v18.16b
    eor v26.16b, v26.16b, v10.16b
    and v27.16b, v18.16b, v2.16b
    eor v27.16b, v27.16b, v22.16b
    eor v27.16b, v27.16b, v14.16b
    mvn v27.16b, v27.16b
    and v28.16b, v22.16b, v6.16b
    eor v28.16b, v28.16b, v2.16b
    eor v28.16b, v28.16b, v18.16b
    mvn v28.16b, v28.16b
    and v29.16b, v2.16b, v10.16b
    eor v29.16b, v29.16b, v6.16b
    eor v29.16b, v29.16b, v22.16b
    str q24, [sp, #32]
    str q25, [sp, #96]
    str q26, [sp, #160]
    str q27, [sp, #224]
    str q28, [sp, #288]
    str q29, [sp, #352]
    and v24.16b, v7.16b, v15.16b
    eor v24.16b, v24.16b, v11.16b
    eor v24.16b, v24.16b, v3.16b
    mvn v24.16b, v24.16b
    and v25.16b, v11.16b, v19.16b
    eor v25.16b, v25.16b, v15.16b
    eor v25.16b, v25.16b, v7.16b
    mvn v25.16b, v25.16b
    and v26.16b, v15.16b, v23.16b
    eor v26.16b, v26.16b, v19.16b
    eor v26.16b, v26.16b, v11.16b
    and v27.16b, v19.16b, v3.16b
    eor v27.16b, v27.16b, v23.16b
    eor v27.16b, v27.16b, v15.16b
    mvn v27.16b, v27.16b
    and v28.16b, v23.16b, v7.16b
    eor v28.16b, v28.16b, v3.16b
    eor v28.16b, v28.16b, v19.16b
    mvn v28.16b, v28.16b
    and v29.16b, v3.16b, v11.16b
    eor v29.16b, v29.16b, v7.16b
    eor v29.16b, v29.16b, v23.16b
    str q24, [sp, #48]
    str q25, [sp, #112]
    str q26, [sp, #176]
    str q27, [sp, #240]
    str q28, [sp, #304]
    str q29, [sp, #368]
    ldr q24, [sp, #144]
    ldr q25, [sp, #288]
    ldr q26, [sp, #368]
    eor v0.16b, v24.16b, v25.16b
    eor v0.16b, v0.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #288]
    ldr q26, [sp, #368]
    eor v1.16b, v24.16b, v25.16b
    eor v1.16b, v1.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #144]
    ldr q26, [sp, #368]
    eor v2.16b, v24.16b, v25.16b
    eor v2.16b, v2.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #144]
    ldr q26, [sp, #288]
    eor v3.16b, v24.16b, v25.16b
    eor v3.16b, v3.16b, v26.16b
    ldr q24, [sp, #16]
    ldr q25, [sp, #352]
    ldr q26, [sp, #240]
    eor v4.16b, v24.16b, v25.16b
    eor v4.16b, v4.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #352]
    ldr q26, [sp, #240]
    eor v5.16b, v24.16b, v25.16b
    eor v5.16b, v5.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #16]
    ldr q26, [sp, #240]
    eor v6.16b, v24.16b, v25.16b
    eor v6.16b, v6.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #16]
    ldr q26, [sp, #352]
    eor v7.16b, v24.16b, v25.16b
    eor v7.16b, v7.16b, v26.16b
    ldr q24, [sp, #272]
    ldr q25, [sp, #96]
    ldr q26, [sp, #48]
    eor v8.16b, v24.16b, v25.16b
    eor v8.16b, v8.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #96]
    ldr q26, [sp, #48]
    eor v9.16b, v24.16b, v25.16b
    eor v9.16b, v9.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #272]
    ldr q26, [sp, #48]
    eor v10.16b, v24.16b, v25.16b
    eor v10.16b, v10.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #272]
    ldr q26, [sp, #96]
    eor v11.16b, v24.16b, v25.16b
    eor v11.16b, v11.16b, v26.16b
    ldr q24, [sp, #80]
    ldr q25, [sp, #160]
    ldr q26, [sp, #304]
    eor v12.16b, v24.16b, v25.16b
    eor v12.16b, v12.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #160]
    ldr q26, [sp, #304]
    eor v13.16b, v24.16b, v25.16b
    eor v13.16b, v13.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #80]
    ldr q26, [sp, #304]
    eor v14.16b, v24.16b, v25.16b
    eor v14.16b, v14.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #80]
    ldr q26, [sp, #160]
    eor v15.16b, v24.16b, v25.16b
    eor v15.16b, v15.16b, v26.16b
    ldr q24, [sp, #336]
    ldr q25, [sp, #224]
    ldr q26, [sp, #176]
    eor v16.16b, v24.16b, v25.16b
    eor v16.16b, v16.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #224]
    ldr q26, [sp, #176]
    eor v17.16b, v24.16b, v25.16b
    eor v17.16b, v17.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #336]
    ldr q26, [sp, #176]
    eor v18.16b, v24.16b, v25.16b
    eor v18.16b, v18.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #336]
    ldr q26, [sp, #224]
    eor v19.16b, v24.16b, v25.16b
    eor v19.16b, v19.16b, v26.16b
    ldr q24, [sp, #208]
    ldr q25, [sp, #32]
    ldr q26, [sp, #112]
    eor v20.16b, v24.16b, v25.16b
    eor v20.16b, v20.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #32]
    ldr q26, [sp, #112]
    eor v21.16b, v24.16b, v25.16b
    eor v21.16b, v21.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #208]
    ldr q26, [sp, #112]
    eor v22.16b, v24.16b, v25.16b
    eor v22.16b, v22.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #208]
    ldr q26, [sp, #32]
    eor v23.16b, v24.16b, v25.16b
    eor v23.16b, v23.16b, v26.16b
    ushr v24.2d, v0.2d, #62
    sli v24.2d, v0.2d, #2
    mov v0.16b, v24.16b
    ushr v24.2d, v1.2d, #39
    sli v24.2d, v1.2d, #25
    mov v1.16b, v24.16b
    ushr v24.2d, v2.2d, #44
    sli v24.2d, v2.2d, #20
    mov v2.16b, v24.16b
    ushr v24.2d, v3.2d, #13
    sli v24.2d, v3.2d, #51
    mov v3.16b, v24.16b
    ushr v24.2d, v4.2d, #49
    sli v24.2d, v4.2d, #15
    mov v4.16b, v24.16b
    ushr v24.2d, v5.2d, #24
    sli v24.2d, v5.2d, #40
    mov v5.16b, v24.16b
    ushr v24.2d, v6.2d, #27
    sli v24.2d, v6.2d, #37
    mov v6.16b, v24.16b
    ushr v24.2d, v7.2d, #58
    sli v24.2d, v7.2d, #6
    mov v7.16b, v24.16b
    ushr v24.2d, v8.2d, #28
    sli v24.2d, v8.2d, #36
    mov v8.16b, v24.16b
    ushr v24.2d, v9.2d, #1
    sli v24.2d, v9.2d, #63
    mov v9.16b, v24.16b
    ushr v24.2d, v10.2d, #2
    sli v24.2d, v10.2d, #62
    mov v10.16b, v24.16b
    ushr v24.2d, v11.2d, #31
    sli v24.2d, v11.2d, #33
    mov v11.16b, v24.16b
    ushr v24.2d, v12.2d, #63
    sli v24.2d, v12.2d, #1
    mov v12.16b, v24.16b
    ushr v24.2d, v13.2d, #34
    sli v24.2d, v13.2d, #30
    mov v13.16b, v24.16b
    ushr v24.2d, v14.2d, #33
    sli v24.2d, v14.2d, #31
    mov v14.16b, v24.16b
    ushr v24.2d, v15.2d, #60
    sli v24.2d, v15.2d, #4
    mov v15.16b, v24.16b
    ushr v24.2d, v16.2d, #26
    sli v24.2d, v16.2d, #38
    mov v16.16b, v24.16b
    ushr v24.2d, v17.2d, #59
    sli v24.2d, v17.2d, #5
    mov v17.16b, v24.16b
    ushr v24.2d, v18.2d, #56
    sli v24.2d, v18.2d, #8
    mov v18.16b, v24.16b
    ushr v24.2d, v19.2d, #17
    sli v24.2d, v19.2d, #47
    mov v19.16b, v24.16b
    ushr v24.2d, v20.2d, #45
    sli v24.2d, v20.2d, #19
    mov v20.16b, v24.16b
    ushr v24.2d, v21.2d, #12
    sli v24.2d, v21.2d, #52
    mov v21.16b, v24.16b
    ushr v24.2d, v22.2d, #7
    sli v24.2d, v22.2d, #57
    mov v22.16b, v24.16b
    ushr v24.2d, v23.2d, #30
    sli v24.2d, v23.2d, #34
    mov v23.16b, v24.16b
    ldr d24, [x1], #8
    eor v23.16b, v23.16b, v24.16b
    subs w2, w2, #1
    b.ne .Lllh64_round
    str d0, [x0, #0]
    str d1, [x0, #8]
    str d2, [x0, #16]
    str d3, [x0, #24]
    str d4, [x0, #32]
    str d5, [x0, #40]
    str d6, [x0, #48]
    str d7, [x0, #56]
    str d8, [x0, #64]
    str d9, [x0, #72]
    str d10, [x0, #80]
    str d11, [x0, #88]
    str d12, [x0, #96]
    str d13, [x0, #104]
    str d14, [x0, #112]
    str d15, [x0, #120]
    str d16, [x0, #128]
    str d17, [x0, #136]
    str d18, [x0, #144]
    str d19, [x0, #152]
    str d20, [x0, #160]
    str d21, [x0, #168]
    str d22, [x0, #176]
    str d23, [x0, #184]
    add sp, sp, #384
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.globl FN(pqf_llh96)
FN(pqf_llh96):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    sub sp, sp, #384
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q8, [x0, #128]
    ldr q9, [x0, #144]
    ldr q10, [x0, #160]
    ldr q11, [x0, #176]
    ldr q12, [x0, #192]
    ldr q13, [x0, #208]
    ldr q14, [x0, #224]
    ldr q15, [x0, #240]
    ldr q16, [x0, #256]
    ldr q17, [x0, #272]
    ldr q18, [x0, #288]
    ldr q19, [x0, #304]
    ldr q20, [x0, #320]
    ldr q21, [x0, #336]
    ldr q22, [x0, #352]
    ldr q23, [x0, #368]
.Lllh96_round:
    and v24.16b, v4.16b, v12.16b
    eor v24.16b, v24.16b, v8.16b
    eor v24.16b, v24.16b, v0.16b
    mvn v24.16b, v24.16b
    and v25.16b, v8.16b, v16.16b
    eor v25.16b, v25.16b, v12.16b
    eor v25.16b, v25.16b, v4.16b
    mvn v25.16b, v25.16b
    and v26.16b, v12.16b, v20.16b
    eor v26.16b, v26.16b, v16.16b
    eor v26.16b, v26.16b, v8.16b
    and v27.16b, v16.16b, v0.16b
    eor v27.16b, v27.16b, v20.16b
    eor v27.16b, v27.16b, v12.16b
    mvn v27.16b, v27.16b
    and v28.16b, v20.16b, v4.16b
    eor v28.16b, v28.16b, v0.16b
    eor v28.16b, v28.16b, v16.16b
    mvn v28.16b, v28.16b
    and v29.16b, v0.16b, v8.16b
    eor v29.16b, v29.16b, v4.16b
    eor v29.16b, v29.16b, v20.16b
    str q24, [sp, #0]
    str q25, [sp, #64]
    str q26, [sp, #128]
    str q27, [sp, #192]
    str q28, [sp, #256]
    str q29, [sp, #320]
    and v24.16b, v5.16b, v13.16b
    eor v24.16b, v24.16b, v9.16b
    eor v24.16b, v24.16b, v1.16b
    mvn v24.16b, v24.16b
    and v25.16b, v9.16b, v17.16b
    eor v25.16b, v25.16b, v13.16b
    eor v25.16b, v25.16b, v5.16b
    mvn v25.16b, v25.16b
    and v26.16b, v13.16b, v21.16b
    eor v26.16b, v26.16b, v17.16b
    eor v26.16b, v26.16b, v9.16b
    and v27.16b, v17.16b, v1.16b
    eor v27.16b, v27.16b, v21.16b
    eor v27.16b, v27.16b, v13.16b
    mvn v27.16b, v27.16b
    and v28.16b, v21.16b, v5.16b
    eor v28.16b, v28.16b, v1.16b
    eor v28.16b, v28.16b, v17.16b
    mvn v28.16b, v28.16b
    and v29.16b, v1.16b, v9.16b
    eor v29.16b, v29.16b, v5.16b
    eor v29.16b, v29.16b, v21.16b
    str q24, [sp, #16]
    str q25, [sp, #80]
    str q26, [sp, #144]
    str q27, [sp, #208]
    str q28, [sp, #272]
    str q29, [sp, #336]
    and v24.16b, v6.16b, v14.16b
    eor v24.16b, v24.16b, v10.16b
    eor v24.16b, v24.16b, v2.16b
    mvn v24.16b, v24.16b
    and v25.16b, v10.16b, v18.16b
    eor v25.16b, v25.16b, v14.16b
    eor v25.16b, v25.16b, v6.16b
    mvn v25.16b, v25.16b
    and v26.16b, v14.16b, v22.16b
    eor v26.16b, v26.16b, v18.16b
    eor v26.16b, v26.16b, v10.16b
    and v27.16b, v18.16b, v2.16b
    eor v27.16b, v27.16b, v22.16b
    eor v27.16b, v27.16b, v14.16b
    mvn v27.16b, v27.16b
    and v28.16b, v22.16b, v6.16b
    eor v28.16b, v28.16b, v2.16b
    eor v28.16b, v28.16b, v18.16b
    mvn v28.16b, v28.16b
    and v29.16b, v2.16b, v10.16b
    eor v29.16b, v29.16b, v6.16b
    eor v29.16b, v29.16b, v22.16b
    str q24, [sp, #32]
    str q25, [sp, #96]
    str q26, [sp, #160]
    str q27, [sp, #224]
    str q28, [sp, #288]
    str q29, [sp, #352]
    and v24.16b, v7.16b, v15.16b
    eor v24.16b, v24.16b, v11.16b
    eor v24.16b, v24.16b, v3.16b
    mvn v24.16b, v24.16b
    and v25.16b, v11.16b, v19.16b
    eor v25.16b, v25.16b, v15.16b
    eor v25.16b, v25.16b, v7.16b
    mvn v25.16b, v25.16b
    and v26.16b, v15.16b, v23.16b
    eor v26.16b, v26.16b, v19.16b
    eor v26.16b, v26.16b, v11.16b
    and v27.16b, v19.16b, v3.16b
    eor v27.16b, v27.16b, v23.16b
    eor v27.16b, v27.16b, v15.16b
    mvn v27.16b, v27.16b
    and v28.16b, v23.16b, v7.16b
    eor v28.16b, v28.16b, v3.16b
    eor v28.16b, v28.16b, v19.16b
    mvn v28.16b, v28.16b
    and v29.16b, v3.16b, v11.16b
    eor v29.16b, v29.16b, v7.16b
    eor v29.16b, v29.16b, v23.16b
    str q24, [sp, #48]
    str q25, [sp, #112]
    str q26, [sp, #176]
    str q27, [sp, #240]
    str q28, [sp, #304]
    str q29, [sp, #368]
    ldr q24, [sp, #144]
    ldr q25, [sp, #288]
    ldr q26, [sp, #368]
    eor v0.16b, v24.16b, v25.16b
    eor v0.16b, v0.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #288]
    ldr q26, [sp, #368]
    eor v1.16b, v24.16b, v25.16b
    eor v1.16b, v1.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #144]
    ldr q26, [sp, #368]
    eor v2.16b, v24.16b, v25.16b
    eor v2.16b, v2.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #144]
    ldr q26, [sp, #288]
    eor v3.16b, v24.16b, v25.16b
    eor v3.16b, v3.16b, v26.16b
    ldr q24, [sp, #16]
    ldr q25, [sp, #352]
    ldr q26, [sp, #240]
    eor v4.16b, v24.16b, v25.16b
    eor v4.16b, v4.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #352]
    ldr q26, [sp, #240]
    eor v5.16b, v24.16b, v25.16b
    eor v5.16b, v5.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #16]
    ldr q26, [sp, #240]
    eor v6.16b, v24.16b, v25.16b
    eor v6.16b, v6.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #16]
    ldr q26, [sp, #352]
    eor v7.16b, v24.16b, v25.16b
    eor v7.16b, v7.16b, v26.16b
    ldr q24, [sp, #272]
    ldr q25, [sp, #96]
    ldr q26, [sp, #48]
    eor v8.16b, v24.16b, v25.16b
    eor v8.16b, v8.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #96]
    ldr q26, [sp, #48]
    eor v9.16b, v24.16b, v25.16b
    eor v9.16b, v9.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #272]
    ldr q26, [sp, #48]
    eor v10.16b, v24.16b, v25.16b
    eor v10.16b, v10.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #272]
    ldr q26, [sp, #96]
    eor v11.16b, v24.16b, v25.16b
    eor v11.16b, v11.16b, v26.16b
    ldr q24, [sp, #80]
    ldr q25, [sp, #160]
    ldr q26, [sp, #304]
    eor v12.16b, v24.16b, v25.16b
    eor v12.16b, v12.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #160]
    ldr q26, [sp, #304]
    eor v13.16b, v24.16b, v25.16b
    eor v13.16b, v13.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #80]
    ldr q26, [sp, #304]
    eor v14.16b, v24.16b, v25.16b
    eor v14.16b, v14.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #80]
    ldr q26, [sp, #160]
    eor v15.16b, v24.16b, v25.16b
    eor v15.16b, v15.16b, v26.16b
    ldr q24, [sp, #336]
    ldr q25, [sp, #224]
    ldr q26, [sp, #176]
    eor v16.16b, v24.16b, v25.16b
    eor v16.16b, v16.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #224]
    ldr q26, [sp, #176]
    eor v17.16b, v24.16b, v25.16b
    eor v17.16b, v17.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #336]
    ldr q26, [sp, #176]
    eor v18.16b, v24.16b, v25.16b
    eor v18.16b, v18.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #336]
    ldr q26, [sp, #224]
    eor v19.16b, v24.16b, v25.16b
    eor v19.16b, v19.16b, v26.16b
    ldr q24, [sp, #208]
    ldr q25, [sp, #32]
    ldr q26, [sp, #112]
    eor v20.16b, v24.16b, v25.16b
    eor v20.16b, v20.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #32]
    ldr q26, [sp, #112]
    eor v21.16b, v24.16b, v25.16b
    eor v21.16b, v21.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #208]
    ldr q26, [sp, #112]
    eor v22.16b, v24.16b, v25.16b
    eor v22.16b, v22.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #208]
    ldr q26, [sp, #32]
    eor v23.16b, v24.16b, v25.16b
    eor v23.16b, v23.16b, v26.16b
    umov w3, v0.s[0]
    umov x4, v0.d[1]
    lsl w5, w3, #2
    lsr x6, x4, #62
    orr w5, w5, w6
    lsl x6, x4, #2
    lsr x7, x3, #30
    orr x6, x6, x7
    ins v0.s[0], w5
    ins v0.d[1], x6
    umov w3, v1.s[0]
    umov x4, v1.d[1]
    lsl w5, w3, #11
    lsr x6, x4, #53
    orr w5, w5, w6
    lsl x6, x4, #11
    lsr x7, x3, #21
    orr x6, x6, x7
    ins v1.s[0], w5
    ins v1.d[1], x6
    umov w3, v2.s[0]
    umov x4, v2.d[1]
    lsl w5, w3, #28
    lsr x6, x4, #36
    orr w5, w5, w6
    lsl x6, x4, #28
    lsr x7, x3, #4
    orr x6, x6, x7
    ins v2.s[0], w5
    ins v2.d[1], x6
    umov w3, v3.s[0]
    umov x4, v3.d[1]
    lsr x5, x4, #11
    lsl x6, x4, #53
    lsl x7, x3, #21
    orr x6, x6, x7
    lsr x7, x4, #43
    orr x6, x6, x7
    ins v3.s[0], w5
    ins v3.d[1], x6
    umov w3, v4.s[0]
    umov x4, v4.d[1]
    lsl w5, w3, #19
    lsr x6, x4, #45
    orr w5, w5, w6
    lsl x6, x4, #19
    lsr x7, x3, #13
    orr x6, x6, x7
    ins v4.s[0], w5
    ins v4.d[1], x6
    umov w3, v5.s[0]
    umov x4, v5.d[1]
    lsr x5, x4, #30
    lsl x6, x4, #34
    lsl x7, x3, #2
    orr x6, x6, x7
    lsr x7, x4, #62
    orr x6, x6, x7
    ins v5.s[0], w5
    ins v5.d[1], x6
    umov w3, v6.s[0]
    umov x4, v6.d[1]
    lsr x5, x4, #7
    lsl x6, x4, #57
    lsl x7, x3, #25
    orr x6, x6, x7
    lsr x7, x4, #39
    orr x6, x6, x7
    ins v6.s[0], w5
    ins v6.d[1], x6
    umov w3, v7.s[0]
    umov x4, v7.d[1]
    lsl x5, x4, #24
    lsr x7, x3, #8
    orr x5, x5, x7
    lsl x6, x3, #56
    lsr x7, x4, #8
    orr x6, x6, x7
    ins v7.s[0], w5
    ins v7.d[1], x6
    umov w3, v8.s[0]
    umov x4, v8.d[1]
    lsr x5, x4, #12
    lsl x6, x4, #52
    lsl x7, x3, #20
    orr x6, x6, x7
    lsr x7, x4, #44
    orr x6, x6, x7
    ins v8.s[0], w5
    ins v8.d[1], x6
    umov w3, v9.s[0]
    umov x4, v9.d[1]
    lsl x5, x4, #9
    lsr x7, x3, #23
    orr x5, x5, x7
    lsl x6, x3, #41
    lsr x7, x4, #23
    orr x6, x6, x7
    ins v9.s[0], w5
    ins v9.d[1], x6
    umov w3, v10.s[0]
    umov x4, v10.d[1]
    lsl w5, w3, #6
    lsr x6, x4, #58
    orr w5, w5, w6
    lsl x6, x4, #6
    lsr x7, x3, #26
    orr x6, x6, x7
    ins v10.s[0], w5
    ins v10.d[1], x6
    umov w3, v11.s[0]
    umov x4, v11.d[1]
    lsr x5, x4, #21
    lsl x6, x4, #43
    lsl x7, x3, #11
    orr x6, x6, x7
    lsr x7, x4, #53
    orr x6, x6, x7
    ins v11.s[0], w5
    ins v11.d[1], x6
    umov w3, v12.s[0]
    umov x4, v12.d[1]
    lsl w5, w3, #5
    lsr x6, x4, #59
    orr w5, w5, w6
    lsl x6, x4, #5
    lsr x7, x3, #27
    orr x6, x6, x7
    ins v12.s[0], w5
    ins v12.d[1], x6
    umov w3, v13.s[0]
    umov x4, v13.d[1]
    lsr x5, x4, #32
    lsl x6, x4, #32
    orr x6, x6, x3
    ins v13.s[0], w5
    ins v13.d[1], x6
    umov w3, v14.s[0]
    umov x4, v14.d[1]
    lsl x5, x4, #3
    lsr x7, x3, #29
    orr x5, x5, x7
    lsl x6, x3, #35
    lsr x7, x4, #29
    orr x6, x6, x7
    ins v14.s[0], w5
    ins v14.d[1], x6
    umov w3, v15.s[0]
    umov x4, v15.d[1]
    lsl w5, w3, #14
    lsr x6, x4, #50
    orr w5, w5, w6
    lsl x6, x4, #14
    lsr x7, x3, #18
    orr x6, x6, x7
    ins v15.s[0], w5
    ins v15.d[1], x6
    umov w3, v16.s[0]
    umov x4, v16.d[1]
    lsl x5, x4, #6
    lsr x7, x3, #26
    orr x5, x5, x7
    lsl x6, x3, #38
    lsr x7, x4, #26
    orr x6, x6, x7
    ins v16.s[0], w5
    ins v16.d[1], x6
    umov w3, v17.s[0]
    umov x4, v17.d[1]
    lsl w5, w3, #7
    lsr x6, x4, #57
    orr w5, w5, w6
    lsl x6, x4, #7
    lsr x7, x3, #25
    orr x6, x6, x7
    ins v17.s[0], w5
    ins v17.d[1], x6
    umov w3, v18.s[0]
    umov x4, v18.d[1]
    lsr x5, x4, #16
    lsl x6, x4, #48
    lsl x7, x3, #16
    orr x6, x6, x7
    lsr x7, x4, #48
    orr x6, x6, x7
    ins v18.s[0], w5
    ins v18.d[1], x6
    umov w3, v19.s[0]
    umov x4, v19.d[1]
    lsl w5, w3, #1
    lsr x6, x4, #63
    orr w5, w5, w6
    lsl x6, x4, #1
    lsr x7, x3, #31
    orr x6, x6, x7
    ins v19.s[0], w5
    ins v19.d[1], x6
    umov w3, v20.s[0]
    umov x4, v20.d[1]
    lsr x5, x4, #9
    lsl x6, x4, #55
    lsl x7, x3, #23
    orr x6, x6, x7
    lsr x7, x4, #41
    orr x6, x6, x7
    ins v20.s[0], w5
    ins v20.d[1], x6
    umov w3, v21.s[0]
    umov x4, v21.d[1]
    lsl x5, x4, #30
    lsr x7, x3, #2
    orr x5, x5, x7
    lsl x6, x3, #62
    lsr x7, x4, #2
    orr x6, x6, x7
    ins v21.s[0], w5
    ins v21.d[1], x6
    umov w3, v22.s[0]
    umov x4, v22.d[1]
    lsr x5, x4, #19
    lsl x6, x4, #45
    lsl x7, x3, #13
    orr x6, x6, x7
    lsr x7, x4, #51
    orr x6, x6, x7
    ins v22.s[0], w5
    ins v22.d[1], x6
    umov w3, v23.s[0]
    umov x4, v23.d[1]
    lsl w5, w3, #4
    lsr x6, x4, #60
    orr w5, w5, w6
    lsl x6, x4, #4
    lsr x7, x3, #28
    orr x6, x6, x7
    ins v23.s[0], w5
    ins v23.d[1], x6
    ldr q24, [x1], #16
    eor v23.16b, v23.16b, v24.16b
    subs w2, w2, #1
    b.ne .Lllh96_round
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    str q8, [x0, #128]
    str q9, [x0, #144]
    str q10, [x0, #160]
    str q11, [x0, #176]
    str q12, [x0, #192]
    str q13, [x0, #208]
    str q14, [x0, #224]
    str q15, [x0, #240]
    str q16, [x0, #256]
    str q17, [x0, #272]
    str q18, [x0, #288]
    str q19, [x0, #304]
    str q20, [x0, #320]
    str q21, [x0, #336]
    str q22, [x0, #352]
    str q23, [x0, #368]
    add sp, sp, #384
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
.p2align 4
.globl FN(pqf_llh128)
FN(pqf_llh128):
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    sub sp, sp, #384
    ldr q0, [x0, #0]
    ldr q1, [x0, #16]
    ldr q2, [x0, #32]
    ldr q3, [x0, #48]
    ldr q4, [x0, #64]
    ldr q5, [x0, #80]
    ldr q6, [x0, #96]
    ldr q7, [x0, #112]
    ldr q8, [x0, #128]
    ldr q9, [x0, #144]
    ldr q10, [x0, #160]
    ldr q11, [x0, #176]
    ldr q12, [x0, #192]
    ldr q13, [x0, #208]
    ldr q14, [x0, #224]
    ldr q15, [x0, #240]
    ldr q16, [x0, #256]
    ldr q17, [x0, #272]
    ldr q18, [x0, #288]
    ldr q19, [x0, #304]
    ldr q20, [x0, #320]
    ldr q21, [x0, #336]
    ldr q22, [x0, #352]
    ldr q23, [x0, #368]
.Lllh128_round:
    and v24.16b, v4.16b, v12.16b
    eor v24.16b, v24.16b, v8.16b
    eor v24.16b, v24.16b, v0.16b
    mvn v24.16b, v24.16b
    and v25.16b, v8.16b, v16.16b
    eor v25.16b, v25.16b, v12.16b
    eor v25.16b, v25.16b, v4.16b
    mvn v25.16b, v25.16b
    and v26.16b, v12.16b, v20.16b
    eor v26.16b, v26.16b, v16.16b
    eor v26.16b, v26.16b, v8.16b
    and v27.16b, v16.16b, v0.16b
    eor v27.16b, v27.16b, v20.16b
    eor v27.16b, v27.16b, v12.16b
    mvn v27.16b, v27.16b
    and v28.16b, v20.16b, v4.16b
    eor v28.16b, v28.16b, v0.16b
    eor v28.16b, v28.16b, v16.16b
    mvn v28.16b, v28.16b
    and v29.16b, v0.16b, v8.16b
    eor v29.16b, v29.16b, v4.16b
    eor v29.16b, v29.16b, v20.16b
    str q24, [sp, #0]
    str q25, [sp, #64]
    str q26, [sp, #128]
    str q27, [sp, #192]
    str q28, [sp, #256]
    str q29, [sp, #320]
    and v24.16b, v5.16b, v13.16b
    eor v24.16b, v24.16b, v9.16b
    eor v24.16b, v24.16b, v1.16b
    mvn v24.16b, v24.16b
    and v25.16b, v9.16b, v17.16b
    eor v25.16b, v25.16b, v13.16b
    eor v25.16b, v25.16b, v5.16b
    mvn v25.16b, v25.16b
    and v26.16b, v13.16b, v21.16b
    eor v26.16b, v26.16b, v17.16b
    eor v26.16b, v26.16b, v9.16b
    and v27.16b, v17.16b, v1.16b
    eor v27.16b, v27.16b, v21.16b
    eor v27.16b, v27.16b, v13.16b
    mvn v27.16b, v27.16b
    and v28.16b, v21.16b, v5.16b
    eor v28.16b, v28.16b, v1.16b
    eor v28.16b, v28.16b, v17.16b
    mvn v28.16b, v28.16b
    and v29.16b, v1.16b, v9.16b
    eor v29.16b, v29.16b, v5.16b
    eor v29.16b, v29.16b, v21.16b
    str q24, [sp, #16]
    str q25, [sp, #80]
    str q26, [sp, #144]
    str q27, [sp, #208]
    str q28, [sp, #272]
    str q29, [sp, #336]
    and v24.16b, v6.16b, v14.16b
    eor v24.16b, v24.16b, v10.16b
    eor v24.16b, v24.16b, v2.16b
    mvn v24.16b, v24.16b
    and v25.16b, v10.16b, v18.16b
    eor v25.16b, v25.16b, v14.16b
    eor v25.16b, v25.16b, v6.16b
    mvn v25.16b, v25.16b
    and v26.16b, v14.16b, v22.16b
    eor v26.16b, v26.16b, v18.16b
    eor v26.16b, v26.16b, v10.16b
    and v27.16b, v18.16b, v2.16b
    eor v27.16b, v27.16b, v22.16b
    eor v27.16b, v27.16b, v14.16b
    mvn v27.16b, v27.16b
    and v28.16b, v22.16b, v6.16b
    eor v28.16b, v28.16b, v2.16b
    eor v28.16b, v28.16b, v18.16b
    mvn v28.16b, v28.16b
    and v29.16b, v2.16b, v10.16b
    eor v29.16b, v29.16b, v6.16b
    eor v29.16b, v29.16b, v22.16b
    str q24, [sp, #32]
    str q25, [sp, #96]
    str q26, [sp, #160]
    str q27, [sp, #224]
    str q28, [sp, #288]
    str q29, [sp, #352]
    and v24.16b, v7.16b, v15.16b
    eor v24.16b, v24.16b, v11.16b
    eor v24.16b, v24.16b, v3.16b
    mvn v24.16b, v24.16b
    and v25.16b, v11.16b, v19.16b
    eor v25.16b, v25.16b, v15.16b
    eor v25.16b, v25.16b, v7.16b
    mvn v25.16b, v25.16b
    and v26.16b, v15.16b, v23.16b
    eor v26.16b, v26.16b, v19.16b
    eor v26.16b, v26.16b, v11.16b
    and v27.16b, v19.16b, v3.16b
    eor v27.16b, v27.16b, v23.16b
    eor v27.16b, v27.16b, v15.16b
    mvn v27.16b, v27.16b
    and v28.16b, v23.16b, v7.16b
    eor v28.16b, v28.16b, v3.16b
    eor v28.16b, v28.16b, v19.16b
    mvn v28.16b, v28.16b
    and v29.16b, v3.16b, v11.16b
    eor v29.16b, v29.16b, v7.16b
    eor v29.16b, v29.16b, v23.16b
    str q24, [sp, #48]
    str q25, [sp, #112]
    str q26, [sp, #176]
    str q27, [sp, #240]
    str q28, [sp, #304]
    str q29, [sp, #368]
    ldr q24, [sp, #144]
    ldr q25, [sp, #288]
    ldr q26, [sp, #368]
    eor v0.16b, v24.16b, v25.16b
    eor v0.16b, v0.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #288]
    ldr q26, [sp, #368]
    eor v1.16b, v24.16b, v25.16b
    eor v1.16b, v1.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #144]
    ldr q26, [sp, #368]
    eor v2.16b, v24.16b, v25.16b
    eor v2.16b, v2.16b, v26.16b
    ldr q24, [sp, #64]
    ldr q25, [sp, #144]
    ldr q26, [sp, #288]
    eor v3.16b, v24.16b, v25.16b
    eor v3.16b, v3.16b, v26.16b
    ldr q24, [sp, #16]
    ldr q25, [sp, #352]
    ldr q26, [sp, #240]
    eor v4.16b, v24.16b, v25.16b
    eor v4.16b, v4.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #352]
    ldr q26, [sp, #240]
    eor v5.16b, v24.16b, v25.16b
    eor v5.16b, v5.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #16]
    ldr q26, [sp, #240]
    eor v6.16b, v24.16b, v25.16b
    eor v6.16b, v6.16b, v26.16b
    ldr q24, [sp, #128]
    ldr q25, [sp, #16]
    ldr q26, [sp, #352]
    eor v7.16b, v24.16b, v25.16b
    eor v7.16b, v7.16b, v26.16b
    ldr q24, [sp, #272]
    ldr q25, [sp, #96]
    ldr q26, [sp, #48]
    eor v8.16b, v24.16b, v25.16b
    eor v8.16b, v8.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #96]
    ldr q26, [sp, #48]
    eor v9.16b, v24.16b, v25.16b
    eor v9.16b, v9.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #272]
    ldr q26, [sp, #48]
    eor v10.16b, v24.16b, v25.16b
    eor v10.16b, v10.16b, v26.16b
    ldr q24, [sp, #192]
    ldr q25, [sp, #272]
    ldr q26, [sp, #96]
    eor v11.16b, v24.16b, v25.16b
    eor v11.16b, v11.16b, v26.16b
    ldr q24, [sp, #80]
    ldr q25, [sp, #160]
    ldr q26, [sp, #304]
    eor v12.16b, v24.16b, v25.16b
    eor v12.16b, v12.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #160]
    ldr q26, [sp, #304]
    eor v13.16b, v24.16b, v25.16b
    eor v13.16b, v13.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #80]
    ldr q26, [sp, #304]
    eor v14.16b, v24.16b, v25.16b
    eor v14.16b, v14.16b, v26.16b
    ldr q24, [sp, #320]
    ldr q25, [sp, #80]
    ldr q26, [sp, #160]
    eor v15.16b, v24.16b, v25.16b
    eor v15.16b, v15.16b, v26.16b
    ldr q24, [sp, #336]
    ldr q25, [sp, #224]
    ldr q26, [sp, #176]
    eor v16.16b, v24.16b, v25.16b
    eor v16.16b, v16.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #224]
    ldr q26, [sp, #176]
    eor v17.16b, v24.16b, v25.16b
    eor v17.16b, v17.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #336]
    ldr q26, [sp, #176]
    eor v18.16b, v24.16b, v25.16b
    eor v18.16b, v18.16b, v26.16b
    ldr q24, [sp, #0]
    ldr q25, [sp, #336]
    ldr q26, [sp, #224]
    eor v19.16b, v24.16b, v25.16b
    eor v19.16b, v19.16b, v26.16b
    ldr q24, [sp, #208]
    ldr q25, [sp, #32]
    ldr q26, [sp, #112]
    eor v20.16b, v24.16b, v25.16b
    eor v20.16b, v20.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #32]
    ldr q26, [sp, #112]
    eor v21.16b, v24.16b, v25.16b
    eor v21.16b, v21.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #208]
    ldr q26, [sp, #112]
    eor v22.16b, v24.16b, v25.16b
    eor v22.16b, v22.16b, v26.16b
    ldr q24, [sp, #256]
    ldr q25, [sp, #208]
    ldr q26, [sp, #32]
    eor v23.16b, v24.16b, v25.16b
    eor v23.16b, v23.16b, v26.16b
    ext v25.16b, v0.16b, v0.16b, #8
    shl v24.2d, v0.2d, #1
    ushr v25.2d, v25.2d, #63
    orr v0.16b, v24.16b, v25.16b
    ext v25.16b, v1.16b, v1.16b, #8
    shl v24.2d, v1.2d, #16
    ushr v25.2d, v25.2d, #48
    orr v1.16b, v24.16b, v25.16b
    ext v25.16b, v2.16b, v2.16b, #8
    shl v24.2d, v2.2d, #55
    ushr v25.2d, v25.2d, #9
    orr v2.16b, v24.16b, v25.16b
    ext v3.16b, v3.16b, v3.16b, #8
    ext v25.16b, v3.16b, v3.16b, #8
    shl v24.2d, v3.2d, #54
    ushr v25.2d, v25.2d, #10
    orr v3.16b, v24.16b, v25.16b
    ext v25.16b, v4.16b, v4.16b, #8
    shl v24.2d, v4.2d, #10
    ushr v25.2d, v25.2d, #54
    orr v4.16b, v24.16b, v25.16b
    ext v25.16b, v5.16b, v5.16b, #8
    shl v24.2d, v5.2d, #29
    ushr v25.2d, v25.2d, #35
    orr v5.16b, v24.16b, v25.16b
    ext v6.16b, v6.16b, v6.16b, #8
    ext v25.16b, v6.16b, v6.16b, #8
    shl v24.2d, v6.2d, #8
    ushr v25.2d, v25.2d, #56
    orr v6.16b, v24.16b, v25.16b
    ext v25.16b, v7.16b, v7.16b, #8
    shl v24.2d, v7.2d, #11
    ushr v25.2d, v25.2d, #53
    orr v7.16b, v24.16b, v25.16b
    ext v25.16b, v8.16b, v8.16b, #8
    shl v24.2d, v8.2d, #35
    ushr v25.2d, v25.2d, #29
    orr v8.16b, v24.16b, v25.16b
    ext v25.16b, v9.16b, v9.16b, #8
    shl v24.2d, v9.2d, #58
    ushr v25.2d, v25.2d, #6
    orr v9.16b, v24.16b, v25.16b
    ext v10.16b, v10.16b, v10.16b, #8
    ext v25.16b, v10.16b, v10.16b, #8
    shl v24.2d, v10.2d, #41
    ushr v25.2d, v25.2d, #23
    orr v10.16b, v24.16b, v25.16b
    ext v25.16b, v11.16b, v11.16b, #8
    shl v24.2d, v11.2d, #48
    ushr v25.2d, v25.2d, #16
    orr v11.16b, v24.16b, v25.16b
    ext v12.16b, v12.16b, v12.16b, #8
    ext v25.16b, v12.16b, v12.16b, #8
    shl v24.2d, v12.2d, #12
    ushr v25.2d, v25.2d, #52
    orr v12.16b, v24.16b, v25.16b
    ext v13.16b, v13.16b, v13.16b, #8
    ext v25.16b, v13.16b, v13.16b, #8
    shl v24.2d, v13.2d, #39
    ushr v25.2d, v25.2d, #25
    orr v13.16b, v24.16b, v25.16b
    ext v25.16b, v14.16b, v14.16b, #8
    shl v24.2d, v14.2d, #26
    ushr v25.2d, v25.2d, #38
    orr v14.16b, v24.16b, v25.16b
    ext v15.16b, v15.16b, v15.16b, #8
    ext v25.16b, v15.16b, v15.16b, #8
    shl v24.2d, v15.2d, #37
    ushr v25.2d, v25.2d, #27
    orr v15.16b, v24.16b, v25.16b
    ext v25.16b, v16.16b, v16.16b, #8
    shl v24.2d, v16.2d, #5
    ushr v25.2d, v25.2d, #59
    orr v16.16b, v24.16b, v25.16b
    ext v25.16b, v17.16b, v17.16b, #8
    shl v24.2d, v17.2d, #36
    ushr v25.2d, v25.2d, #28
    orr v17.16b, v24.16b, v25.16b
    ext v18.16b, v18.16b, v18.16b, #8
    ext v25.16b, v18.16b, v18.16b, #8
    shl v24.2d, v18.2d, #27
    ushr v25.2d, v25.2d, #37
    orr v18.16b, v24.16b, v25.16b
    ext v25.16b, v19.16b, v19.16b, #8
    shl v24.2d, v19.2d, #42
    ushr v25.2d, v25.2d, #22
    orr v19.16b, v24.16b, v25.16b
    ext v20.16b, v20.16b, v20.16b, #8
    ext v25.16b, v20.16b, v20.16b, #8
    shl v24.2d, v20.2d, #14
    ushr v25.2d, v25.2d, #50
    orr v20.16b, v24.16b, v25.16b
    ext v21.16b, v21.16b, v21.16b, #8
    ext v25.16b, v21.16b, v21.16b, #8
    shl v24.2d, v21.2d, #49
    ushr v25.2d, v25.2d, #15
    orr v21.16b, v24.16b, v25.16b
    ext v25.16b, v22.16b, v22.16b, #8
    shl v24.2d, v22.2d, #44
    ushr v25.2d, v25.2d, #20
    orr v22.16b, v24.16b, v25.16b
    ext v23.16b, v23.16b, v23.16b, #8
    ext v25.16b, v23.16b, v23.16b, #8
    shl v24.2d, v23.2d, #63
    ushr v25.2d, v25.2d, #1
    orr v23.16b, v24.16b, v25.16b
    ldr q24, [x1], #16
    eor v23.16b, v23.16b, v24.16b
    subs w2, w2, #1
    b.ne .Lllh128_round
    str q0, [x0, #0]
    str q1, [x0, #16]
    str q2, [x0, #32]
    str q3, [x0, #48]
    str q4, [x0, #64]
    str q5, [x0, #80]
    str q6, [x0, #96]
    str q7, [x0, #112]
    str q8, [x0, #128]
    str q9, [x0, #144]
    str q10, [x0, #160]
    str q11, [x0, #176]
    str q12, [x0, #192]
    str q13, [x0, #208]
    str q14, [x0, #224]
    str q15, [x0, #240]
    str q16, [x0, #256]
    str q17, [x0, #272]
    str q18, [x0, #288]
    str q19, [x0, #304]
    str q20, [x0, #320]
    str q21, [x0, #336]
    str q22, [x0, #352]
    str q23, [x0, #368]
    add sp, sp, #384
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
    ret
