/* Mithril 32x32 -> 64 schoolbook polynomial multiply over u16 (mod 2^16),
 * RVV e16 m2. Replaces the reference karatsuba32_simple_u16 base case of the
 * Toom-4 ring multiplication. out[64] pre-zeroed; out[i+j] += a[i]*b[j].
 * ABI: a0=a[32], a1=b[32], a2=out[64]. */
.text
.balign 4
.globl pqf_mithril_mul32
.type pqf_mithril_mul32, @function
pqf_mithril_mul32:
    li t3, 64
    vsetvli zero, t3, e16, m4, ta, ma
    vmv.v.i v16, 0
    vse16.v v16, (a2)           /* zero out[64] */
    li t3, 32
    vsetvli zero, t3, e16, m2, ta, ma
    vle16.v v8, (a1)            /* b[0..31] */
    li t0, 0                    /* i */
.Lm32_i:
    slli t1, t0, 1
    add t1, a0, t1
    lhu t2, 0(t1)               /* a[i] */
    vmul.vx v10, v8, t2         /* prod = a[i]*b (u16 wrap) */
    slli t1, t0, 1
    add t1, a2, t1              /* &out[i] */
    vle16.v v12, (t1)
    vadd.vv v12, v12, v10
    vse16.v v12, (t1)           /* out[i..i+31] += prod */
    addi t0, t0, 1
    li t1, 32
    blt t0, t1, .Lm32_i
    ret
.size pqf_mithril_mul32, .-pqf_mithril_mul32
.section .note.GNU-stack,"",@progbits