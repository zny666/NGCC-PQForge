#ifdef __APPLE__
#define SYM(x) _##x
#else
#define SYM(x) x
#endif
.text
.macro product_xor acc, src
    and v20.16b, \src\().16b, v2.16b
    ushr \src\().16b, \src\().16b, #4
    tbl v20.16b, {v0.16b}, v20.16b
    tbl \src\().16b, {v1.16b}, \src\().16b
#if defined(VDOO_256) || defined(VDOO_512)
    eor3 \acc\().16b, \acc\().16b, v20.16b, \src\().16b
#else
    eor \acc\().16b, \acc\().16b, v20.16b
    eor \acc\().16b, \acc\().16b, \src\().16b
#endif
.endm

/* Public-size gather tiles share each table load across 2 or 4 vectors. */
.macro gather_tile bytes
6:
    cmp x4, #\bytes
    b.lo 8f
    ldp q16, q17, [x0]
.if \bytes == 64
    ldp q18, q19, [x0, #32]
.endif
    mov x6, x1
    mov x7, x2
    mov x9, x3
7:
    ldr x10, [x6], #8
    add x10, x10, x5
    ldp q0, q1, [x7], #32
    ldp q3, q4, [x10]
    product_xor v16, v3
    product_xor v17, v4
.if \bytes == 64
    ldp q5, q6, [x10, #32]
    product_xor v18, v5
    product_xor v19, v6
.endif
    subs x9, x9, #1
    b.ne 7b
    stp q16, q17, [x0]
.if \bytes == 64
    stp q18, q19, [x0, #32]
.endif
    add x0, x0, #\bytes
    add x5, x5, #\bytes
    sub x4, x4, #\bytes
    b 6b
8:
.endm
/* (C, A, A_stride, tables, count, bytes).
 * Table[k] corresponds to A+k*A_stride. C and A must be disjoint.
 * Keep four coefficient vectors resident over the complete reduction.
 * Only caller-saved GPRs/SIMD registers; no stack or calls. */
.p2align 4
.globl SYM(pqf_vdoo_reduce64)
SYM(pqf_vdoo_reduce64):
    cbz x4, 4f
    movi v2.16b, #15
1:
    cmp x5, #64
    b.lo 4f
    ldp q16, q17, [x0]
    ldp q18, q19, [x0, #32]
    mov x6, x1
    mov x7, x3
    mov x9, x4
2:
    ldp q0, q1, [x7], #32
    ldp q3, q4, [x6]
    ldp q5, q6, [x6, #32]
    add x6, x6, x2
    product_xor v16, v3
    product_xor v17, v4
    product_xor v18, v5
    product_xor v19, v6
    subs x9, x9, #1
    b.ne 2b
    stp q16, q17, [x0]
    stp q18, q19, [x0, #32]
    add x0, x0, #64
    add x1, x1, #64
    sub x5, x5, #64
    b 1b
4:
    ret

/* Pointer-gather reduction for short batches (including 35-byte GF16).
 * (C, source_ptrs, tables, count, byte_count).
 * 64/32/16-byte tiles stay resident; exact byte tails never overread.
 * Destination must be disjoint from sources, pointers and tables. */
.p2align 4
.globl SYM(pqf_vdoo_reduce)
SYM(pqf_vdoo_reduce):
    cbz x3, 5f
    cbz x4, 5f
    movi v2.16b, #15
    mov x5, #0
    gather_tile 64
    gather_tile 32
1:
    cmp x4, #16
    b.lo 3f
    ldr q16, [x0]
    mov x6, x1
    mov x7, x2
    mov x9, x3
2:
    ldr x10, [x6], #8
    ldr q3, [x10, x5]
    ldp q0, q1, [x7], #32
    and v4.16b, v3.16b, v2.16b
    ushr v3.16b, v3.16b, #4
    tbl v4.16b, {v0.16b}, v4.16b
    tbl v3.16b, {v1.16b}, v3.16b
    eor v16.16b, v16.16b, v4.16b
    eor v16.16b, v16.16b, v3.16b
    subs x9, x9, #1
    b.ne 2b
    str q16, [x0], #16
    add x5, x5, #16
    sub x4, x4, #16
    b 1b
3:
    cbz x4, 5f
    ldrb w11, [x0]
    mov x6, x1
    mov x7, x2
    mov x9, x3
4:
    ldr x10, [x6], #8
    ldrb w12, [x10, x5]
    dup v3.16b, w12
    ldp q0, q1, [x7], #32
    and v4.16b, v3.16b, v2.16b
    ushr v3.16b, v3.16b, #4
    tbl v4.16b, {v0.16b}, v4.16b
    tbl v3.16b, {v1.16b}, v3.16b
    eor v4.16b, v4.16b, v3.16b
    umov w12, v4.b[0]
    eor w11, w11, w12
    subs x9, x9, #1
    b.ne 4b
    strb w11, [x0], #1
    add x5, x5, #1
    subs x4, x4, #1
    b.ne 3b
5:
    ret
/* Four outputs share source loads and nibble extraction.
 * (output_ptrs[4], source_ptrs, tables[count][4][32], count, bytes).
 * Only caller-saved registers; no stack. Byte tails remain with the caller. */
.macro four_product lo, hi
    ldp q0, q1, [x7], #32
    tbl v24.16b, {v0.16b}, v3.16b
    tbl v25.16b, {v1.16b}, v4.16b
    eor3 \lo\().16b, \lo\().16b, v24.16b, v25.16b
    tbl v24.16b, {v0.16b}, v5.16b
    tbl v25.16b, {v1.16b}, v6.16b
    eor3 \hi\().16b, \hi\().16b, v24.16b, v25.16b
.endm
.p2align 4
.globl SYM(pqf_vdoo_reduce4)
SYM(pqf_vdoo_reduce4):
    cbz x3, 4f
    ldp x11, x12, [x0]
    ldp x13, x14, [x0, #16]
    movi v2.16b, #15
    mov x5, #0
1:
    cmp x4, #32
    b.lo 4f
    ldp q16, q17, [x11]
    ldp q18, q19, [x12]
    ldp q20, q21, [x13]
    ldp q22, q23, [x14]
    mov x6, x1
    mov x7, x2
    mov x9, x3
2:
    ldr x10, [x6], #8
    add x10, x10, x5
    ldp q4, q6, [x10]
    and v3.16b, v4.16b, v2.16b
    and v5.16b, v6.16b, v2.16b
    ushr v4.16b, v4.16b, #4
    ushr v6.16b, v6.16b, #4
    four_product v16, v17
    four_product v18, v19
    four_product v20, v21
    four_product v22, v23
    subs x9, x9, #1
    b.ne 2b
    stp q16, q17, [x11], #32
    stp q18, q19, [x12], #32
    stp q20, q21, [x13], #32
    stp q22, q23, [x14], #32
    add x5, x5, #32
    sub x4, x4, #32
    b 1b
4:
    ret
#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
