/* Generated fixed instruction schedule; materializer stays in external cache. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text

.p2align 4
.globl SYM(pqf_qsh32)
SYM(pqf_qsh32):
    cmp w1, #0
    b.le L_qsh32_final
L_qsh32_round:
    ldr s0, [x0, #0]
    ldr s4, [x0, #16]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #64]
    ldr s4, [x0, #80]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #128]
    ldr s4, [x0, #144]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #192]
    ldr s4, [x0, #208]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #0]
    umov w2, v0.s[1]
    str w2, [x0, #16]
    str s1, [x0, #64]
    umov w2, v1.s[1]
    str w2, [x0, #80]
    str s2, [x0, #128]
    umov w2, v2.s[1]
    str w2, [x0, #144]
    str s3, [x0, #192]
    umov w2, v3.s[1]
    str w2, [x0, #208]
    ldr s0, [x0, #32]
    ldr s4, [x0, #48]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #96]
    ldr s4, [x0, #112]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #160]
    ldr s4, [x0, #176]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #224]
    ldr s4, [x0, #240]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #32]
    umov w2, v0.s[1]
    str w2, [x0, #48]
    str s1, [x0, #96]
    umov w2, v1.s[1]
    str w2, [x0, #112]
    str s2, [x0, #160]
    umov w2, v2.s[1]
    str w2, [x0, #176]
    str s3, [x0, #224]
    umov w2, v3.s[1]
    str w2, [x0, #240]
    ldr s0, [x0, #4]
    ldr s4, [x0, #20]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #68]
    ldr s4, [x0, #84]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #132]
    ldr s4, [x0, #148]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #196]
    ldr s4, [x0, #212]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #4]
    umov w2, v0.s[1]
    str w2, [x0, #20]
    str s1, [x0, #68]
    umov w2, v1.s[1]
    str w2, [x0, #84]
    str s2, [x0, #132]
    umov w2, v2.s[1]
    str w2, [x0, #148]
    str s3, [x0, #196]
    umov w2, v3.s[1]
    str w2, [x0, #212]
    ldr s0, [x0, #36]
    ldr s4, [x0, #52]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #100]
    ldr s4, [x0, #116]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #164]
    ldr s4, [x0, #180]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #228]
    ldr s4, [x0, #244]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #36]
    umov w2, v0.s[1]
    str w2, [x0, #52]
    str s1, [x0, #100]
    umov w2, v1.s[1]
    str w2, [x0, #116]
    str s2, [x0, #164]
    umov w2, v2.s[1]
    str w2, [x0, #180]
    str s3, [x0, #228]
    umov w2, v3.s[1]
    str w2, [x0, #244]
    ldr s0, [x0, #8]
    ldr s4, [x0, #24]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #72]
    ldr s4, [x0, #88]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #136]
    ldr s4, [x0, #152]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #200]
    ldr s4, [x0, #216]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #8]
    umov w2, v0.s[1]
    str w2, [x0, #24]
    str s1, [x0, #72]
    umov w2, v1.s[1]
    str w2, [x0, #88]
    str s2, [x0, #136]
    umov w2, v2.s[1]
    str w2, [x0, #152]
    str s3, [x0, #200]
    umov w2, v3.s[1]
    str w2, [x0, #216]
    ldr s0, [x0, #40]
    ldr s4, [x0, #56]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #104]
    ldr s4, [x0, #120]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #168]
    ldr s4, [x0, #184]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #232]
    ldr s4, [x0, #248]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #40]
    umov w2, v0.s[1]
    str w2, [x0, #56]
    str s1, [x0, #104]
    umov w2, v1.s[1]
    str w2, [x0, #120]
    str s2, [x0, #168]
    umov w2, v2.s[1]
    str w2, [x0, #184]
    str s3, [x0, #232]
    umov w2, v3.s[1]
    str w2, [x0, #248]
    ldr s0, [x0, #12]
    ldr s4, [x0, #28]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #76]
    ldr s4, [x0, #92]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #140]
    ldr s4, [x0, #156]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #204]
    ldr s4, [x0, #220]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #12]
    umov w2, v0.s[1]
    str w2, [x0, #28]
    str s1, [x0, #76]
    umov w2, v1.s[1]
    str w2, [x0, #92]
    str s2, [x0, #140]
    umov w2, v2.s[1]
    str w2, [x0, #156]
    str s3, [x0, #204]
    umov w2, v3.s[1]
    str w2, [x0, #220]
    ldr s0, [x0, #44]
    ldr s4, [x0, #60]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #108]
    ldr s4, [x0, #124]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #172]
    ldr s4, [x0, #188]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #236]
    ldr s4, [x0, #252]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #44]
    umov w2, v0.s[1]
    str w2, [x0, #60]
    str s1, [x0, #108]
    umov w2, v1.s[1]
    str w2, [x0, #124]
    str s2, [x0, #172]
    umov w2, v2.s[1]
    str w2, [x0, #188]
    str s3, [x0, #236]
    umov w2, v3.s[1]
    str w2, [x0, #252]
    ldr s0, [x0, #0]
    ldr s4, [x0, #16]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #68]
    ldr s4, [x0, #84]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #136]
    ldr s4, [x0, #152]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #204]
    ldr s4, [x0, #220]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #0]
    umov w2, v0.s[1]
    str w2, [x0, #16]
    str s1, [x0, #68]
    umov w2, v1.s[1]
    str w2, [x0, #84]
    str s2, [x0, #136]
    umov w2, v2.s[1]
    str w2, [x0, #152]
    str s3, [x0, #204]
    umov w2, v3.s[1]
    str w2, [x0, #220]
    ldr s0, [x0, #32]
    ldr s4, [x0, #48]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #100]
    ldr s4, [x0, #116]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #168]
    ldr s4, [x0, #184]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #236]
    ldr s4, [x0, #252]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #32]
    umov w2, v0.s[1]
    str w2, [x0, #48]
    str s1, [x0, #100]
    umov w2, v1.s[1]
    str w2, [x0, #116]
    str s2, [x0, #168]
    umov w2, v2.s[1]
    str w2, [x0, #184]
    str s3, [x0, #236]
    umov w2, v3.s[1]
    str w2, [x0, #252]
    ldr s0, [x0, #4]
    ldr s4, [x0, #20]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #72]
    ldr s4, [x0, #88]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #140]
    ldr s4, [x0, #156]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #192]
    ldr s4, [x0, #208]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #4]
    umov w2, v0.s[1]
    str w2, [x0, #20]
    str s1, [x0, #72]
    umov w2, v1.s[1]
    str w2, [x0, #88]
    str s2, [x0, #140]
    umov w2, v2.s[1]
    str w2, [x0, #156]
    str s3, [x0, #192]
    umov w2, v3.s[1]
    str w2, [x0, #208]
    ldr s0, [x0, #36]
    ldr s4, [x0, #52]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #104]
    ldr s4, [x0, #120]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #172]
    ldr s4, [x0, #188]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #224]
    ldr s4, [x0, #240]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #36]
    umov w2, v0.s[1]
    str w2, [x0, #52]
    str s1, [x0, #104]
    umov w2, v1.s[1]
    str w2, [x0, #120]
    str s2, [x0, #172]
    umov w2, v2.s[1]
    str w2, [x0, #188]
    str s3, [x0, #224]
    umov w2, v3.s[1]
    str w2, [x0, #240]
    ldr s0, [x0, #8]
    ldr s4, [x0, #24]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #76]
    ldr s4, [x0, #92]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #128]
    ldr s4, [x0, #144]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #196]
    ldr s4, [x0, #212]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #8]
    umov w2, v0.s[1]
    str w2, [x0, #24]
    str s1, [x0, #76]
    umov w2, v1.s[1]
    str w2, [x0, #92]
    str s2, [x0, #128]
    umov w2, v2.s[1]
    str w2, [x0, #144]
    str s3, [x0, #196]
    umov w2, v3.s[1]
    str w2, [x0, #212]
    ldr s0, [x0, #40]
    ldr s4, [x0, #56]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #108]
    ldr s4, [x0, #124]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #160]
    ldr s4, [x0, #176]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #228]
    ldr s4, [x0, #244]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #40]
    umov w2, v0.s[1]
    str w2, [x0, #56]
    str s1, [x0, #108]
    umov w2, v1.s[1]
    str w2, [x0, #124]
    str s2, [x0, #160]
    umov w2, v2.s[1]
    str w2, [x0, #176]
    str s3, [x0, #228]
    umov w2, v3.s[1]
    str w2, [x0, #244]
    ldr s0, [x0, #12]
    ldr s4, [x0, #28]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #64]
    ldr s4, [x0, #80]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #132]
    ldr s4, [x0, #148]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #200]
    ldr s4, [x0, #216]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #12]
    umov w2, v0.s[1]
    str w2, [x0, #28]
    str s1, [x0, #64]
    umov w2, v1.s[1]
    str w2, [x0, #80]
    str s2, [x0, #132]
    umov w2, v2.s[1]
    str w2, [x0, #148]
    str s3, [x0, #200]
    umov w2, v3.s[1]
    str w2, [x0, #216]
    ldr s0, [x0, #44]
    ldr s4, [x0, #60]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #96]
    ldr s4, [x0, #112]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #164]
    ldr s4, [x0, #180]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #232]
    ldr s4, [x0, #248]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #44]
    umov w2, v0.s[1]
    str w2, [x0, #60]
    str s1, [x0, #96]
    umov w2, v1.s[1]
    str w2, [x0, #112]
    str s2, [x0, #164]
    umov w2, v2.s[1]
    str w2, [x0, #180]
    str s3, [x0, #232]
    umov w2, v3.s[1]
    str w2, [x0, #248]
    ldr s0, [x0, #0]
    ldr s4, [x0, #16]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #20]
    ldr s4, [x0, #36]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #40]
    ldr s4, [x0, #56]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #60]
    ldr s4, [x0, #12]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #0]
    umov w2, v0.s[1]
    str w2, [x0, #16]
    str s1, [x0, #20]
    umov w2, v1.s[1]
    str w2, [x0, #36]
    str s2, [x0, #40]
    umov w2, v2.s[1]
    str w2, [x0, #56]
    str s3, [x0, #60]
    umov w2, v3.s[1]
    str w2, [x0, #12]
    ldr s0, [x0, #32]
    ldr s4, [x0, #48]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #52]
    ldr s4, [x0, #4]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #8]
    ldr s4, [x0, #24]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #28]
    ldr s4, [x0, #44]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #32]
    umov w2, v0.s[1]
    str w2, [x0, #48]
    str s1, [x0, #52]
    umov w2, v1.s[1]
    str w2, [x0, #4]
    str s2, [x0, #8]
    umov w2, v2.s[1]
    str w2, [x0, #24]
    str s3, [x0, #28]
    umov w2, v3.s[1]
    str w2, [x0, #44]
    ldr s0, [x0, #64]
    ldr s4, [x0, #80]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #84]
    ldr s4, [x0, #100]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #104]
    ldr s4, [x0, #120]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #124]
    ldr s4, [x0, #76]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #64]
    umov w2, v0.s[1]
    str w2, [x0, #80]
    str s1, [x0, #84]
    umov w2, v1.s[1]
    str w2, [x0, #100]
    str s2, [x0, #104]
    umov w2, v2.s[1]
    str w2, [x0, #120]
    str s3, [x0, #124]
    umov w2, v3.s[1]
    str w2, [x0, #76]
    ldr s0, [x0, #96]
    ldr s4, [x0, #112]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #116]
    ldr s4, [x0, #68]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #72]
    ldr s4, [x0, #88]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #92]
    ldr s4, [x0, #108]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #96]
    umov w2, v0.s[1]
    str w2, [x0, #112]
    str s1, [x0, #116]
    umov w2, v1.s[1]
    str w2, [x0, #68]
    str s2, [x0, #72]
    umov w2, v2.s[1]
    str w2, [x0, #88]
    str s3, [x0, #92]
    umov w2, v3.s[1]
    str w2, [x0, #108]
    ldr s0, [x0, #128]
    ldr s4, [x0, #144]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #148]
    ldr s4, [x0, #164]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #168]
    ldr s4, [x0, #184]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #188]
    ldr s4, [x0, #140]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #128]
    umov w2, v0.s[1]
    str w2, [x0, #144]
    str s1, [x0, #148]
    umov w2, v1.s[1]
    str w2, [x0, #164]
    str s2, [x0, #168]
    umov w2, v2.s[1]
    str w2, [x0, #184]
    str s3, [x0, #188]
    umov w2, v3.s[1]
    str w2, [x0, #140]
    ldr s0, [x0, #160]
    ldr s4, [x0, #176]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #180]
    ldr s4, [x0, #132]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #136]
    ldr s4, [x0, #152]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #156]
    ldr s4, [x0, #172]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #160]
    umov w2, v0.s[1]
    str w2, [x0, #176]
    str s1, [x0, #180]
    umov w2, v1.s[1]
    str w2, [x0, #132]
    str s2, [x0, #136]
    umov w2, v2.s[1]
    str w2, [x0, #152]
    str s3, [x0, #156]
    umov w2, v3.s[1]
    str w2, [x0, #172]
    ldr s0, [x0, #192]
    ldr s4, [x0, #208]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #212]
    ldr s4, [x0, #228]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #232]
    ldr s4, [x0, #248]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #252]
    ldr s4, [x0, #204]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #192]
    umov w2, v0.s[1]
    str w2, [x0, #208]
    str s1, [x0, #212]
    umov w2, v1.s[1]
    str w2, [x0, #228]
    str s2, [x0, #232]
    umov w2, v2.s[1]
    str w2, [x0, #248]
    str s3, [x0, #252]
    umov w2, v3.s[1]
    str w2, [x0, #204]
    ldr s0, [x0, #224]
    ldr s4, [x0, #240]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #244]
    ldr s4, [x0, #196]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #200]
    ldr s4, [x0, #216]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #220]
    ldr s4, [x0, #236]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #224]
    umov w2, v0.s[1]
    str w2, [x0, #240]
    str s1, [x0, #244]
    umov w2, v1.s[1]
    str w2, [x0, #196]
    str s2, [x0, #200]
    umov w2, v2.s[1]
    str w2, [x0, #216]
    str s3, [x0, #220]
    umov w2, v3.s[1]
    str w2, [x0, #236]
    subs w1, w1, #1
    b.ne L_qsh32_round
L_qsh32_final:
    ldr s0, [x0, #0]
    ldr s4, [x0, #16]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #64]
    ldr s4, [x0, #80]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #128]
    ldr s4, [x0, #144]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #192]
    ldr s4, [x0, #208]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #0]
    umov w2, v0.s[1]
    str w2, [x0, #16]
    str s1, [x0, #64]
    umov w2, v1.s[1]
    str w2, [x0, #80]
    str s2, [x0, #128]
    umov w2, v2.s[1]
    str w2, [x0, #144]
    str s3, [x0, #192]
    umov w2, v3.s[1]
    str w2, [x0, #208]
    ldr s0, [x0, #32]
    ldr s4, [x0, #48]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #96]
    ldr s4, [x0, #112]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #160]
    ldr s4, [x0, #176]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #224]
    ldr s4, [x0, #240]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #32]
    umov w2, v0.s[1]
    str w2, [x0, #48]
    str s1, [x0, #96]
    umov w2, v1.s[1]
    str w2, [x0, #112]
    str s2, [x0, #160]
    umov w2, v2.s[1]
    str w2, [x0, #176]
    str s3, [x0, #224]
    umov w2, v3.s[1]
    str w2, [x0, #240]
    ldr s0, [x0, #4]
    ldr s4, [x0, #20]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #68]
    ldr s4, [x0, #84]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #132]
    ldr s4, [x0, #148]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #196]
    ldr s4, [x0, #212]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #4]
    umov w2, v0.s[1]
    str w2, [x0, #20]
    str s1, [x0, #68]
    umov w2, v1.s[1]
    str w2, [x0, #84]
    str s2, [x0, #132]
    umov w2, v2.s[1]
    str w2, [x0, #148]
    str s3, [x0, #196]
    umov w2, v3.s[1]
    str w2, [x0, #212]
    ldr s0, [x0, #36]
    ldr s4, [x0, #52]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #100]
    ldr s4, [x0, #116]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #164]
    ldr s4, [x0, #180]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #228]
    ldr s4, [x0, #244]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #36]
    umov w2, v0.s[1]
    str w2, [x0, #52]
    str s1, [x0, #100]
    umov w2, v1.s[1]
    str w2, [x0, #116]
    str s2, [x0, #164]
    umov w2, v2.s[1]
    str w2, [x0, #180]
    str s3, [x0, #228]
    umov w2, v3.s[1]
    str w2, [x0, #244]
    ldr s0, [x0, #8]
    ldr s4, [x0, #24]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #72]
    ldr s4, [x0, #88]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #136]
    ldr s4, [x0, #152]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #200]
    ldr s4, [x0, #216]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #8]
    umov w2, v0.s[1]
    str w2, [x0, #24]
    str s1, [x0, #72]
    umov w2, v1.s[1]
    str w2, [x0, #88]
    str s2, [x0, #136]
    umov w2, v2.s[1]
    str w2, [x0, #152]
    str s3, [x0, #200]
    umov w2, v3.s[1]
    str w2, [x0, #216]
    ldr s0, [x0, #40]
    ldr s4, [x0, #56]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #104]
    ldr s4, [x0, #120]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #168]
    ldr s4, [x0, #184]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #232]
    ldr s4, [x0, #248]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #40]
    umov w2, v0.s[1]
    str w2, [x0, #56]
    str s1, [x0, #104]
    umov w2, v1.s[1]
    str w2, [x0, #120]
    str s2, [x0, #168]
    umov w2, v2.s[1]
    str w2, [x0, #184]
    str s3, [x0, #232]
    umov w2, v3.s[1]
    str w2, [x0, #248]
    ldr s0, [x0, #12]
    ldr s4, [x0, #28]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #76]
    ldr s4, [x0, #92]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #140]
    ldr s4, [x0, #156]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #204]
    ldr s4, [x0, #220]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #12]
    umov w2, v0.s[1]
    str w2, [x0, #28]
    str s1, [x0, #76]
    umov w2, v1.s[1]
    str w2, [x0, #92]
    str s2, [x0, #140]
    umov w2, v2.s[1]
    str w2, [x0, #156]
    str s3, [x0, #204]
    umov w2, v3.s[1]
    str w2, [x0, #220]
    ldr s0, [x0, #44]
    ldr s4, [x0, #60]
    ins v0.s[1], v4.s[0]
    ldr s1, [x0, #108]
    ldr s4, [x0, #124]
    ins v1.s[1], v4.s[0]
    ldr s2, [x0, #172]
    ldr s4, [x0, #188]
    ins v2.s[1], v4.s[0]
    ldr s3, [x0, #236]
    ldr s4, [x0, #252]
    ins v3.s[1], v4.s[0]
    shl v4.2s, v1.2s, #1
    sri v4.2s, v1.2s, #31
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #16
    sri v4.2s, v3.2s, #16
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #15
    sri v4.2s, v3.2s, #17
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #12
    sri v4.2s, v1.2s, #20
    mov v1.16b, v4.16b
    mov v4.16b, v1.16b
    add v0.2s, v0.2s, v4.2s
    eor v3.16b, v3.16b, v0.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    mov v3.16b, v4.16b
    shl v4.2s, v3.2s, #8
    sri v4.2s, v3.2s, #24
    add v2.2s, v2.2s, v4.2s
    eor v1.16b, v1.16b, v2.16b
    shl v4.2s, v1.2s, #7
    sri v4.2s, v1.2s, #25
    mov v1.16b, v4.16b
    str s0, [x0, #44]
    umov w2, v0.s[1]
    str w2, [x0, #60]
    str s1, [x0, #108]
    umov w2, v1.s[1]
    str w2, [x0, #124]
    str s2, [x0, #172]
    umov w2, v2.s[1]
    str w2, [x0, #188]
    str s3, [x0, #236]
    umov w2, v3.s[1]
    str w2, [x0, #252]
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
