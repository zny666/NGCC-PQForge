/* Eight independent SM3 streams in two interleaved four-lane states.
 * Preexpanded schedules release the NEON registers for both states.
 * ABI: transposed state[8][8], host-endian message words[16][8]. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4
.globl SYM(pqf_sm3_compress8)
SYM(pqf_sm3_compress8):
sub sp, sp, #1, lsl #12
sub sp, sp, #320
str d8, [sp, #4352]
str d9, [sp, #4360]
str d10, [sp, #4368]
str d11, [sp, #4376]
str d12, [sp, #4384]
str d13, [sp, #4392]
str d14, [sp, #4400]
str d15, [sp, #4408]
ldr q0, [x1, #0]
str q0, [sp, #0]
ldr q1, [x1, #32]
str q1, [sp, #16]
ldr q2, [x1, #64]
str q2, [sp, #32]
ldr q3, [x1, #96]
str q3, [sp, #48]
ldr q4, [x1, #128]
str q4, [sp, #64]
ldr q5, [x1, #160]
str q5, [sp, #80]
ldr q6, [x1, #192]
str q6, [sp, #96]
ldr q7, [x1, #224]
str q7, [sp, #112]
ldr q8, [x1, #256]
str q8, [sp, #128]
ldr q9, [x1, #288]
str q9, [sp, #144]
ldr q10, [x1, #320]
str q10, [sp, #160]
ldr q11, [x1, #352]
str q11, [sp, #176]
ldr q12, [x1, #384]
str q12, [sp, #192]
ldr q13, [x1, #416]
str q13, [sp, #208]
ldr q14, [x1, #448]
str q14, [sp, #224]
ldr q15, [x1, #480]
str q15, [sp, #240]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #256]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #272]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #288]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #304]
shl v16.4s, v1.4s, #15
usra v16.4s, v1.4s, #17
eor3 v16.16b, v16.16b, v4.16b, v11.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v7.4s, #7
usra v17.4s, v7.4s, #25
eor3 v4.16b, v16.16b, v17.16b, v14.16b
str q4, [sp, #320]
shl v16.4s, v2.4s, #15
usra v16.4s, v2.4s, #17
eor3 v16.16b, v16.16b, v5.16b, v12.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v8.4s, #7
usra v17.4s, v8.4s, #25
eor3 v5.16b, v16.16b, v17.16b, v15.16b
str q5, [sp, #336]
shl v16.4s, v3.4s, #15
usra v16.4s, v3.4s, #17
eor3 v16.16b, v16.16b, v6.16b, v13.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v9.4s, #7
usra v17.4s, v9.4s, #25
eor3 v6.16b, v16.16b, v17.16b, v0.16b
str q6, [sp, #352]
shl v16.4s, v4.4s, #15
usra v16.4s, v4.4s, #17
eor3 v16.16b, v16.16b, v7.16b, v14.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v10.4s, #7
usra v17.4s, v10.4s, #25
eor3 v7.16b, v16.16b, v17.16b, v1.16b
str q7, [sp, #368]
shl v16.4s, v5.4s, #15
usra v16.4s, v5.4s, #17
eor3 v16.16b, v16.16b, v8.16b, v15.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v11.4s, #7
usra v17.4s, v11.4s, #25
eor3 v8.16b, v16.16b, v17.16b, v2.16b
str q8, [sp, #384]
shl v16.4s, v6.4s, #15
usra v16.4s, v6.4s, #17
eor3 v16.16b, v16.16b, v9.16b, v0.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v12.4s, #7
usra v17.4s, v12.4s, #25
eor3 v9.16b, v16.16b, v17.16b, v3.16b
str q9, [sp, #400]
shl v16.4s, v7.4s, #15
usra v16.4s, v7.4s, #17
eor3 v16.16b, v16.16b, v10.16b, v1.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v13.4s, #7
usra v17.4s, v13.4s, #25
eor3 v10.16b, v16.16b, v17.16b, v4.16b
str q10, [sp, #416]
shl v16.4s, v8.4s, #15
usra v16.4s, v8.4s, #17
eor3 v16.16b, v16.16b, v11.16b, v2.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v14.4s, #7
usra v17.4s, v14.4s, #25
eor3 v11.16b, v16.16b, v17.16b, v5.16b
str q11, [sp, #432]
shl v16.4s, v9.4s, #15
usra v16.4s, v9.4s, #17
eor3 v16.16b, v16.16b, v12.16b, v3.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v15.4s, #7
usra v17.4s, v15.4s, #25
eor3 v12.16b, v16.16b, v17.16b, v6.16b
str q12, [sp, #448]
shl v16.4s, v10.4s, #15
usra v16.4s, v10.4s, #17
eor3 v16.16b, v16.16b, v13.16b, v4.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v0.4s, #7
usra v17.4s, v0.4s, #25
eor3 v13.16b, v16.16b, v17.16b, v7.16b
str q13, [sp, #464]
shl v16.4s, v11.4s, #15
usra v16.4s, v11.4s, #17
eor3 v16.16b, v16.16b, v14.16b, v5.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v1.4s, #7
usra v17.4s, v1.4s, #25
eor3 v14.16b, v16.16b, v17.16b, v8.16b
str q14, [sp, #480]
shl v16.4s, v12.4s, #15
usra v16.4s, v12.4s, #17
eor3 v16.16b, v16.16b, v15.16b, v6.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v2.4s, #7
usra v17.4s, v2.4s, #25
eor3 v15.16b, v16.16b, v17.16b, v9.16b
str q15, [sp, #496]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #512]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #528]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #544]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #560]
shl v16.4s, v1.4s, #15
usra v16.4s, v1.4s, #17
eor3 v16.16b, v16.16b, v4.16b, v11.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v7.4s, #7
usra v17.4s, v7.4s, #25
eor3 v4.16b, v16.16b, v17.16b, v14.16b
str q4, [sp, #576]
shl v16.4s, v2.4s, #15
usra v16.4s, v2.4s, #17
eor3 v16.16b, v16.16b, v5.16b, v12.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v8.4s, #7
usra v17.4s, v8.4s, #25
eor3 v5.16b, v16.16b, v17.16b, v15.16b
str q5, [sp, #592]
shl v16.4s, v3.4s, #15
usra v16.4s, v3.4s, #17
eor3 v16.16b, v16.16b, v6.16b, v13.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v9.4s, #7
usra v17.4s, v9.4s, #25
eor3 v6.16b, v16.16b, v17.16b, v0.16b
str q6, [sp, #608]
shl v16.4s, v4.4s, #15
usra v16.4s, v4.4s, #17
eor3 v16.16b, v16.16b, v7.16b, v14.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v10.4s, #7
usra v17.4s, v10.4s, #25
eor3 v7.16b, v16.16b, v17.16b, v1.16b
str q7, [sp, #624]
shl v16.4s, v5.4s, #15
usra v16.4s, v5.4s, #17
eor3 v16.16b, v16.16b, v8.16b, v15.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v11.4s, #7
usra v17.4s, v11.4s, #25
eor3 v8.16b, v16.16b, v17.16b, v2.16b
str q8, [sp, #640]
shl v16.4s, v6.4s, #15
usra v16.4s, v6.4s, #17
eor3 v16.16b, v16.16b, v9.16b, v0.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v12.4s, #7
usra v17.4s, v12.4s, #25
eor3 v9.16b, v16.16b, v17.16b, v3.16b
str q9, [sp, #656]
shl v16.4s, v7.4s, #15
usra v16.4s, v7.4s, #17
eor3 v16.16b, v16.16b, v10.16b, v1.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v13.4s, #7
usra v17.4s, v13.4s, #25
eor3 v10.16b, v16.16b, v17.16b, v4.16b
str q10, [sp, #672]
shl v16.4s, v8.4s, #15
usra v16.4s, v8.4s, #17
eor3 v16.16b, v16.16b, v11.16b, v2.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v14.4s, #7
usra v17.4s, v14.4s, #25
eor3 v11.16b, v16.16b, v17.16b, v5.16b
str q11, [sp, #688]
shl v16.4s, v9.4s, #15
usra v16.4s, v9.4s, #17
eor3 v16.16b, v16.16b, v12.16b, v3.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v15.4s, #7
usra v17.4s, v15.4s, #25
eor3 v12.16b, v16.16b, v17.16b, v6.16b
str q12, [sp, #704]
shl v16.4s, v10.4s, #15
usra v16.4s, v10.4s, #17
eor3 v16.16b, v16.16b, v13.16b, v4.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v0.4s, #7
usra v17.4s, v0.4s, #25
eor3 v13.16b, v16.16b, v17.16b, v7.16b
str q13, [sp, #720]
shl v16.4s, v11.4s, #15
usra v16.4s, v11.4s, #17
eor3 v16.16b, v16.16b, v14.16b, v5.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v1.4s, #7
usra v17.4s, v1.4s, #25
eor3 v14.16b, v16.16b, v17.16b, v8.16b
str q14, [sp, #736]
shl v16.4s, v12.4s, #15
usra v16.4s, v12.4s, #17
eor3 v16.16b, v16.16b, v15.16b, v6.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v2.4s, #7
usra v17.4s, v2.4s, #25
eor3 v15.16b, v16.16b, v17.16b, v9.16b
str q15, [sp, #752]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #768]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #784]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #800]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #816]
shl v16.4s, v1.4s, #15
usra v16.4s, v1.4s, #17
eor3 v16.16b, v16.16b, v4.16b, v11.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v7.4s, #7
usra v17.4s, v7.4s, #25
eor3 v4.16b, v16.16b, v17.16b, v14.16b
str q4, [sp, #832]
shl v16.4s, v2.4s, #15
usra v16.4s, v2.4s, #17
eor3 v16.16b, v16.16b, v5.16b, v12.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v8.4s, #7
usra v17.4s, v8.4s, #25
eor3 v5.16b, v16.16b, v17.16b, v15.16b
str q5, [sp, #848]
shl v16.4s, v3.4s, #15
usra v16.4s, v3.4s, #17
eor3 v16.16b, v16.16b, v6.16b, v13.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v9.4s, #7
usra v17.4s, v9.4s, #25
eor3 v6.16b, v16.16b, v17.16b, v0.16b
str q6, [sp, #864]
shl v16.4s, v4.4s, #15
usra v16.4s, v4.4s, #17
eor3 v16.16b, v16.16b, v7.16b, v14.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v10.4s, #7
usra v17.4s, v10.4s, #25
eor3 v7.16b, v16.16b, v17.16b, v1.16b
str q7, [sp, #880]
shl v16.4s, v5.4s, #15
usra v16.4s, v5.4s, #17
eor3 v16.16b, v16.16b, v8.16b, v15.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v11.4s, #7
usra v17.4s, v11.4s, #25
eor3 v8.16b, v16.16b, v17.16b, v2.16b
str q8, [sp, #896]
shl v16.4s, v6.4s, #15
usra v16.4s, v6.4s, #17
eor3 v16.16b, v16.16b, v9.16b, v0.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v12.4s, #7
usra v17.4s, v12.4s, #25
eor3 v9.16b, v16.16b, v17.16b, v3.16b
str q9, [sp, #912]
shl v16.4s, v7.4s, #15
usra v16.4s, v7.4s, #17
eor3 v16.16b, v16.16b, v10.16b, v1.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v13.4s, #7
usra v17.4s, v13.4s, #25
eor3 v10.16b, v16.16b, v17.16b, v4.16b
str q10, [sp, #928]
shl v16.4s, v8.4s, #15
usra v16.4s, v8.4s, #17
eor3 v16.16b, v16.16b, v11.16b, v2.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v14.4s, #7
usra v17.4s, v14.4s, #25
eor3 v11.16b, v16.16b, v17.16b, v5.16b
str q11, [sp, #944]
shl v16.4s, v9.4s, #15
usra v16.4s, v9.4s, #17
eor3 v16.16b, v16.16b, v12.16b, v3.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v15.4s, #7
usra v17.4s, v15.4s, #25
eor3 v12.16b, v16.16b, v17.16b, v6.16b
str q12, [sp, #960]
shl v16.4s, v10.4s, #15
usra v16.4s, v10.4s, #17
eor3 v16.16b, v16.16b, v13.16b, v4.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v0.4s, #7
usra v17.4s, v0.4s, #25
eor3 v13.16b, v16.16b, v17.16b, v7.16b
str q13, [sp, #976]
shl v16.4s, v11.4s, #15
usra v16.4s, v11.4s, #17
eor3 v16.16b, v16.16b, v14.16b, v5.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v1.4s, #7
usra v17.4s, v1.4s, #25
eor3 v14.16b, v16.16b, v17.16b, v8.16b
str q14, [sp, #992]
shl v16.4s, v12.4s, #15
usra v16.4s, v12.4s, #17
eor3 v16.16b, v16.16b, v15.16b, v6.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v2.4s, #7
usra v17.4s, v2.4s, #25
eor3 v15.16b, v16.16b, v17.16b, v9.16b
str q15, [sp, #1008]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #1024]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #1040]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #1056]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #1072]
ldr q0, [x1, #16]
str q0, [sp, #2176]
ldr q1, [x1, #48]
str q1, [sp, #2192]
ldr q2, [x1, #80]
str q2, [sp, #2208]
ldr q3, [x1, #112]
str q3, [sp, #2224]
ldr q4, [x1, #144]
str q4, [sp, #2240]
ldr q5, [x1, #176]
str q5, [sp, #2256]
ldr q6, [x1, #208]
str q6, [sp, #2272]
ldr q7, [x1, #240]
str q7, [sp, #2288]
ldr q8, [x1, #272]
str q8, [sp, #2304]
ldr q9, [x1, #304]
str q9, [sp, #2320]
ldr q10, [x1, #336]
str q10, [sp, #2336]
ldr q11, [x1, #368]
str q11, [sp, #2352]
ldr q12, [x1, #400]
str q12, [sp, #2368]
ldr q13, [x1, #432]
str q13, [sp, #2384]
ldr q14, [x1, #464]
str q14, [sp, #2400]
ldr q15, [x1, #496]
str q15, [sp, #2416]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #2432]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #2448]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #2464]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #2480]
shl v16.4s, v1.4s, #15
usra v16.4s, v1.4s, #17
eor3 v16.16b, v16.16b, v4.16b, v11.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v7.4s, #7
usra v17.4s, v7.4s, #25
eor3 v4.16b, v16.16b, v17.16b, v14.16b
str q4, [sp, #2496]
shl v16.4s, v2.4s, #15
usra v16.4s, v2.4s, #17
eor3 v16.16b, v16.16b, v5.16b, v12.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v8.4s, #7
usra v17.4s, v8.4s, #25
eor3 v5.16b, v16.16b, v17.16b, v15.16b
str q5, [sp, #2512]
shl v16.4s, v3.4s, #15
usra v16.4s, v3.4s, #17
eor3 v16.16b, v16.16b, v6.16b, v13.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v9.4s, #7
usra v17.4s, v9.4s, #25
eor3 v6.16b, v16.16b, v17.16b, v0.16b
str q6, [sp, #2528]
shl v16.4s, v4.4s, #15
usra v16.4s, v4.4s, #17
eor3 v16.16b, v16.16b, v7.16b, v14.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v10.4s, #7
usra v17.4s, v10.4s, #25
eor3 v7.16b, v16.16b, v17.16b, v1.16b
str q7, [sp, #2544]
shl v16.4s, v5.4s, #15
usra v16.4s, v5.4s, #17
eor3 v16.16b, v16.16b, v8.16b, v15.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v11.4s, #7
usra v17.4s, v11.4s, #25
eor3 v8.16b, v16.16b, v17.16b, v2.16b
str q8, [sp, #2560]
shl v16.4s, v6.4s, #15
usra v16.4s, v6.4s, #17
eor3 v16.16b, v16.16b, v9.16b, v0.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v12.4s, #7
usra v17.4s, v12.4s, #25
eor3 v9.16b, v16.16b, v17.16b, v3.16b
str q9, [sp, #2576]
shl v16.4s, v7.4s, #15
usra v16.4s, v7.4s, #17
eor3 v16.16b, v16.16b, v10.16b, v1.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v13.4s, #7
usra v17.4s, v13.4s, #25
eor3 v10.16b, v16.16b, v17.16b, v4.16b
str q10, [sp, #2592]
shl v16.4s, v8.4s, #15
usra v16.4s, v8.4s, #17
eor3 v16.16b, v16.16b, v11.16b, v2.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v14.4s, #7
usra v17.4s, v14.4s, #25
eor3 v11.16b, v16.16b, v17.16b, v5.16b
str q11, [sp, #2608]
shl v16.4s, v9.4s, #15
usra v16.4s, v9.4s, #17
eor3 v16.16b, v16.16b, v12.16b, v3.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v15.4s, #7
usra v17.4s, v15.4s, #25
eor3 v12.16b, v16.16b, v17.16b, v6.16b
str q12, [sp, #2624]
shl v16.4s, v10.4s, #15
usra v16.4s, v10.4s, #17
eor3 v16.16b, v16.16b, v13.16b, v4.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v0.4s, #7
usra v17.4s, v0.4s, #25
eor3 v13.16b, v16.16b, v17.16b, v7.16b
str q13, [sp, #2640]
shl v16.4s, v11.4s, #15
usra v16.4s, v11.4s, #17
eor3 v16.16b, v16.16b, v14.16b, v5.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v1.4s, #7
usra v17.4s, v1.4s, #25
eor3 v14.16b, v16.16b, v17.16b, v8.16b
str q14, [sp, #2656]
shl v16.4s, v12.4s, #15
usra v16.4s, v12.4s, #17
eor3 v16.16b, v16.16b, v15.16b, v6.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v2.4s, #7
usra v17.4s, v2.4s, #25
eor3 v15.16b, v16.16b, v17.16b, v9.16b
str q15, [sp, #2672]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #2688]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #2704]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #2720]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #2736]
shl v16.4s, v1.4s, #15
usra v16.4s, v1.4s, #17
eor3 v16.16b, v16.16b, v4.16b, v11.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v7.4s, #7
usra v17.4s, v7.4s, #25
eor3 v4.16b, v16.16b, v17.16b, v14.16b
str q4, [sp, #2752]
shl v16.4s, v2.4s, #15
usra v16.4s, v2.4s, #17
eor3 v16.16b, v16.16b, v5.16b, v12.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v8.4s, #7
usra v17.4s, v8.4s, #25
eor3 v5.16b, v16.16b, v17.16b, v15.16b
str q5, [sp, #2768]
shl v16.4s, v3.4s, #15
usra v16.4s, v3.4s, #17
eor3 v16.16b, v16.16b, v6.16b, v13.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v9.4s, #7
usra v17.4s, v9.4s, #25
eor3 v6.16b, v16.16b, v17.16b, v0.16b
str q6, [sp, #2784]
shl v16.4s, v4.4s, #15
usra v16.4s, v4.4s, #17
eor3 v16.16b, v16.16b, v7.16b, v14.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v10.4s, #7
usra v17.4s, v10.4s, #25
eor3 v7.16b, v16.16b, v17.16b, v1.16b
str q7, [sp, #2800]
shl v16.4s, v5.4s, #15
usra v16.4s, v5.4s, #17
eor3 v16.16b, v16.16b, v8.16b, v15.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v11.4s, #7
usra v17.4s, v11.4s, #25
eor3 v8.16b, v16.16b, v17.16b, v2.16b
str q8, [sp, #2816]
shl v16.4s, v6.4s, #15
usra v16.4s, v6.4s, #17
eor3 v16.16b, v16.16b, v9.16b, v0.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v12.4s, #7
usra v17.4s, v12.4s, #25
eor3 v9.16b, v16.16b, v17.16b, v3.16b
str q9, [sp, #2832]
shl v16.4s, v7.4s, #15
usra v16.4s, v7.4s, #17
eor3 v16.16b, v16.16b, v10.16b, v1.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v13.4s, #7
usra v17.4s, v13.4s, #25
eor3 v10.16b, v16.16b, v17.16b, v4.16b
str q10, [sp, #2848]
shl v16.4s, v8.4s, #15
usra v16.4s, v8.4s, #17
eor3 v16.16b, v16.16b, v11.16b, v2.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v14.4s, #7
usra v17.4s, v14.4s, #25
eor3 v11.16b, v16.16b, v17.16b, v5.16b
str q11, [sp, #2864]
shl v16.4s, v9.4s, #15
usra v16.4s, v9.4s, #17
eor3 v16.16b, v16.16b, v12.16b, v3.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v15.4s, #7
usra v17.4s, v15.4s, #25
eor3 v12.16b, v16.16b, v17.16b, v6.16b
str q12, [sp, #2880]
shl v16.4s, v10.4s, #15
usra v16.4s, v10.4s, #17
eor3 v16.16b, v16.16b, v13.16b, v4.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v0.4s, #7
usra v17.4s, v0.4s, #25
eor3 v13.16b, v16.16b, v17.16b, v7.16b
str q13, [sp, #2896]
shl v16.4s, v11.4s, #15
usra v16.4s, v11.4s, #17
eor3 v16.16b, v16.16b, v14.16b, v5.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v1.4s, #7
usra v17.4s, v1.4s, #25
eor3 v14.16b, v16.16b, v17.16b, v8.16b
str q14, [sp, #2912]
shl v16.4s, v12.4s, #15
usra v16.4s, v12.4s, #17
eor3 v16.16b, v16.16b, v15.16b, v6.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v2.4s, #7
usra v17.4s, v2.4s, #25
eor3 v15.16b, v16.16b, v17.16b, v9.16b
str q15, [sp, #2928]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #2944]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #2960]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #2976]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #2992]
shl v16.4s, v1.4s, #15
usra v16.4s, v1.4s, #17
eor3 v16.16b, v16.16b, v4.16b, v11.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v7.4s, #7
usra v17.4s, v7.4s, #25
eor3 v4.16b, v16.16b, v17.16b, v14.16b
str q4, [sp, #3008]
shl v16.4s, v2.4s, #15
usra v16.4s, v2.4s, #17
eor3 v16.16b, v16.16b, v5.16b, v12.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v8.4s, #7
usra v17.4s, v8.4s, #25
eor3 v5.16b, v16.16b, v17.16b, v15.16b
str q5, [sp, #3024]
shl v16.4s, v3.4s, #15
usra v16.4s, v3.4s, #17
eor3 v16.16b, v16.16b, v6.16b, v13.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v9.4s, #7
usra v17.4s, v9.4s, #25
eor3 v6.16b, v16.16b, v17.16b, v0.16b
str q6, [sp, #3040]
shl v16.4s, v4.4s, #15
usra v16.4s, v4.4s, #17
eor3 v16.16b, v16.16b, v7.16b, v14.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v10.4s, #7
usra v17.4s, v10.4s, #25
eor3 v7.16b, v16.16b, v17.16b, v1.16b
str q7, [sp, #3056]
shl v16.4s, v5.4s, #15
usra v16.4s, v5.4s, #17
eor3 v16.16b, v16.16b, v8.16b, v15.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v11.4s, #7
usra v17.4s, v11.4s, #25
eor3 v8.16b, v16.16b, v17.16b, v2.16b
str q8, [sp, #3072]
shl v16.4s, v6.4s, #15
usra v16.4s, v6.4s, #17
eor3 v16.16b, v16.16b, v9.16b, v0.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v12.4s, #7
usra v17.4s, v12.4s, #25
eor3 v9.16b, v16.16b, v17.16b, v3.16b
str q9, [sp, #3088]
shl v16.4s, v7.4s, #15
usra v16.4s, v7.4s, #17
eor3 v16.16b, v16.16b, v10.16b, v1.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v13.4s, #7
usra v17.4s, v13.4s, #25
eor3 v10.16b, v16.16b, v17.16b, v4.16b
str q10, [sp, #3104]
shl v16.4s, v8.4s, #15
usra v16.4s, v8.4s, #17
eor3 v16.16b, v16.16b, v11.16b, v2.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v14.4s, #7
usra v17.4s, v14.4s, #25
eor3 v11.16b, v16.16b, v17.16b, v5.16b
str q11, [sp, #3120]
shl v16.4s, v9.4s, #15
usra v16.4s, v9.4s, #17
eor3 v16.16b, v16.16b, v12.16b, v3.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v15.4s, #7
usra v17.4s, v15.4s, #25
eor3 v12.16b, v16.16b, v17.16b, v6.16b
str q12, [sp, #3136]
shl v16.4s, v10.4s, #15
usra v16.4s, v10.4s, #17
eor3 v16.16b, v16.16b, v13.16b, v4.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v0.4s, #7
usra v17.4s, v0.4s, #25
eor3 v13.16b, v16.16b, v17.16b, v7.16b
str q13, [sp, #3152]
shl v16.4s, v11.4s, #15
usra v16.4s, v11.4s, #17
eor3 v16.16b, v16.16b, v14.16b, v5.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v1.4s, #7
usra v17.4s, v1.4s, #25
eor3 v14.16b, v16.16b, v17.16b, v8.16b
str q14, [sp, #3168]
shl v16.4s, v12.4s, #15
usra v16.4s, v12.4s, #17
eor3 v16.16b, v16.16b, v15.16b, v6.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v2.4s, #7
usra v17.4s, v2.4s, #25
eor3 v15.16b, v16.16b, v17.16b, v9.16b
str q15, [sp, #3184]
shl v16.4s, v13.4s, #15
usra v16.4s, v13.4s, #17
eor3 v16.16b, v16.16b, v0.16b, v7.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v3.4s, #7
usra v17.4s, v3.4s, #25
eor3 v0.16b, v16.16b, v17.16b, v10.16b
str q0, [sp, #3200]
shl v16.4s, v14.4s, #15
usra v16.4s, v14.4s, #17
eor3 v16.16b, v16.16b, v1.16b, v8.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v4.4s, #7
usra v17.4s, v4.4s, #25
eor3 v1.16b, v16.16b, v17.16b, v11.16b
str q1, [sp, #3216]
shl v16.4s, v15.4s, #15
usra v16.4s, v15.4s, #17
eor3 v16.16b, v16.16b, v2.16b, v9.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v5.4s, #7
usra v17.4s, v5.4s, #25
eor3 v2.16b, v16.16b, v17.16b, v12.16b
str q2, [sp, #3232]
shl v16.4s, v0.4s, #15
usra v16.4s, v0.4s, #17
eor3 v16.16b, v16.16b, v3.16b, v10.16b
shl v17.4s, v16.4s, #15
usra v17.4s, v16.4s, #17
shl v18.4s, v16.4s, #23
usra v18.4s, v16.4s, #9
eor3 v16.16b, v16.16b, v17.16b, v18.16b
shl v17.4s, v6.4s, #7
usra v17.4s, v6.4s, #25
eor3 v3.16b, v16.16b, v17.16b, v13.16b
str q3, [sp, #3248]
ldp q0, q8, [x0, #0]
ldp q1, q9, [x0, #32]
ldp q2, q10, [x0, #64]
ldp q3, q11, [x0, #96]
ldp q4, q12, [x0, #128]
ldp q5, q13, [x0, #160]
ldp q6, q14, [x0, #192]
ldp q7, q15, [x0, #224]
#ifdef __APPLE__
adrp x2, Lpqf_sm3_t8@PAGE
add x2, x2, Lpqf_sm3_t8@PAGEOFF
#else
adrp x2, Lpqf_sm3_t8
add x2, x2, :lo12:Lpqf_sm3_t8
#endif
ldr q16, [x2, #0]
ldr q24, [x2, #0]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v0.16b, v1.16b, v2.16b
eor3 v27.16b, v8.16b, v9.16b, v10.16b
eor3 v20.16b, v4.16b, v5.16b, v6.16b
eor3 v28.16b, v12.16b, v13.16b, v14.16b
ldr q22, [sp, #0]
ldr q30, [sp, #2176]
ldr q23, [sp, #64]
ldr q31, [sp, #2240]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #16]
ldr q24, [x2, #16]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v3.16b, v0.16b, v1.16b
eor3 v27.16b, v11.16b, v8.16b, v9.16b
eor3 v20.16b, v7.16b, v4.16b, v5.16b
eor3 v28.16b, v15.16b, v12.16b, v13.16b
ldr q22, [sp, #16]
ldr q30, [sp, #2192]
ldr q23, [sp, #80]
ldr q31, [sp, #2256]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #32]
ldr q24, [x2, #32]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v2.16b, v3.16b, v0.16b
eor3 v27.16b, v10.16b, v11.16b, v8.16b
eor3 v20.16b, v6.16b, v7.16b, v4.16b
eor3 v28.16b, v14.16b, v15.16b, v12.16b
ldr q22, [sp, #32]
ldr q30, [sp, #2208]
ldr q23, [sp, #96]
ldr q31, [sp, #2272]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #48]
ldr q24, [x2, #48]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v1.16b, v2.16b, v3.16b
eor3 v27.16b, v9.16b, v10.16b, v11.16b
eor3 v20.16b, v5.16b, v6.16b, v7.16b
eor3 v28.16b, v13.16b, v14.16b, v15.16b
ldr q22, [sp, #48]
ldr q30, [sp, #2224]
ldr q23, [sp, #112]
ldr q31, [sp, #2288]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #64]
ldr q24, [x2, #64]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v0.16b, v1.16b, v2.16b
eor3 v27.16b, v8.16b, v9.16b, v10.16b
eor3 v20.16b, v4.16b, v5.16b, v6.16b
eor3 v28.16b, v12.16b, v13.16b, v14.16b
ldr q22, [sp, #64]
ldr q30, [sp, #2240]
ldr q23, [sp, #128]
ldr q31, [sp, #2304]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #80]
ldr q24, [x2, #80]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v3.16b, v0.16b, v1.16b
eor3 v27.16b, v11.16b, v8.16b, v9.16b
eor3 v20.16b, v7.16b, v4.16b, v5.16b
eor3 v28.16b, v15.16b, v12.16b, v13.16b
ldr q22, [sp, #80]
ldr q30, [sp, #2256]
ldr q23, [sp, #144]
ldr q31, [sp, #2320]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #96]
ldr q24, [x2, #96]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v2.16b, v3.16b, v0.16b
eor3 v27.16b, v10.16b, v11.16b, v8.16b
eor3 v20.16b, v6.16b, v7.16b, v4.16b
eor3 v28.16b, v14.16b, v15.16b, v12.16b
ldr q22, [sp, #96]
ldr q30, [sp, #2272]
ldr q23, [sp, #160]
ldr q31, [sp, #2336]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #112]
ldr q24, [x2, #112]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v1.16b, v2.16b, v3.16b
eor3 v27.16b, v9.16b, v10.16b, v11.16b
eor3 v20.16b, v5.16b, v6.16b, v7.16b
eor3 v28.16b, v13.16b, v14.16b, v15.16b
ldr q22, [sp, #112]
ldr q30, [sp, #2288]
ldr q23, [sp, #176]
ldr q31, [sp, #2352]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #128]
ldr q24, [x2, #128]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v0.16b, v1.16b, v2.16b
eor3 v27.16b, v8.16b, v9.16b, v10.16b
eor3 v20.16b, v4.16b, v5.16b, v6.16b
eor3 v28.16b, v12.16b, v13.16b, v14.16b
ldr q22, [sp, #128]
ldr q30, [sp, #2304]
ldr q23, [sp, #192]
ldr q31, [sp, #2368]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #144]
ldr q24, [x2, #144]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v3.16b, v0.16b, v1.16b
eor3 v27.16b, v11.16b, v8.16b, v9.16b
eor3 v20.16b, v7.16b, v4.16b, v5.16b
eor3 v28.16b, v15.16b, v12.16b, v13.16b
ldr q22, [sp, #144]
ldr q30, [sp, #2320]
ldr q23, [sp, #208]
ldr q31, [sp, #2384]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #160]
ldr q24, [x2, #160]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v2.16b, v3.16b, v0.16b
eor3 v27.16b, v10.16b, v11.16b, v8.16b
eor3 v20.16b, v6.16b, v7.16b, v4.16b
eor3 v28.16b, v14.16b, v15.16b, v12.16b
ldr q22, [sp, #160]
ldr q30, [sp, #2336]
ldr q23, [sp, #224]
ldr q31, [sp, #2400]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #176]
ldr q24, [x2, #176]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v1.16b, v2.16b, v3.16b
eor3 v27.16b, v9.16b, v10.16b, v11.16b
eor3 v20.16b, v5.16b, v6.16b, v7.16b
eor3 v28.16b, v13.16b, v14.16b, v15.16b
ldr q22, [sp, #176]
ldr q30, [sp, #2352]
ldr q23, [sp, #240]
ldr q31, [sp, #2416]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #192]
ldr q24, [x2, #192]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v0.16b, v1.16b, v2.16b
eor3 v27.16b, v8.16b, v9.16b, v10.16b
eor3 v20.16b, v4.16b, v5.16b, v6.16b
eor3 v28.16b, v12.16b, v13.16b, v14.16b
ldr q22, [sp, #192]
ldr q30, [sp, #2368]
ldr q23, [sp, #256]
ldr q31, [sp, #2432]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #208]
ldr q24, [x2, #208]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v3.16b, v0.16b, v1.16b
eor3 v27.16b, v11.16b, v8.16b, v9.16b
eor3 v20.16b, v7.16b, v4.16b, v5.16b
eor3 v28.16b, v15.16b, v12.16b, v13.16b
ldr q22, [sp, #208]
ldr q30, [sp, #2384]
ldr q23, [sp, #272]
ldr q31, [sp, #2448]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #224]
ldr q24, [x2, #224]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v2.16b, v3.16b, v0.16b
eor3 v27.16b, v10.16b, v11.16b, v8.16b
eor3 v20.16b, v6.16b, v7.16b, v4.16b
eor3 v28.16b, v14.16b, v15.16b, v12.16b
ldr q22, [sp, #224]
ldr q30, [sp, #2400]
ldr q23, [sp, #288]
ldr q31, [sp, #2464]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #240]
ldr q24, [x2, #240]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor3 v19.16b, v1.16b, v2.16b, v3.16b
eor3 v27.16b, v9.16b, v10.16b, v11.16b
eor3 v20.16b, v5.16b, v6.16b, v7.16b
eor3 v28.16b, v13.16b, v14.16b, v15.16b
ldr q22, [sp, #240]
ldr q30, [sp, #2416]
ldr q23, [sp, #304]
ldr q31, [sp, #2480]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #256]
ldr q24, [x2, #256]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #256]
ldr q30, [sp, #2432]
ldr q23, [sp, #320]
ldr q31, [sp, #2496]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #272]
ldr q24, [x2, #272]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #272]
ldr q30, [sp, #2448]
ldr q23, [sp, #336]
ldr q31, [sp, #2512]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #288]
ldr q24, [x2, #288]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #288]
ldr q30, [sp, #2464]
ldr q23, [sp, #352]
ldr q31, [sp, #2528]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #304]
ldr q24, [x2, #304]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #304]
ldr q30, [sp, #2480]
ldr q23, [sp, #368]
ldr q31, [sp, #2544]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #320]
ldr q24, [x2, #320]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #320]
ldr q30, [sp, #2496]
ldr q23, [sp, #384]
ldr q31, [sp, #2560]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #336]
ldr q24, [x2, #336]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #336]
ldr q30, [sp, #2512]
ldr q23, [sp, #400]
ldr q31, [sp, #2576]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #352]
ldr q24, [x2, #352]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #352]
ldr q30, [sp, #2528]
ldr q23, [sp, #416]
ldr q31, [sp, #2592]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #368]
ldr q24, [x2, #368]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #368]
ldr q30, [sp, #2544]
ldr q23, [sp, #432]
ldr q31, [sp, #2608]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #384]
ldr q24, [x2, #384]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #384]
ldr q30, [sp, #2560]
ldr q23, [sp, #448]
ldr q31, [sp, #2624]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #400]
ldr q24, [x2, #400]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #400]
ldr q30, [sp, #2576]
ldr q23, [sp, #464]
ldr q31, [sp, #2640]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #416]
ldr q24, [x2, #416]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #416]
ldr q30, [sp, #2592]
ldr q23, [sp, #480]
ldr q31, [sp, #2656]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #432]
ldr q24, [x2, #432]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #432]
ldr q30, [sp, #2608]
ldr q23, [sp, #496]
ldr q31, [sp, #2672]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #448]
ldr q24, [x2, #448]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #448]
ldr q30, [sp, #2624]
ldr q23, [sp, #512]
ldr q31, [sp, #2688]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #464]
ldr q24, [x2, #464]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #464]
ldr q30, [sp, #2640]
ldr q23, [sp, #528]
ldr q31, [sp, #2704]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #480]
ldr q24, [x2, #480]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #480]
ldr q30, [sp, #2656]
ldr q23, [sp, #544]
ldr q31, [sp, #2720]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #496]
ldr q24, [x2, #496]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #496]
ldr q30, [sp, #2672]
ldr q23, [sp, #560]
ldr q31, [sp, #2736]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #512]
ldr q24, [x2, #512]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #512]
ldr q30, [sp, #2688]
ldr q23, [sp, #576]
ldr q31, [sp, #2752]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #528]
ldr q24, [x2, #528]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #528]
ldr q30, [sp, #2704]
ldr q23, [sp, #592]
ldr q31, [sp, #2768]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #544]
ldr q24, [x2, #544]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #544]
ldr q30, [sp, #2720]
ldr q23, [sp, #608]
ldr q31, [sp, #2784]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #560]
ldr q24, [x2, #560]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #560]
ldr q30, [sp, #2736]
ldr q23, [sp, #624]
ldr q31, [sp, #2800]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #576]
ldr q24, [x2, #576]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #576]
ldr q30, [sp, #2752]
ldr q23, [sp, #640]
ldr q31, [sp, #2816]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #592]
ldr q24, [x2, #592]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #592]
ldr q30, [sp, #2768]
ldr q23, [sp, #656]
ldr q31, [sp, #2832]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #608]
ldr q24, [x2, #608]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #608]
ldr q30, [sp, #2784]
ldr q23, [sp, #672]
ldr q31, [sp, #2848]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #624]
ldr q24, [x2, #624]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #624]
ldr q30, [sp, #2800]
ldr q23, [sp, #688]
ldr q31, [sp, #2864]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #640]
ldr q24, [x2, #640]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #640]
ldr q30, [sp, #2816]
ldr q23, [sp, #704]
ldr q31, [sp, #2880]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #656]
ldr q24, [x2, #656]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #656]
ldr q30, [sp, #2832]
ldr q23, [sp, #720]
ldr q31, [sp, #2896]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #672]
ldr q24, [x2, #672]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #672]
ldr q30, [sp, #2848]
ldr q23, [sp, #736]
ldr q31, [sp, #2912]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #688]
ldr q24, [x2, #688]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #688]
ldr q30, [sp, #2864]
ldr q23, [sp, #752]
ldr q31, [sp, #2928]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #704]
ldr q24, [x2, #704]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #704]
ldr q30, [sp, #2880]
ldr q23, [sp, #768]
ldr q31, [sp, #2944]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #720]
ldr q24, [x2, #720]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #720]
ldr q30, [sp, #2896]
ldr q23, [sp, #784]
ldr q31, [sp, #2960]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #736]
ldr q24, [x2, #736]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #736]
ldr q30, [sp, #2912]
ldr q23, [sp, #800]
ldr q31, [sp, #2976]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #752]
ldr q24, [x2, #752]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #752]
ldr q30, [sp, #2928]
ldr q23, [sp, #816]
ldr q31, [sp, #2992]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #768]
ldr q24, [x2, #768]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #768]
ldr q30, [sp, #2944]
ldr q23, [sp, #832]
ldr q31, [sp, #3008]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #784]
ldr q24, [x2, #784]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #784]
ldr q30, [sp, #2960]
ldr q23, [sp, #848]
ldr q31, [sp, #3024]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #800]
ldr q24, [x2, #800]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #800]
ldr q30, [sp, #2976]
ldr q23, [sp, #864]
ldr q31, [sp, #3040]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #816]
ldr q24, [x2, #816]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #816]
ldr q30, [sp, #2992]
ldr q23, [sp, #880]
ldr q31, [sp, #3056]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #832]
ldr q24, [x2, #832]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #832]
ldr q30, [sp, #3008]
ldr q23, [sp, #896]
ldr q31, [sp, #3072]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #848]
ldr q24, [x2, #848]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #848]
ldr q30, [sp, #3024]
ldr q23, [sp, #912]
ldr q31, [sp, #3088]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #864]
ldr q24, [x2, #864]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #864]
ldr q30, [sp, #3040]
ldr q23, [sp, #928]
ldr q31, [sp, #3104]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #880]
ldr q24, [x2, #880]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #880]
ldr q30, [sp, #3056]
ldr q23, [sp, #944]
ldr q31, [sp, #3120]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #896]
ldr q24, [x2, #896]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #896]
ldr q30, [sp, #3072]
ldr q23, [sp, #960]
ldr q31, [sp, #3136]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #912]
ldr q24, [x2, #912]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #912]
ldr q30, [sp, #3088]
ldr q23, [sp, #976]
ldr q31, [sp, #3152]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #928]
ldr q24, [x2, #928]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #928]
ldr q30, [sp, #3104]
ldr q23, [sp, #992]
ldr q31, [sp, #3168]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #944]
ldr q24, [x2, #944]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #944]
ldr q30, [sp, #3120]
ldr q23, [sp, #1008]
ldr q31, [sp, #3184]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #960]
ldr q24, [x2, #960]
shl v17.4s, v0.4s, #12
shl v25.4s, v8.4s, #12
usra v17.4s, v0.4s, #20
usra v25.4s, v8.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v4.4s
add v24.4s, v24.4s, v12.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v1.16b, v2.16b
eor v27.16b, v9.16b, v10.16b
and v19.16b, v19.16b, v0.16b
and v27.16b, v27.16b, v8.16b
and v21.16b, v1.16b, v2.16b
and v29.16b, v9.16b, v10.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v5.16b, v6.16b
eor v28.16b, v13.16b, v14.16b
and v20.16b, v20.16b, v4.16b
and v28.16b, v28.16b, v12.16b
eor v20.16b, v20.16b, v6.16b
eor v28.16b, v28.16b, v14.16b
ldr q22, [sp, #960]
ldr q30, [sp, #3136]
ldr q23, [sp, #1024]
ldr q31, [sp, #3200]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v3.4s, v23.4s
add v29.4s, v11.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v3.4s, v19.4s, v21.4s
add v11.4s, v27.4s, v29.4s
add v21.4s, v7.4s, v22.4s
add v29.4s, v15.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v1.4s, #9
shl v24.4s, v9.4s, #9
usra v16.4s, v1.4s, #23
usra v24.4s, v9.4s, #23
mov v1.16b, v16.16b
mov v9.16b, v24.16b
shl v16.4s, v5.4s, #19
shl v24.4s, v13.4s, #19
usra v16.4s, v5.4s, #13
usra v24.4s, v13.4s, #13
mov v5.16b, v16.16b
mov v13.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v7.16b, v20.16b, v16.16b, v17.16b
eor3 v15.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #976]
ldr q24, [x2, #976]
shl v17.4s, v3.4s, #12
shl v25.4s, v11.4s, #12
usra v17.4s, v3.4s, #20
usra v25.4s, v11.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v7.4s
add v24.4s, v24.4s, v15.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v0.16b, v1.16b
eor v27.16b, v8.16b, v9.16b
and v19.16b, v19.16b, v3.16b
and v27.16b, v27.16b, v11.16b
and v21.16b, v0.16b, v1.16b
and v29.16b, v8.16b, v9.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v4.16b, v5.16b
eor v28.16b, v12.16b, v13.16b
and v20.16b, v20.16b, v7.16b
and v28.16b, v28.16b, v15.16b
eor v20.16b, v20.16b, v5.16b
eor v28.16b, v28.16b, v13.16b
ldr q22, [sp, #976]
ldr q30, [sp, #3152]
ldr q23, [sp, #1040]
ldr q31, [sp, #3216]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v2.4s, v23.4s
add v29.4s, v10.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v2.4s, v19.4s, v21.4s
add v10.4s, v27.4s, v29.4s
add v21.4s, v6.4s, v22.4s
add v29.4s, v14.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v0.4s, #9
shl v24.4s, v8.4s, #9
usra v16.4s, v0.4s, #23
usra v24.4s, v8.4s, #23
mov v0.16b, v16.16b
mov v8.16b, v24.16b
shl v16.4s, v4.4s, #19
shl v24.4s, v12.4s, #19
usra v16.4s, v4.4s, #13
usra v24.4s, v12.4s, #13
mov v4.16b, v16.16b
mov v12.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v6.16b, v20.16b, v16.16b, v17.16b
eor3 v14.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #992]
ldr q24, [x2, #992]
shl v17.4s, v2.4s, #12
shl v25.4s, v10.4s, #12
usra v17.4s, v2.4s, #20
usra v25.4s, v10.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v6.4s
add v24.4s, v24.4s, v14.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v3.16b, v0.16b
eor v27.16b, v11.16b, v8.16b
and v19.16b, v19.16b, v2.16b
and v27.16b, v27.16b, v10.16b
and v21.16b, v3.16b, v0.16b
and v29.16b, v11.16b, v8.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v7.16b, v4.16b
eor v28.16b, v15.16b, v12.16b
and v20.16b, v20.16b, v6.16b
and v28.16b, v28.16b, v14.16b
eor v20.16b, v20.16b, v4.16b
eor v28.16b, v28.16b, v12.16b
ldr q22, [sp, #992]
ldr q30, [sp, #3168]
ldr q23, [sp, #1056]
ldr q31, [sp, #3232]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v1.4s, v23.4s
add v29.4s, v9.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v1.4s, v19.4s, v21.4s
add v9.4s, v27.4s, v29.4s
add v21.4s, v5.4s, v22.4s
add v29.4s, v13.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v3.4s, #9
shl v24.4s, v11.4s, #9
usra v16.4s, v3.4s, #23
usra v24.4s, v11.4s, #23
mov v3.16b, v16.16b
mov v11.16b, v24.16b
shl v16.4s, v7.4s, #19
shl v24.4s, v15.4s, #19
usra v16.4s, v7.4s, #13
usra v24.4s, v15.4s, #13
mov v7.16b, v16.16b
mov v15.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v5.16b, v20.16b, v16.16b, v17.16b
eor3 v13.16b, v28.16b, v24.16b, v25.16b
ldr q16, [x2, #1008]
ldr q24, [x2, #1008]
shl v17.4s, v1.4s, #12
shl v25.4s, v9.4s, #12
usra v17.4s, v1.4s, #20
usra v25.4s, v9.4s, #20
add v16.4s, v16.4s, v17.4s
add v24.4s, v24.4s, v25.4s
add v16.4s, v16.4s, v5.4s
add v24.4s, v24.4s, v13.4s
shl v18.4s, v16.4s, #7
shl v26.4s, v24.4s, #7
usra v18.4s, v16.4s, #25
usra v26.4s, v24.4s, #25
eor v17.16b, v17.16b, v18.16b
eor v25.16b, v25.16b, v26.16b
eor v19.16b, v2.16b, v3.16b
eor v27.16b, v10.16b, v11.16b
and v19.16b, v19.16b, v1.16b
and v27.16b, v27.16b, v9.16b
and v21.16b, v2.16b, v3.16b
and v29.16b, v10.16b, v11.16b
eor v19.16b, v19.16b, v21.16b
eor v27.16b, v27.16b, v29.16b
eor v20.16b, v6.16b, v7.16b
eor v28.16b, v14.16b, v15.16b
and v20.16b, v20.16b, v5.16b
and v28.16b, v28.16b, v13.16b
eor v20.16b, v20.16b, v7.16b
eor v28.16b, v28.16b, v15.16b
ldr q22, [sp, #1008]
ldr q30, [sp, #3184]
ldr q23, [sp, #1072]
ldr q31, [sp, #3248]
eor v23.16b, v22.16b, v23.16b
eor v31.16b, v30.16b, v31.16b
add v21.4s, v0.4s, v23.4s
add v29.4s, v8.4s, v31.4s
add v19.4s, v19.4s, v17.4s
add v27.4s, v27.4s, v25.4s
add v0.4s, v19.4s, v21.4s
add v8.4s, v27.4s, v29.4s
add v21.4s, v4.4s, v22.4s
add v29.4s, v12.4s, v30.4s
add v20.4s, v20.4s, v18.4s
add v28.4s, v28.4s, v26.4s
add v20.4s, v20.4s, v21.4s
add v28.4s, v28.4s, v29.4s
shl v16.4s, v2.4s, #9
shl v24.4s, v10.4s, #9
usra v16.4s, v2.4s, #23
usra v24.4s, v10.4s, #23
mov v2.16b, v16.16b
mov v10.16b, v24.16b
shl v16.4s, v6.4s, #19
shl v24.4s, v14.4s, #19
usra v16.4s, v6.4s, #13
usra v24.4s, v14.4s, #13
mov v6.16b, v16.16b
mov v14.16b, v24.16b
shl v16.4s, v20.4s, #9
shl v24.4s, v28.4s, #9
usra v16.4s, v20.4s, #23
usra v24.4s, v28.4s, #23
shl v17.4s, v20.4s, #17
shl v25.4s, v28.4s, #17
usra v17.4s, v20.4s, #15
usra v25.4s, v28.4s, #15
eor3 v4.16b, v20.16b, v16.16b, v17.16b
eor3 v12.16b, v28.16b, v24.16b, v25.16b
ldp q16, q17, [x0, #0]
eor v0.16b, v0.16b, v16.16b
eor v8.16b, v8.16b, v17.16b
stp q0, q8, [x0, #0]
ldp q16, q17, [x0, #32]
eor v1.16b, v1.16b, v16.16b
eor v9.16b, v9.16b, v17.16b
stp q1, q9, [x0, #32]
ldp q16, q17, [x0, #64]
eor v2.16b, v2.16b, v16.16b
eor v10.16b, v10.16b, v17.16b
stp q2, q10, [x0, #64]
ldp q16, q17, [x0, #96]
eor v3.16b, v3.16b, v16.16b
eor v11.16b, v11.16b, v17.16b
stp q3, q11, [x0, #96]
ldp q16, q17, [x0, #128]
eor v4.16b, v4.16b, v16.16b
eor v12.16b, v12.16b, v17.16b
stp q4, q12, [x0, #128]
ldp q16, q17, [x0, #160]
eor v5.16b, v5.16b, v16.16b
eor v13.16b, v13.16b, v17.16b
stp q5, q13, [x0, #160]
ldp q16, q17, [x0, #192]
eor v6.16b, v6.16b, v16.16b
eor v14.16b, v14.16b, v17.16b
stp q6, q14, [x0, #192]
ldp q16, q17, [x0, #224]
eor v7.16b, v7.16b, v16.16b
eor v15.16b, v15.16b, v17.16b
stp q7, q15, [x0, #224]
ldr d8, [sp, #4352]
ldr d9, [sp, #4360]
ldr d10, [sp, #4368]
ldr d11, [sp, #4376]
ldr d12, [sp, #4384]
ldr d13, [sp, #4392]
ldr d14, [sp, #4400]
ldr d15, [sp, #4408]
add sp, sp, #320
add sp, sp, #1, lsl #12
ret
.p2align 4
Lpqf_sm3_t8:
.long 0x79cc4519, 0x79cc4519, 0x79cc4519, 0x79cc4519
.long 0xf3988a32, 0xf3988a32, 0xf3988a32, 0xf3988a32
.long 0xe7311465, 0xe7311465, 0xe7311465, 0xe7311465
.long 0xce6228cb, 0xce6228cb, 0xce6228cb, 0xce6228cb
.long 0x9cc45197, 0x9cc45197, 0x9cc45197, 0x9cc45197
.long 0x3988a32f, 0x3988a32f, 0x3988a32f, 0x3988a32f
.long 0x7311465e, 0x7311465e, 0x7311465e, 0x7311465e
.long 0xe6228cbc, 0xe6228cbc, 0xe6228cbc, 0xe6228cbc
.long 0xcc451979, 0xcc451979, 0xcc451979, 0xcc451979
.long 0x988a32f3, 0x988a32f3, 0x988a32f3, 0x988a32f3
.long 0x311465e7, 0x311465e7, 0x311465e7, 0x311465e7
.long 0x6228cbce, 0x6228cbce, 0x6228cbce, 0x6228cbce
.long 0xc451979c, 0xc451979c, 0xc451979c, 0xc451979c
.long 0x88a32f39, 0x88a32f39, 0x88a32f39, 0x88a32f39
.long 0x11465e73, 0x11465e73, 0x11465e73, 0x11465e73
.long 0x228cbce6, 0x228cbce6, 0x228cbce6, 0x228cbce6
.long 0x9d8a7a87, 0x9d8a7a87, 0x9d8a7a87, 0x9d8a7a87
.long 0x3b14f50f, 0x3b14f50f, 0x3b14f50f, 0x3b14f50f
.long 0x7629ea1e, 0x7629ea1e, 0x7629ea1e, 0x7629ea1e
.long 0xec53d43c, 0xec53d43c, 0xec53d43c, 0xec53d43c
.long 0xd8a7a879, 0xd8a7a879, 0xd8a7a879, 0xd8a7a879
.long 0xb14f50f3, 0xb14f50f3, 0xb14f50f3, 0xb14f50f3
.long 0x629ea1e7, 0x629ea1e7, 0x629ea1e7, 0x629ea1e7
.long 0xc53d43ce, 0xc53d43ce, 0xc53d43ce, 0xc53d43ce
.long 0x8a7a879d, 0x8a7a879d, 0x8a7a879d, 0x8a7a879d
.long 0x14f50f3b, 0x14f50f3b, 0x14f50f3b, 0x14f50f3b
.long 0x29ea1e76, 0x29ea1e76, 0x29ea1e76, 0x29ea1e76
.long 0x53d43cec, 0x53d43cec, 0x53d43cec, 0x53d43cec
.long 0xa7a879d8, 0xa7a879d8, 0xa7a879d8, 0xa7a879d8
.long 0x4f50f3b1, 0x4f50f3b1, 0x4f50f3b1, 0x4f50f3b1
.long 0x9ea1e762, 0x9ea1e762, 0x9ea1e762, 0x9ea1e762
.long 0x3d43cec5, 0x3d43cec5, 0x3d43cec5, 0x3d43cec5
.long 0x7a879d8a, 0x7a879d8a, 0x7a879d8a, 0x7a879d8a
.long 0xf50f3b14, 0xf50f3b14, 0xf50f3b14, 0xf50f3b14
.long 0xea1e7629, 0xea1e7629, 0xea1e7629, 0xea1e7629
.long 0xd43cec53, 0xd43cec53, 0xd43cec53, 0xd43cec53
.long 0xa879d8a7, 0xa879d8a7, 0xa879d8a7, 0xa879d8a7
.long 0x50f3b14f, 0x50f3b14f, 0x50f3b14f, 0x50f3b14f
.long 0xa1e7629e, 0xa1e7629e, 0xa1e7629e, 0xa1e7629e
.long 0x43cec53d, 0x43cec53d, 0x43cec53d, 0x43cec53d
.long 0x879d8a7a, 0x879d8a7a, 0x879d8a7a, 0x879d8a7a
.long 0xf3b14f5, 0xf3b14f5, 0xf3b14f5, 0xf3b14f5
.long 0x1e7629ea, 0x1e7629ea, 0x1e7629ea, 0x1e7629ea
.long 0x3cec53d4, 0x3cec53d4, 0x3cec53d4, 0x3cec53d4
.long 0x79d8a7a8, 0x79d8a7a8, 0x79d8a7a8, 0x79d8a7a8
.long 0xf3b14f50, 0xf3b14f50, 0xf3b14f50, 0xf3b14f50
.long 0xe7629ea1, 0xe7629ea1, 0xe7629ea1, 0xe7629ea1
.long 0xcec53d43, 0xcec53d43, 0xcec53d43, 0xcec53d43
.long 0x9d8a7a87, 0x9d8a7a87, 0x9d8a7a87, 0x9d8a7a87
.long 0x3b14f50f, 0x3b14f50f, 0x3b14f50f, 0x3b14f50f
.long 0x7629ea1e, 0x7629ea1e, 0x7629ea1e, 0x7629ea1e
.long 0xec53d43c, 0xec53d43c, 0xec53d43c, 0xec53d43c
.long 0xd8a7a879, 0xd8a7a879, 0xd8a7a879, 0xd8a7a879
.long 0xb14f50f3, 0xb14f50f3, 0xb14f50f3, 0xb14f50f3
.long 0x629ea1e7, 0x629ea1e7, 0x629ea1e7, 0x629ea1e7
.long 0xc53d43ce, 0xc53d43ce, 0xc53d43ce, 0xc53d43ce
.long 0x8a7a879d, 0x8a7a879d, 0x8a7a879d, 0x8a7a879d
.long 0x14f50f3b, 0x14f50f3b, 0x14f50f3b, 0x14f50f3b
.long 0x29ea1e76, 0x29ea1e76, 0x29ea1e76, 0x29ea1e76
.long 0x53d43cec, 0x53d43cec, 0x53d43cec, 0x53d43cec
.long 0xa7a879d8, 0xa7a879d8, 0xa7a879d8, 0xa7a879d8
.long 0x4f50f3b1, 0x4f50f3b1, 0x4f50f3b1, 0x4f50f3b1
.long 0x9ea1e762, 0x9ea1e762, 0x9ea1e762, 0x9ea1e762
.long 0x3d43cec5, 0x3d43cec5, 0x3d43cec5, 0x3d43cec5
