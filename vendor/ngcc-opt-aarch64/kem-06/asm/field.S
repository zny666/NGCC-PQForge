/* BRA little-endian polynomial limbs. All inputs are loaded before stores.
 * Match the reference's truncation of the FIRST operand to m bits.
 * The raw 67/83-bit ABI has three words; never store a fourth word there.
 */
.text
.arch armv8-a+crypto

.macro ENTRY name
    .p2align 4
#ifdef __APPLE__
    .globl _\name
_\name:
#else
    .globl \name
\name:
#endif
.endm

.macro MASK dst, src, bits
.if \bits == 67
    and \dst, \src, #7
.elseif \bits == 83
    and \dst, \src, #0x7ffff
.else
    and \dst, \src, #0x7fffffffffffffff
.endif
.endm

/* Three-product Karatsuba, as in the read-only TriQ/BRQC PMULL overlays.
 * Return the four product words in x3-x6, with no memory scratch.
 */
.macro PRODUCT bits
    ldr q0, [x1]
    ldr q1, [x2]
    umov x7, v0.d[1]
    MASK x7, x7, \bits
    ins v0.d[1], x7
    ext v2.16b, v0.16b, v0.16b, #8
    ext v3.16b, v1.16b, v1.16b, #8
    eor v2.16b, v2.16b, v0.16b
    eor v3.16b, v3.16b, v1.16b
    pmull v4.1q, v0.1d, v1.1d
    pmull2 v5.1q, v0.2d, v1.2d
    pmull v6.1q, v2.1d, v3.1d
    eor v6.16b, v6.16b, v4.16b
    eor v6.16b, v6.16b, v5.16b
    umov x3, v4.d[0]
    umov x4, v4.d[1]
    umov x5, v5.d[0]
    umov x6, v5.d[1]
    umov x7, v6.d[0]
    umov x9, v6.d[1]
    eor x4, x4, x7
    eor x5, x5, x9
.endm

/* For canonical e, cross terms cancel. Keep the third product to preserve
 * reference truncate(e,m)*e even for noncanonical high input bits, without
 * adding an operand-dependent branch or a table lookup.
 */
.macro SQUARE bits
    ldr q0, [x1]
    umov x7, v0.d[1]
    MASK x9, x7, \bits
    fmov d1, x9
    eor x7, x7, x9
    fmov d2, x7
    ext v3.16b, v0.16b, v0.16b, #8
    pmull v4.1q, v0.1d, v0.1d
    pmull v5.1q, v1.1d, v3.1d
    pmull v6.1q, v0.1d, v2.1d
    umov x3, v4.d[0]
    umov x4, v4.d[1]
    umov x5, v5.d[0]
    umov x6, v5.d[1]
    umov x7, v6.d[0]
    umov x9, v6.d[1]
    eor x4, x4, x7
    eor x5, x5, x9
.endm

/* Literal reference sparse-modulus folds, keeping intermediate truncation. */
.macro REDUCE bits
.if \bits == 67
    lsr x7, x4, #62
    eor x7, x7, x5, lsl #2
    eor x4, x4, x7
    eor x4, x4, x7, lsr #3
    eor x4, x4, x7, lsr #4
    eor x4, x4, x7, lsr #5
    lsr x7, x4, #3
    eor x7, x7, x5, lsl #61
    eor x3, x3, x7
    eor x3, x3, x7, lsl #1
    eor x3, x3, x7, lsl #2
    eor x3, x3, x7, lsl #5
    and x4, x4, #7
.elseif \bits == 83
    lsr x7, x5, #12
    eor x4, x4, x7
    eor x4, x4, x7, lsr #3
    eor x4, x4, x7, lsr #5
    eor x4, x4, x7, lsr #7
    lsr x7, x4, #19
    eor x7, x7, x5, lsl #45
    eor x3, x3, x7
    eor x3, x3, x7, lsl #2
    eor x3, x3, x7, lsl #4
    eor x3, x3, x7, lsl #7
    and x4, x4, #0x7ffff
.elseif \bits == 127
    lsr x7, x5, #62
    eor x7, x7, x6, lsl #2
    eor x4, x4, x7
    eor x4, x4, x7, lsr #1
    lsr x7, x4, #63
    eor x7, x7, x5, lsl #1
    eor x3, x3, x7
    eor x3, x3, x7, lsl #1
    and x4, x4, #0x7fffffffffffffff
.endif
    stp x3, x4, [x0]
.endm

.macro RAW_STORE bits
    stp x3, x4, [x0]
.if \bits == 127
    stp x5, x6, [x0, #16]
.else
    str x5, [x0, #16]
.endif
.endm

.macro FIELD bits
    ENTRY pqf_bra\bits\()_mul
    PRODUCT \bits
    REDUCE \bits
    ret

    ENTRY pqf_bra\bits\()_sqr
    SQUARE \bits
    REDUCE \bits
    ret

    ENTRY pqf_bra\bits\()_ur_mul
    PRODUCT \bits
    RAW_STORE \bits
    ret

    ENTRY pqf_bra\bits\()_ur_sqr
    SQUARE \bits
    RAW_STORE \bits
    ret
.endm

FIELD 67
FIELD 83
FIELD 127

#ifndef __APPLE__
.section .note.GNU-stack,"",%progbits
#endif
