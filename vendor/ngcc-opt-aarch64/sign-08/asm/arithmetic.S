#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.p2align 4

/* All operands and the low-word Montgomery correction are signed int32.
 * v20-v22 are scratch; v17=Q, v18=QINV. */
.macro redc dst, a, b
    smull v20.2d, \a\().2s, \b\().2s
    smull2 v21.2d, \a\().4s, \b\().4s
    mul v22.4s, \a\().4s, \b\().4s
    mul v22.4s, v22.4s, v18.4s
    smlsl v20.2d, v22.2s, v17.2s
    smlsl2 v21.2d, v22.4s, v17.4s
    uzp2 \dst\().4s, v20.4s, v21.4s
.endm

/* Signed QREC high product and the native add-2Q/subtract-Q schedule.
 * For the native basemul/NTT ranges all intermediates fit int32. */
.macro freeze4 dst
    smull v20.2d, \dst\().2s, v19.2s
    smull2 v21.2d, \dst\().4s, v19.4s
    uzp2 v22.4s, v20.4s, v21.4s
    mls \dst\().4s, v22.4s, v17.4s
    sshr v22.4s, \dst\().4s, #31
    and v22.16b, v22.16b, v17.16b
    shl v22.4s, v22.4s, #1
    add \dst\().4s, \dst\().4s, v22.4s
    cmge v22.4s, \dst\().4s, v17.4s
    and v22.16b, v22.16b, v17.16b
    sub \dst\().4s, \dst\().4s, v22.4s
.endm

/* (a, ascending_table, N, len>=4, Q, QINV, inverse).
 * No reduction elision, table negation, or appended length-2/1 layers. */
.globl SYM(pqf_darts_stage)
SYM(pqf_darts_stage):
    cbz x2, Lstage_done
    dup v17.4s, w4
    dup v18.4s, w5
    mov x7, #0
Lstage_group:
    ld1r {v16.4s}, [x1], #4
    add x9, x0, x7, lsl #2
    add x10, x9, x3, lsl #2
    mov x11, x3
    cbnz w6, Linverse
Lforward:
    ldr q0, [x9]
    ldr q1, [x10]
    redc v23, v1, v16
    add v2.4s, v0.4s, v23.4s
    sub v3.4s, v0.4s, v23.4s
    str q2, [x9], #16
    str q3, [x10], #16
    subs x11, x11, #4
    b.ne Lforward
    b Lstage_next
Linverse:
    ldr q0, [x9]
    ldr q1, [x10]
    add v2.4s, v0.4s, v1.4s
    sub v1.4s, v0.4s, v1.4s
    redc v23, v1, v16
    str q2, [x9], #16
    str q23, [x10], #16
    subs x11, x11, #4
    b.ne Linverse
Lstage_next:
    add x7, x7, x3, lsl #1
    cmp x7, x2
    b.lo Lstage_group
Lstage_done:
    ret

/* (a, N divisible by 4, factor, Q, QINV). */
.p2align 4
.globl SYM(pqf_darts_scale)
SYM(pqf_darts_scale):
    cbz x1, Lscale_done
    dup v16.4s, w2
    dup v17.4s, w3
    dup v18.4s, w4
Lscale:
    ldr q1, [x0]
    redc v23, v1, v16
    str q23, [x0], #16
    subs x1, x1, #4
    b.ne Lscale
Lscale_done:
    ret

/* (a, N divisible by 4, Q, QREC). */
.p2align 4
.globl SYM(pqf_darts_freeze)
SYM(pqf_darts_freeze):
    cbz x1, Lfreeze_done
    dup v17.4s, w2
    dup v19.4s, w3
Lfreeze:
    ldr q0, [x0]
    freeze4 v0
    str q0, [x0], #16
    subs x1, x1, #4
    b.ne Lfreeze
Lfreeze_done:
    ret

/* (out, a, b, quartics divisible by 4, base_zetas, Q, QINV, QREC).
 * LD4 transposes four native quartics. Lane zetas are +z0,-z0,+z1,-z1.
 * Both inputs are fully read before output stores, including out=a=b.
 * Preserve each of the reference Karatsuba REDCs and final freezes. */
.p2align 4
.globl SYM(pqf_darts_quartic)
SYM(pqf_darts_quartic):
    cbz x3, Lquartic_done
    stp d8, d9, [sp, #-64]!
    stp d10, d11, [sp, #16]
    stp d12, d13, [sp, #32]
    stp d14, d15, [sp, #48]
    dup v17.4s, w5
    dup v18.4s, w6
    dup v19.4s, w7
Lquartic:
    ld4 {v0.4s, v1.4s, v2.4s, v3.4s}, [x1], #64
    ld4 {v4.4s, v5.4s, v6.4s, v7.4s}, [x2], #64
    ldp w9, w10, [x4], #8
    neg w11, w9
    neg w12, w10
    mov v16.s[0], w9
    mov v16.s[1], w11
    mov v16.s[2], w10
    mov v16.s[3], w12
    redc v8, v0, v4
    redc v10, v1, v5
    add v25.4s, v0.4s, v1.4s
    add v26.4s, v4.4s, v5.4s
    redc v9, v25, v26
    sub v9.4s, v9.4s, v8.4s
    sub v9.4s, v9.4s, v10.4s
    redc v11, v2, v6
    redc v13, v3, v7
    add v25.4s, v2.4s, v3.4s
    add v26.4s, v6.4s, v7.4s
    redc v12, v25, v26
    sub v12.4s, v12.4s, v11.4s
    sub v12.4s, v12.4s, v13.4s
    add v25.4s, v0.4s, v2.4s
    add v26.4s, v4.4s, v6.4s
    add v27.4s, v1.4s, v3.4s
    add v28.4s, v5.4s, v7.4s
    redc v14, v25, v26
    redc v15, v27, v28
    add v25.4s, v25.4s, v27.4s
    add v26.4s, v26.4s, v28.4s
    redc v24, v25, v26
    sub v24.4s, v24.4s, v14.4s
    sub v24.4s, v24.4s, v15.4s
    add v25.4s, v11.4s, v15.4s
    sub v25.4s, v25.4s, v10.4s
    sub v25.4s, v25.4s, v13.4s
    redc v0, v16, v25
    add v0.4s, v0.4s, v8.4s
    redc v1, v16, v12
    add v1.4s, v1.4s, v9.4s
    redc v2, v16, v13
    add v2.4s, v2.4s, v10.4s
    add v2.4s, v2.4s, v14.4s
    sub v2.4s, v2.4s, v8.4s
    sub v2.4s, v2.4s, v11.4s
    sub v3.4s, v24.4s, v9.4s
    sub v3.4s, v3.4s, v12.4s
    freeze4 v0
    freeze4 v1
    freeze4 v2
    freeze4 v3
    st4 {v0.4s, v1.4s, v2.4s, v3.4s}, [x0], #64
    subs x3, x3, #4
    b.ne Lquartic
    ldp d10, d11, [sp, #16]
    ldp d12, d13, [sp, #32]
    ldp d14, d15, [sp, #48]
    ldp d8, d9, [sp], #64
Lquartic_done:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
