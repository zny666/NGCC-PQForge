/* Megascon permute2048 RVV (K3, VLEN=256).
 * State2048 = uint64 w[8][4] row-major (row stride 32 bytes).
 * chichi (chi-like x^(~y&z)) + bitperm (row permutation BIT_PERM) fused,
 * 4 independent columns vectorized (e64 m1 vl=4). Requires v + zvbb. */

.text
/* pqf_megascon_chichi(State2048 *s): chichi then bitperm, in-place.
 * a0 = s. Loads all 8 rows, computes chi outputs, stores to BIT_PERM rows. */
.globl pqf_megascon_chichi
.type pqf_megascon_chichi, @function
pqf_megascon_chichi:
    li      t0, 4
    vsetvli zero, t0, e64, m1, ta, ma
    /* load x0..x7 = w[0..7] into v1..v8 */
    vle64.v v1, (a0)
    addi    t1, a0, 32
    vle64.v v2, (t1)
    addi    t1, a0, 64
    vle64.v v3, (t1)
    addi    t1, a0, 96
    vle64.v v4, (t1)
    addi    t1, a0, 128
    vle64.v v5, (t1)
    addi    t1, a0, 160
    vle64.v v6, (t1)
    addi    t1, a0, 192
    vle64.v v7, (t1)
    addi    t1, a0, 224
    vle64.v v8, (t1)
    /* out0 = x0 ^ (~x1 & x2) -> row BIT_PERM[0]=1 (off 32) */
    vandn.vv v9, v3, v2
    vxor.vv v9, v9, v1
    addi    t1, a0, 32
    vse64.v v9, (t1)
    /* out1 = x4 ^ (~x2 & x0) -> row 7 (off 224) */
    vandn.vv v10, v1, v3
    vxor.vv v10, v10, v5
    addi    t1, a0, 224
    vse64.v v10, (t1)
    /* out2 = x3 ^ (~x0 & x1) -> row 5 (off 160) */
    vandn.vv v11, v2, v1
    vxor.vv v11, v11, v4
    addi    t1, a0, 160
    vse64.v v11, (t1)
    /* out3 = ~x1 ^ (~x4 & ~x5) -> row 2 (off 64) */
    vor.vv  v12, v5, v6
    vxor.vi v12, v12, -1      /* ~(x4|x5) = ~x4 & ~x5 */
    vxor.vi v13, v2, -1       /* ~x1 */
    vxor.vv v12, v12, v13
    addi    t1, a0, 64
    vse64.v v12, (t1)
    /* out4 = x2 ^ (~x5 & x6) -> row 4 (off 128) */
    vandn.vv v14, v7, v6
    vxor.vv v14, v14, v3
    addi    t1, a0, 128
    vse64.v v14, (t1)
    /* out5 = x5 ^ (~x6 & x7) -> row 6 (off 192) */
    vandn.vv v15, v8, v7
    vxor.vv v15, v15, v6
    addi    t1, a0, 192
    vse64.v v15, (t1)
    /* out6 = x6 ^ (~x7 & x3) -> row 0 (off 0) */
    vandn.vv v16, v4, v8
    vxor.vv v16, v16, v7
    vse64.v v16, (a0)
    /* out7 = x7 ^ (~x3 & x4) -> row 3 (off 96) */
    vandn.vv v17, v5, v4
    vxor.vv v17, v17, v8
    addi    t1, a0, 96
    vse64.v v17, (t1)
    ret
.size pqf_megascon_chichi, .-pqf_megascon_chichi

/* pqf_megascon_rowmix(State2048 *s): circulant 4-word mix per row, 8 rows
 * vectorized as lanes (e64 m2 vl=8). x[k]=t[k]^rotl(t[k+1],A)^rotl(t[k+2],B)
 * ^rotl(t[k+3],C)^rotl(t[k],D), per-row amounts via zvbb vror.vv. */
.globl pqf_megascon_rowmix
.type pqf_megascon_rowmix, @function
pqf_megascon_rowmix:
    li      t0, 8
    vsetvli zero, t0, e64, m2, ta, ma
    li      t6, 32            /* row stride */
    /* columns c0..c3 = w[*][0..3] (strided), v8,v10,v12,v14 */
    vlse64.v v8, (a0), t6
    addi    a2, a0, 8
    vlse64.v v10, (a2), t6
    addi    a2, a0, 16
    vlse64.v v12, (a2), t6
    addi    a2, a0, 24
    vlse64.v v14, (a2), t6
    /* per-row ROR amounts A',B',C',D' -> v16,v18,v20,v22 */
    la      t1, meg_ra
    vle64.v v16, (t1)
    la      t1, meg_rb
    vle64.v v18, (t1)
    la      t1, meg_rc
    vle64.v v20, (t1)
    la      t1, meg_rd
    vle64.v v22, (t1)
    /* k=0: x0 = c0 ^ ror(c1,A) ^ ror(c2,B) ^ ror(c3,C) ^ ror(c0,D) */
    vror.vv v24, v10, v16
    vror.vv v26, v12, v18
    vror.vv v28, v14, v20
    vror.vv v30, v8, v22
    vxor.vv v24, v24, v26
    vxor.vv v28, v28, v30
    vxor.vv v24, v24, v28
    vxor.vv v24, v24, v8
    vsse64.v v24, (a0), t6
    /* k=1: x1 = c1 ^ ror(c2,A) ^ ror(c3,B) ^ ror(c0,C) ^ ror(c1,D) */
    vror.vv v24, v12, v16
    vror.vv v26, v14, v18
    vror.vv v28, v8, v20
    vror.vv v30, v10, v22
    vxor.vv v24, v24, v26
    vxor.vv v28, v28, v30
    vxor.vv v24, v24, v28
    vxor.vv v24, v24, v10
    addi    a2, a0, 8
    vsse64.v v24, (a2), t6
    /* k=2: x2 = c2 ^ ror(c3,A) ^ ror(c0,B) ^ ror(c1,C) ^ ror(c2,D) */
    vror.vv v24, v14, v16
    vror.vv v26, v8, v18
    vror.vv v28, v10, v20
    vror.vv v30, v12, v22
    vxor.vv v24, v24, v26
    vxor.vv v28, v28, v30
    vxor.vv v24, v24, v28
    vxor.vv v24, v24, v12
    addi    a2, a0, 16
    vsse64.v v24, (a2), t6
    /* k=3: x3 = c3 ^ ror(c0,A) ^ ror(c1,B) ^ ror(c2,C) ^ ror(c3,D) */
    vror.vv v24, v8, v16
    vror.vv v26, v10, v18
    vror.vv v28, v12, v20
    vror.vv v30, v14, v22
    vxor.vv v24, v24, v26
    vxor.vv v28, v28, v30
    vxor.vv v24, v24, v28
    vxor.vv v24, v24, v14
    addi    a2, a0, 24
    vsse64.v v24, (a2), t6
    ret
.size pqf_megascon_rowmix, .-pqf_megascon_rowmix

.section .rodata
.align 3
meg_ra: .quad 63,62,60,57,38,15,9,6
meg_rb: .quad 61,59,49,55,18,58,45,17
meg_rc: .quad 50,41,47,52,51,14,8,3
meg_rd: .quad 28,4,40,24,27,39,7,36