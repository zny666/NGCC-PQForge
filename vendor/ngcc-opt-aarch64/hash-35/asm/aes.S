/* Native AES round: AESE with zero, AESMC, then post-round XOR. */
#ifdef __APPLE__
#define FN _wish_aes_lanes
#else
#define FN wish_aes_lanes
#endif
.text
.p2align 4
.globl FN
FN:
    movi v7.16b, #0
1:
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    aese v0.16b, v7.16b
    aese v1.16b, v7.16b
    aese v2.16b, v7.16b
    aese v3.16b, v7.16b
    aesmc v0.16b, v0.16b
    aesmc v1.16b, v1.16b
    aesmc v2.16b, v2.16b
    aesmc v3.16b, v3.16b
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    add x0, x0, #64
    subs w1, w1, #4
    b.ne 1b
    ret
