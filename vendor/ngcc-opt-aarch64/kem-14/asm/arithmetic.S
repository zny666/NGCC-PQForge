/* Source-only DTRU kernels. No saturation, rounded reduction or table changes.
 * Leaf AAPCS64 routines use only caller-saved GPRs and SIMD registers.
 */
#ifdef __APPLE__
#define PQF_SYMBOL(x) _##x
#else
#define PQF_SYMBOL(x) x
#endif
.text
.p2align 4

/* v16=q, v17=qinv; each input/output is eight signed halfwords. */
.macro mont16 out, a, b
    smull v24.4s, \a\().4h, \b\().4h
    smull2 v25.4s, \a\().8h, \b\().8h
    mul v26.8h, \a\().8h, \b\().8h
    mul v26.8h, v26.8h, v17.8h
    smlsl v24.4s, v26.4h, v16.4h
    smlsl2 v25.4s, v26.8h, v16.8h
    shrn \out\().4h, v24.4s, #16
    shrn2 \out\().8h, v25.4s, #16
.endm

/* Input already narrowed; v18=V, v19=-shift. Floor, not rounding. */
.macro barrett16 out, a
    smull v24.4s, \a\().4h, v18.4h
    smull2 v25.4s, \a\().8h, v18.8h
    sshl v24.4s, v24.4s, v19.4s
    sshl v25.4s, v25.4s, v19.4s
    xtn v26.4h, v24.4s
    xtn2 v26.8h, v25.4s
    mul v26.8h, v26.8h, v16.8h
    sub \out\().8h, \a\().8h, v26.8h
.endm

.macro config16 ptr
    ldp w8, w9, [\ptr]
    ldp w10, w11, [\ptr, #8]
    neg w11, w11
    dup v16.8h, w8
    dup v17.8h, w9
    dup v18.8h, w10
    dup v19.4s, w11
.endm

/* (a,b,count,zeta,config,flags); flags: bit0 sum Barrett, bit1 diff Barrett. */
.macro inverse16_body
    add v2.8h, v0.8h, v1.8h
    sub v3.8h, v0.8h, v1.8h
    tbz w5, #0, 90f
    barrett16 v2, v2
90:
    tbz w5, #1, 91f
    barrett16 v3, v3
91:
    mont16 v1, v3, v20
    mov v0.16b, v2.16b
.endm
.globl PQF_SYMBOL(pqf_dtru_inverse16)
PQF_SYMBOL(pqf_dtru_inverse16):
    config16 x4
    dup v20.8h, w3
1:
    cmp w2, #8
    b.lo 2f
    ldr q0, [x0]
    ldr q1, [x1]
    inverse16_body
    str q0, [x0], #16
    str q1, [x1], #16
    sub w2, w2, #8
    b 1b
2:
    cbz w2, 4f
3:
    ldr h0, [x0]
    ldr h1, [x1]
    inverse16_body
    str h0, [x0], #2
    str h1, [x1], #2
    subs w2, w2, #1
    b.ne 3b
4:
    ret

/* (c,a,b,count,q,qinv): diagonal subproducts, not polynomial basemul. */
.globl PQF_SYMBOL(pqf_dtru_mul16)
PQF_SYMBOL(pqf_dtru_mul16):
    dup v16.8h, w4
    dup v17.8h, w5
1:
    cmp w3, #8
    b.lo 2f
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    mont16 v2, v0, v1
    str q2, [x0], #16
    sub w3, w3, #8
    b 1b
2:
    cbz w3, 4f
3:
    ldr h0, [x1], #2
    ldr h1, [x2], #2
    mont16 v2, v0, v1
    str h2, [x0], #2
    subs w3, w3, #1
    b.ne 3b
4:
    ret

/* (a,b,c,count,zeta,zeta1,rho,config); config[4] selects inverse. */
.macro radix16_body
    cbnz w12, 90f
    mont16 v3, v1, v20
    mont16 v4, v2, v21
    b 91f
90:
    mov v3.16b, v1.16b
    mov v4.16b, v2.16b
91:
    sub v5.8h, v3.8h, v4.8h
    mont16 v5, v5, v22
    add v6.8h, v0.8h, v5.8h
    sub v6.8h, v6.8h, v4.8h
    sub v7.8h, v0.8h, v5.8h
    sub v7.8h, v7.8h, v3.8h
    add v0.8h, v0.8h, v3.8h
    add v0.8h, v0.8h, v4.8h
    barrett16 v0, v0
    cbnz w12, 92f
    barrett16 v1, v6
    barrett16 v2, v7
    b 93f
92:
    mont16 v1, v6, v20
    mont16 v2, v7, v21
93:
.endm
.globl PQF_SYMBOL(pqf_dtru_radix16)
PQF_SYMBOL(pqf_dtru_radix16):
    config16 x7
    ldr w12, [x7, #16]
    dup v20.8h, w4
    dup v21.8h, w5
    dup v22.8h, w6
1:
    cmp w3, #8
    b.lo 2f
    ldr q0, [x0]
    ldr q1, [x1]
    ldr q2, [x2]
    radix16_body
    str q0, [x0], #16
    str q1, [x1], #16
    str q2, [x2], #16
    sub w3, w3, #8
    b 1b
2:
    cbz w3, 4f
3:
    ldr h0, [x0]
    ldr h1, [x1]
    ldr h2, [x2]
    radix16_body
    str h0, [x0], #2
    str h1, [x1], #2
    str h2, [x2], #2
    subs w3, w3, #1
    b.ne 3b
4:
    ret

/* Prime auxiliary modulus; signed low32 correction. */
.macro config32
    mov w8, #0xff01
    movk w8, #0xff, lsl #16
    mov w9, #0x101
    movk w9, #1, lsl #16
    dup v16.4s, w8
    dup v17.4s, w9
.endm
.macro mont32 out, a, b
    smull v24.2d, \a\().2s, \b\().2s
    smull2 v25.2d, \a\().4s, \b\().4s
    mul v26.4s, \a\().4s, \b\().4s
    mul v26.4s, v26.4s, v17.4s
    smlsl v24.2d, v26.2s, v16.2s
    smlsl2 v25.2d, v26.4s, v16.4s
    shrn \out\().2s, v24.2d, #32
    shrn2 \out\().4s, v25.2d, #32
.endm
/* (a,b,count,zeta,mode): 0 forward, 1 inverse, 2 inverse fold at len192. */
.macro stage32_body
    cbnz w4, 90f
    mont32 v3, v1, v20
    sub v1.4s, v0.4s, v3.4s
    add v0.4s, v0.4s, v3.4s
    b 92f
90:
    sub v3.4s, v0.4s, v1.4s
    add v0.4s, v0.4s, v1.4s
    mont32 v1, v3, v20
    cmp w4, #2
    b.ne 92f
    ushr v2.4s, v0.4s, #24
    shl v2.4s, v2.4s, #24
    sub v2.4s, v0.4s, v2.4s
    sshr v3.4s, v0.4s, #24
    shl v0.4s, v3.4s, #8
    add v0.4s, v0.4s, v2.4s
    sub v0.4s, v0.4s, v3.4s
    sub v0.4s, v0.4s, v16.4s
92:
.endm
.globl PQF_SYMBOL(pqf_dtru_stage32)
PQF_SYMBOL(pqf_dtru_stage32):
    config32
    dup v20.4s, w3
1:
    cmp w2, #4
    b.lo 2f
    ldr q0, [x0]
    ldr q1, [x1]
    stage32_body
    str q0, [x0], #16
    str q1, [x1], #16
    sub w2, w2, #4
    b 1b
2:
    cbz w2, 4f
3:
    ldr s0, [x0]
    ldr s1, [x1]
    stage32_body
    str s0, [x0], #4
    str s1, [x1], #4
    subs w2, w2, #1
    b.ne 3b
4:
    ret

/* (a,b,c,count,zeta,factor,inverse); literal source initial/final radix3. */
.macro radix32_body
    cbnz w6, 90f
    sub v3.4s, v1.4s, v2.4s
    mont32 v3, v3, v20
    sub v4.4s, v0.4s, v1.4s
    sub v4.4s, v4.4s, v3.4s
    add v5.4s, v0.4s, v1.4s
    add v5.4s, v5.4s, v2.4s
    sub v0.4s, v0.4s, v2.4s
    add v0.4s, v0.4s, v3.4s
    mov v1.16b, v4.16b
    mov v2.16b, v5.16b
    b 91f
90:
    sub v3.4s, v0.4s, v1.4s
    mont32 v3, v3, v20
    sub v4.4s, v2.4s, v1.4s
    add v4.4s, v4.4s, v3.4s
    sub v5.4s, v2.4s, v0.4s
    sub v5.4s, v5.4s, v3.4s
    add v0.4s, v2.4s, v0.4s
    add v0.4s, v0.4s, v1.4s
    mont32 v0, v0, v21
    mont32 v1, v4, v21
    mont32 v2, v5, v21
91:
.endm
.globl PQF_SYMBOL(pqf_dtru_radix32)
PQF_SYMBOL(pqf_dtru_radix32):
    config32
    dup v20.4s, w4
    dup v21.4s, w5
1:
    cmp w3, #4
    b.lo 2f
    ldr q0, [x0]
    ldr q1, [x1]
    ldr q2, [x2]
    radix32_body
    str q0, [x0], #16
    str q1, [x1], #16
    str q2, [x2], #16
    sub w3, w3, #4
    b 1b
2:
    cbz w3, 4f
3:
    ldr s0, [x0]
    ldr s1, [x1]
    ldr s2, [x2]
    radix32_body
    str s0, [x0], #4
    str s1, [x1], #4
    str s2, [x2], #4
    subs w3, w3, #1
    b.ne 3b
4:
    ret

/* Prime cubic diagonal subproducts. */
.globl PQF_SYMBOL(pqf_dtru_mul32)
PQF_SYMBOL(pqf_dtru_mul32):
    config32
1:
    cmp w3, #4
    b.lo 2f
    ldr q0, [x1], #16
    ldr q1, [x2], #16
    mont32 v2, v0, v1
    str q2, [x0], #16
    sub w3, w3, #4
    b 1b
2:
    cbz w3, 4f
3:
    ldr s0, [x1], #4
    ldr s1, [x2], #4
    mont32 v2, v0, v1
    str s2, [x0], #4
    subs w3, w3, #1
    b.ne 3b
4:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
