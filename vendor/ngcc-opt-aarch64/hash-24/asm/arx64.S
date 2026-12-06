/* Generated fixed instruction schedule; materializer stays in external cache. */
#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text

.p2align 4
.globl SYM(pqf_qsh64)
SYM(pqf_qsh64):
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    movi v30.16b, #0
#endif
    cmp w1, #0
    b.le L_qsh64_final
L_qsh64_round:
    ldr d0, [x0, #0]
    ldr d4, [x0, #32]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #128]
    ldr d4, [x0, #160]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #256]
    ldr d4, [x0, #288]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #384]
    ldr d4, [x0, #416]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #0]
    umov x2, v0.d[1]
    str x2, [x0, #32]
    str d1, [x0, #128]
    umov x2, v1.d[1]
    str x2, [x0, #160]
    str d2, [x0, #256]
    umov x2, v2.d[1]
    str x2, [x0, #288]
    str d3, [x0, #384]
    umov x2, v3.d[1]
    str x2, [x0, #416]
    ldr d0, [x0, #64]
    ldr d4, [x0, #96]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #192]
    ldr d4, [x0, #224]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #320]
    ldr d4, [x0, #352]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #448]
    ldr d4, [x0, #480]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #64]
    umov x2, v0.d[1]
    str x2, [x0, #96]
    str d1, [x0, #192]
    umov x2, v1.d[1]
    str x2, [x0, #224]
    str d2, [x0, #320]
    umov x2, v2.d[1]
    str x2, [x0, #352]
    str d3, [x0, #448]
    umov x2, v3.d[1]
    str x2, [x0, #480]
    ldr d0, [x0, #8]
    ldr d4, [x0, #40]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #136]
    ldr d4, [x0, #168]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #264]
    ldr d4, [x0, #296]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #392]
    ldr d4, [x0, #424]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #8]
    umov x2, v0.d[1]
    str x2, [x0, #40]
    str d1, [x0, #136]
    umov x2, v1.d[1]
    str x2, [x0, #168]
    str d2, [x0, #264]
    umov x2, v2.d[1]
    str x2, [x0, #296]
    str d3, [x0, #392]
    umov x2, v3.d[1]
    str x2, [x0, #424]
    ldr d0, [x0, #72]
    ldr d4, [x0, #104]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #200]
    ldr d4, [x0, #232]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #328]
    ldr d4, [x0, #360]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #456]
    ldr d4, [x0, #488]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #72]
    umov x2, v0.d[1]
    str x2, [x0, #104]
    str d1, [x0, #200]
    umov x2, v1.d[1]
    str x2, [x0, #232]
    str d2, [x0, #328]
    umov x2, v2.d[1]
    str x2, [x0, #360]
    str d3, [x0, #456]
    umov x2, v3.d[1]
    str x2, [x0, #488]
    ldr d0, [x0, #16]
    ldr d4, [x0, #48]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #144]
    ldr d4, [x0, #176]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #272]
    ldr d4, [x0, #304]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #400]
    ldr d4, [x0, #432]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #16]
    umov x2, v0.d[1]
    str x2, [x0, #48]
    str d1, [x0, #144]
    umov x2, v1.d[1]
    str x2, [x0, #176]
    str d2, [x0, #272]
    umov x2, v2.d[1]
    str x2, [x0, #304]
    str d3, [x0, #400]
    umov x2, v3.d[1]
    str x2, [x0, #432]
    ldr d0, [x0, #80]
    ldr d4, [x0, #112]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #208]
    ldr d4, [x0, #240]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #336]
    ldr d4, [x0, #368]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #464]
    ldr d4, [x0, #496]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #80]
    umov x2, v0.d[1]
    str x2, [x0, #112]
    str d1, [x0, #208]
    umov x2, v1.d[1]
    str x2, [x0, #240]
    str d2, [x0, #336]
    umov x2, v2.d[1]
    str x2, [x0, #368]
    str d3, [x0, #464]
    umov x2, v3.d[1]
    str x2, [x0, #496]
    ldr d0, [x0, #24]
    ldr d4, [x0, #56]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #152]
    ldr d4, [x0, #184]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #280]
    ldr d4, [x0, #312]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #408]
    ldr d4, [x0, #440]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #24]
    umov x2, v0.d[1]
    str x2, [x0, #56]
    str d1, [x0, #152]
    umov x2, v1.d[1]
    str x2, [x0, #184]
    str d2, [x0, #280]
    umov x2, v2.d[1]
    str x2, [x0, #312]
    str d3, [x0, #408]
    umov x2, v3.d[1]
    str x2, [x0, #440]
    ldr d0, [x0, #88]
    ldr d4, [x0, #120]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #216]
    ldr d4, [x0, #248]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #344]
    ldr d4, [x0, #376]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #472]
    ldr d4, [x0, #504]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #88]
    umov x2, v0.d[1]
    str x2, [x0, #120]
    str d1, [x0, #216]
    umov x2, v1.d[1]
    str x2, [x0, #248]
    str d2, [x0, #344]
    umov x2, v2.d[1]
    str x2, [x0, #376]
    str d3, [x0, #472]
    umov x2, v3.d[1]
    str x2, [x0, #504]
    ldr d0, [x0, #0]
    ldr d4, [x0, #32]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #136]
    ldr d4, [x0, #168]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #272]
    ldr d4, [x0, #304]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #408]
    ldr d4, [x0, #440]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #0]
    umov x2, v0.d[1]
    str x2, [x0, #32]
    str d1, [x0, #136]
    umov x2, v1.d[1]
    str x2, [x0, #168]
    str d2, [x0, #272]
    umov x2, v2.d[1]
    str x2, [x0, #304]
    str d3, [x0, #408]
    umov x2, v3.d[1]
    str x2, [x0, #440]
    ldr d0, [x0, #64]
    ldr d4, [x0, #96]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #200]
    ldr d4, [x0, #232]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #336]
    ldr d4, [x0, #368]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #472]
    ldr d4, [x0, #504]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #64]
    umov x2, v0.d[1]
    str x2, [x0, #96]
    str d1, [x0, #200]
    umov x2, v1.d[1]
    str x2, [x0, #232]
    str d2, [x0, #336]
    umov x2, v2.d[1]
    str x2, [x0, #368]
    str d3, [x0, #472]
    umov x2, v3.d[1]
    str x2, [x0, #504]
    ldr d0, [x0, #8]
    ldr d4, [x0, #40]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #144]
    ldr d4, [x0, #176]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #280]
    ldr d4, [x0, #312]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #384]
    ldr d4, [x0, #416]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #8]
    umov x2, v0.d[1]
    str x2, [x0, #40]
    str d1, [x0, #144]
    umov x2, v1.d[1]
    str x2, [x0, #176]
    str d2, [x0, #280]
    umov x2, v2.d[1]
    str x2, [x0, #312]
    str d3, [x0, #384]
    umov x2, v3.d[1]
    str x2, [x0, #416]
    ldr d0, [x0, #72]
    ldr d4, [x0, #104]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #208]
    ldr d4, [x0, #240]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #344]
    ldr d4, [x0, #376]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #448]
    ldr d4, [x0, #480]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #72]
    umov x2, v0.d[1]
    str x2, [x0, #104]
    str d1, [x0, #208]
    umov x2, v1.d[1]
    str x2, [x0, #240]
    str d2, [x0, #344]
    umov x2, v2.d[1]
    str x2, [x0, #376]
    str d3, [x0, #448]
    umov x2, v3.d[1]
    str x2, [x0, #480]
    ldr d0, [x0, #16]
    ldr d4, [x0, #48]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #152]
    ldr d4, [x0, #184]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #256]
    ldr d4, [x0, #288]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #392]
    ldr d4, [x0, #424]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #16]
    umov x2, v0.d[1]
    str x2, [x0, #48]
    str d1, [x0, #152]
    umov x2, v1.d[1]
    str x2, [x0, #184]
    str d2, [x0, #256]
    umov x2, v2.d[1]
    str x2, [x0, #288]
    str d3, [x0, #392]
    umov x2, v3.d[1]
    str x2, [x0, #424]
    ldr d0, [x0, #80]
    ldr d4, [x0, #112]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #216]
    ldr d4, [x0, #248]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #320]
    ldr d4, [x0, #352]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #456]
    ldr d4, [x0, #488]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #80]
    umov x2, v0.d[1]
    str x2, [x0, #112]
    str d1, [x0, #216]
    umov x2, v1.d[1]
    str x2, [x0, #248]
    str d2, [x0, #320]
    umov x2, v2.d[1]
    str x2, [x0, #352]
    str d3, [x0, #456]
    umov x2, v3.d[1]
    str x2, [x0, #488]
    ldr d0, [x0, #24]
    ldr d4, [x0, #56]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #128]
    ldr d4, [x0, #160]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #264]
    ldr d4, [x0, #296]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #400]
    ldr d4, [x0, #432]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #24]
    umov x2, v0.d[1]
    str x2, [x0, #56]
    str d1, [x0, #128]
    umov x2, v1.d[1]
    str x2, [x0, #160]
    str d2, [x0, #264]
    umov x2, v2.d[1]
    str x2, [x0, #296]
    str d3, [x0, #400]
    umov x2, v3.d[1]
    str x2, [x0, #432]
    ldr d0, [x0, #88]
    ldr d4, [x0, #120]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #192]
    ldr d4, [x0, #224]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #328]
    ldr d4, [x0, #360]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #464]
    ldr d4, [x0, #496]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #88]
    umov x2, v0.d[1]
    str x2, [x0, #120]
    str d1, [x0, #192]
    umov x2, v1.d[1]
    str x2, [x0, #224]
    str d2, [x0, #328]
    umov x2, v2.d[1]
    str x2, [x0, #360]
    str d3, [x0, #464]
    umov x2, v3.d[1]
    str x2, [x0, #496]
    ldr d0, [x0, #0]
    ldr d4, [x0, #32]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #40]
    ldr d4, [x0, #72]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #80]
    ldr d4, [x0, #112]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #120]
    ldr d4, [x0, #24]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #0]
    umov x2, v0.d[1]
    str x2, [x0, #32]
    str d1, [x0, #40]
    umov x2, v1.d[1]
    str x2, [x0, #72]
    str d2, [x0, #80]
    umov x2, v2.d[1]
    str x2, [x0, #112]
    str d3, [x0, #120]
    umov x2, v3.d[1]
    str x2, [x0, #24]
    ldr d0, [x0, #64]
    ldr d4, [x0, #96]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #104]
    ldr d4, [x0, #8]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #16]
    ldr d4, [x0, #48]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #56]
    ldr d4, [x0, #88]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #64]
    umov x2, v0.d[1]
    str x2, [x0, #96]
    str d1, [x0, #104]
    umov x2, v1.d[1]
    str x2, [x0, #8]
    str d2, [x0, #16]
    umov x2, v2.d[1]
    str x2, [x0, #48]
    str d3, [x0, #56]
    umov x2, v3.d[1]
    str x2, [x0, #88]
    ldr d0, [x0, #128]
    ldr d4, [x0, #160]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #168]
    ldr d4, [x0, #200]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #208]
    ldr d4, [x0, #240]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #248]
    ldr d4, [x0, #152]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #128]
    umov x2, v0.d[1]
    str x2, [x0, #160]
    str d1, [x0, #168]
    umov x2, v1.d[1]
    str x2, [x0, #200]
    str d2, [x0, #208]
    umov x2, v2.d[1]
    str x2, [x0, #240]
    str d3, [x0, #248]
    umov x2, v3.d[1]
    str x2, [x0, #152]
    ldr d0, [x0, #192]
    ldr d4, [x0, #224]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #232]
    ldr d4, [x0, #136]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #144]
    ldr d4, [x0, #176]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #184]
    ldr d4, [x0, #216]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #192]
    umov x2, v0.d[1]
    str x2, [x0, #224]
    str d1, [x0, #232]
    umov x2, v1.d[1]
    str x2, [x0, #136]
    str d2, [x0, #144]
    umov x2, v2.d[1]
    str x2, [x0, #176]
    str d3, [x0, #184]
    umov x2, v3.d[1]
    str x2, [x0, #216]
    ldr d0, [x0, #256]
    ldr d4, [x0, #288]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #296]
    ldr d4, [x0, #328]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #336]
    ldr d4, [x0, #368]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #376]
    ldr d4, [x0, #280]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #256]
    umov x2, v0.d[1]
    str x2, [x0, #288]
    str d1, [x0, #296]
    umov x2, v1.d[1]
    str x2, [x0, #328]
    str d2, [x0, #336]
    umov x2, v2.d[1]
    str x2, [x0, #368]
    str d3, [x0, #376]
    umov x2, v3.d[1]
    str x2, [x0, #280]
    ldr d0, [x0, #320]
    ldr d4, [x0, #352]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #360]
    ldr d4, [x0, #264]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #272]
    ldr d4, [x0, #304]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #312]
    ldr d4, [x0, #344]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #320]
    umov x2, v0.d[1]
    str x2, [x0, #352]
    str d1, [x0, #360]
    umov x2, v1.d[1]
    str x2, [x0, #264]
    str d2, [x0, #272]
    umov x2, v2.d[1]
    str x2, [x0, #304]
    str d3, [x0, #312]
    umov x2, v3.d[1]
    str x2, [x0, #344]
    ldr d0, [x0, #384]
    ldr d4, [x0, #416]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #424]
    ldr d4, [x0, #456]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #464]
    ldr d4, [x0, #496]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #504]
    ldr d4, [x0, #408]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #384]
    umov x2, v0.d[1]
    str x2, [x0, #416]
    str d1, [x0, #424]
    umov x2, v1.d[1]
    str x2, [x0, #456]
    str d2, [x0, #464]
    umov x2, v2.d[1]
    str x2, [x0, #496]
    str d3, [x0, #504]
    umov x2, v3.d[1]
    str x2, [x0, #408]
    ldr d0, [x0, #448]
    ldr d4, [x0, #480]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #488]
    ldr d4, [x0, #392]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #400]
    ldr d4, [x0, #432]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #440]
    ldr d4, [x0, #472]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #448]
    umov x2, v0.d[1]
    str x2, [x0, #480]
    str d1, [x0, #488]
    umov x2, v1.d[1]
    str x2, [x0, #392]
    str d2, [x0, #400]
    umov x2, v2.d[1]
    str x2, [x0, #432]
    str d3, [x0, #440]
    umov x2, v3.d[1]
    str x2, [x0, #472]
    subs w1, w1, #1
    b.ne L_qsh64_round
L_qsh64_final:
    ldr d0, [x0, #0]
    ldr d4, [x0, #32]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #128]
    ldr d4, [x0, #160]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #256]
    ldr d4, [x0, #288]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #384]
    ldr d4, [x0, #416]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #0]
    umov x2, v0.d[1]
    str x2, [x0, #32]
    str d1, [x0, #128]
    umov x2, v1.d[1]
    str x2, [x0, #160]
    str d2, [x0, #256]
    umov x2, v2.d[1]
    str x2, [x0, #288]
    str d3, [x0, #384]
    umov x2, v3.d[1]
    str x2, [x0, #416]
    ldr d0, [x0, #64]
    ldr d4, [x0, #96]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #192]
    ldr d4, [x0, #224]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #320]
    ldr d4, [x0, #352]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #448]
    ldr d4, [x0, #480]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #64]
    umov x2, v0.d[1]
    str x2, [x0, #96]
    str d1, [x0, #192]
    umov x2, v1.d[1]
    str x2, [x0, #224]
    str d2, [x0, #320]
    umov x2, v2.d[1]
    str x2, [x0, #352]
    str d3, [x0, #448]
    umov x2, v3.d[1]
    str x2, [x0, #480]
    ldr d0, [x0, #8]
    ldr d4, [x0, #40]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #136]
    ldr d4, [x0, #168]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #264]
    ldr d4, [x0, #296]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #392]
    ldr d4, [x0, #424]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #8]
    umov x2, v0.d[1]
    str x2, [x0, #40]
    str d1, [x0, #136]
    umov x2, v1.d[1]
    str x2, [x0, #168]
    str d2, [x0, #264]
    umov x2, v2.d[1]
    str x2, [x0, #296]
    str d3, [x0, #392]
    umov x2, v3.d[1]
    str x2, [x0, #424]
    ldr d0, [x0, #72]
    ldr d4, [x0, #104]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #200]
    ldr d4, [x0, #232]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #328]
    ldr d4, [x0, #360]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #456]
    ldr d4, [x0, #488]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #72]
    umov x2, v0.d[1]
    str x2, [x0, #104]
    str d1, [x0, #200]
    umov x2, v1.d[1]
    str x2, [x0, #232]
    str d2, [x0, #328]
    umov x2, v2.d[1]
    str x2, [x0, #360]
    str d3, [x0, #456]
    umov x2, v3.d[1]
    str x2, [x0, #488]
    ldr d0, [x0, #16]
    ldr d4, [x0, #48]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #144]
    ldr d4, [x0, #176]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #272]
    ldr d4, [x0, #304]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #400]
    ldr d4, [x0, #432]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #16]
    umov x2, v0.d[1]
    str x2, [x0, #48]
    str d1, [x0, #144]
    umov x2, v1.d[1]
    str x2, [x0, #176]
    str d2, [x0, #272]
    umov x2, v2.d[1]
    str x2, [x0, #304]
    str d3, [x0, #400]
    umov x2, v3.d[1]
    str x2, [x0, #432]
    ldr d0, [x0, #80]
    ldr d4, [x0, #112]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #208]
    ldr d4, [x0, #240]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #336]
    ldr d4, [x0, #368]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #464]
    ldr d4, [x0, #496]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #80]
    umov x2, v0.d[1]
    str x2, [x0, #112]
    str d1, [x0, #208]
    umov x2, v1.d[1]
    str x2, [x0, #240]
    str d2, [x0, #336]
    umov x2, v2.d[1]
    str x2, [x0, #368]
    str d3, [x0, #464]
    umov x2, v3.d[1]
    str x2, [x0, #496]
    ldr d0, [x0, #24]
    ldr d4, [x0, #56]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #152]
    ldr d4, [x0, #184]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #280]
    ldr d4, [x0, #312]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #408]
    ldr d4, [x0, #440]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #24]
    umov x2, v0.d[1]
    str x2, [x0, #56]
    str d1, [x0, #152]
    umov x2, v1.d[1]
    str x2, [x0, #184]
    str d2, [x0, #280]
    umov x2, v2.d[1]
    str x2, [x0, #312]
    str d3, [x0, #408]
    umov x2, v3.d[1]
    str x2, [x0, #440]
    ldr d0, [x0, #88]
    ldr d4, [x0, #120]
    ins v0.d[1], v4.d[0]
    ldr d1, [x0, #216]
    ldr d4, [x0, #248]
    ins v1.d[1], v4.d[0]
    ldr d2, [x0, #344]
    ldr d4, [x0, #376]
    ins v2.d[1], v4.d[0]
    ldr d3, [x0, #472]
    ldr d4, [x0, #504]
    ins v3.d[1], v4.d[0]
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v1.2d, v30.2d, #63
#else
    shl v4.2d, v1.2d, #1
    sri v4.2d, v1.2d, #63
#endif
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #32
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #32
    sri v4.2d, v3.2d, #32
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #33
#else
    shl v4.2d, v3.2d, #31
    sri v4.2d, v3.2d, #33
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #36
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #28
    sri v4.2d, v1.2d, #36
    mov v1.16b, v4.16b
#endif
    mov v4.16b, v1.16b
    add v0.2d, v0.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v3.2d, v3.2d, v0.2d, #48
#else
    eor v3.16b, v3.16b, v0.16b
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
    mov v3.16b, v4.16b
#endif
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v4.2d, v3.2d, v30.2d, #48
#else
    shl v4.2d, v3.2d, #16
    sri v4.2d, v3.2d, #48
#endif
    add v2.2d, v2.2d, v4.2d
#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)
    xar v1.2d, v1.2d, v2.2d, #49
#else
    eor v1.16b, v1.16b, v2.16b
    shl v4.2d, v1.2d, #15
    sri v4.2d, v1.2d, #49
    mov v1.16b, v4.16b
#endif
    str d0, [x0, #88]
    umov x2, v0.d[1]
    str x2, [x0, #120]
    str d1, [x0, #216]
    umov x2, v1.d[1]
    str x2, [x0, #248]
    str d2, [x0, #344]
    umov x2, v2.d[1]
    str x2, [x0, #376]
    str d3, [x0, #472]
    umov x2, v3.d[1]
    str x2, [x0, #504]
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
