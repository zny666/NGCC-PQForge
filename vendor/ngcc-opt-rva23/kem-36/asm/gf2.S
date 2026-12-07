/* TRIKE GF(2)[x] kernels: shared zvbc clmul helper + vectorized schoolbook. */
#include "../../_shared/gf2/clmul.S"

/* pqf_gf2x_schoolbook(r, a, b, n): r[0..2n-1] ^= a*b over GF(2)[x].
 * r must be pre-zeroed. Vectorizes across j with vclmul.vx/vclmulh.vx
 * (one carry-less multiply per e64 chunk vs one call per product), then
 * XOR-accumulates lo into r[i+j] and hi into r[i+j+1].
 * ABI: a0=r, a1=a, a2=b, a3=n (words). e64 m2, VLEN-agnostic strip-mine. */
.text
.balign 4
.globl pqf_gf2x_schoolbook
.type pqf_gf2x_schoolbook, @function
pqf_gf2x_schoolbook:
    li t0, 0                    /* i */
.Lsb_i:
    slli t1, t0, 3
    add t1, a1, t1
    ld t2, 0(t1)                /* ai = a[i] */
    slli t3, t0, 3
    add t3, a0, t3              /* &r[i] */
    mv t4, a2                   /* b cursor */
    mv t6, t3                   /* r[i+j] cursor */
    mv t5, a3                   /* remaining j */
.Lsb_j:
    vsetvli a4, t5, e64, m2, ta, ma
    sub t5, t5, a4
    vle64.v v8, (t4)            /* b chunk */
    vclmul.vx v10, v8, t2       /* lo = clmul(b, ai) */
    vclmulh.vx v12, v8, t2      /* hi */
    vle64.v v14, (t6)
    vxor.vv v14, v14, v10
    vse64.v v14, (t6)           /* r[i+j] ^= lo */
    addi a6, t6, 8
    vle64.v v16, (a6)
    vxor.vv v16, v16, v12
    vse64.v v16, (a6)           /* r[i+j+1] ^= hi */
    slli a5, a4, 3
    add t4, t4, a5
    add t6, t6, a5
    bnez t5, .Lsb_j
    addi t0, t0, 1
    blt t0, a3, .Lsb_i
    ret
.size pqf_gf2x_schoolbook, .-pqf_gf2x_schoolbook
.section .note.GNU-stack,"",@progbits