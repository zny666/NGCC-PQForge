/* TaiChi P1920 RVV (K3, VLEN=256). A[30] uint64.
 * sbox: 5-bit bitwise S-box, 6 independent groups (e64 m2 vl=6, stride 40).
 * mrm: MRM linear feedback across 5 columns (e64 m2 vl=5).
 * Requires v + zvbb. */

.text
/* pqf_taichi_sbox(A): a0 = A[30]. 6 groups of 5 words. */
.globl pqf_taichi_sbox
.type pqf_taichi_sbox, @function
pqf_taichi_sbox:
    li      t0, 6
    vsetvli zero, t0, e64, m2, ta, ma
    li      t6, 40
    /* a0..a4 = A[5*g + k] for g=0..5 -> strided vl=6 */
    vlse64.v v8, (a0), t6
    addi    a2, a0, 8
    vlse64.v v10, (a2), t6
    addi    a2, a0, 16
    vlse64.v v12, (a2), t6
    addi    a2, a0, 24
    vlse64.v v14, (a2), t6
    addi    a2, a0, 32
    vlse64.v v16, (a2), t6
    /* out0 = a1^(a0&a1)^a2^(a1&a2)^a3^(a3&a4) */
    vand.vv v18, v8, v10
    vand.vv v20, v10, v12
    vand.vv v22, v14, v16
    vxor.vv v18, v18, v20
    vxor.vv v18, v18, v22
    vxor.vv v18, v18, v10
    vxor.vv v18, v18, v12
    vxor.vv v18, v18, v14
    vsse64.v v18, (a0), t6
    /* out1 = ~0^a1^(a0&a3)^(a1&a3)^a4^(a2&a4) */
    vand.vv v18, v8, v14
    vand.vv v20, v10, v14
    vand.vv v22, v12, v16
    vxor.vv v18, v18, v20
    vxor.vv v18, v18, v22
    vxor.vv v18, v18, v10
    vxor.vv v18, v18, v16
    vxor.vi v18, v18, -1
    addi    a2, a0, 8
    vsse64.v v18, (a2), t6
    /* out2 = (a1&a2)^a3^(a2&a3)^a4^(a0&a4) */
    vand.vv v18, v10, v12
    vand.vv v20, v12, v14
    vand.vv v22, v8, v16
    vxor.vv v18, v18, v20
    vxor.vv v18, v18, v22
    vxor.vv v18, v18, v14
    vxor.vv v18, v18, v16
    addi    a2, a0, 16
    vsse64.v v18, (a2), t6
    /* out3 = (a0&a2)^(a1&a3)^(a2&a3)^a4 */
    vand.vv v18, v8, v12
    vand.vv v20, v10, v14
    vand.vv v22, v12, v14
    vxor.vv v18, v18, v20
    vxor.vv v18, v18, v22
    vxor.vv v18, v18, v16
    addi    a2, a0, 24
    vsse64.v v18, (a2), t6
    /* out4 = a0^(a2&a3)^(a1&a4) */
    vand.vv v18, v12, v14
    vand.vv v20, v10, v16
    vxor.vv v18, v18, v20
    vxor.vv v18, v18, v8
    addi    a2, a0, 32
    vsse64.v v18, (a2), t6
    ret
.size pqf_taichi_sbox, .-pqf_taichi_sbox
