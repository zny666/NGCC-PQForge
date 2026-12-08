/* Thunder F1600 theta/chi RVV (K3, VLEN=256). state[25] uint64.
 * theta/chi vectorized across 5 columns (e64 m2 vl=5); rows contiguous.
 * theta_rotc={41,50,6,10,27}, u=26,r=1,s=36. Requires v + zvbb. */

.text
/* pqf_thunder_theta(state): a0 = state. */
.globl pqf_thunder_theta
.type pqf_thunder_theta, @function
pqf_thunder_theta:
    li      t0, 5
    vsetvli zero, t0, e64, m2, ta, ma
    /* rows r0..r4 = state[0..4],[5..9],... */
    vle64.v v8, (a0)
    addi    t1, a0, 40
    vle64.v v10, (t1)
    addi    t1, a0, 80
    vle64.v v12, (t1)
    addi    t1, a0, 120
    vle64.v v14, (t1)
    addi    t1, a0, 160
    vle64.v v16, (t1)
    /* P = r0^r1^r2^r3^r4 */
    vxor.vv v18, v8, v10
    vxor.vv v18, v18, v12
    vxor.vv v18, v18, v14
    vxor.vv v18, v18, v16     /* v_P = v18 */
    /* Q = ror(r0,41)^ror(r1,50)^ror(r2,6)^ror(r3,10)^ror(r4,27) */
    vror.vi v20, v8, 41
    vror.vi v22, v10, 50
    vxor.vv v20, v20, v22
    vror.vi v22, v12, 6
    vxor.vv v20, v20, v22
    vror.vi v22, v14, 10
    vxor.vv v20, v20, v22
    vror.vi v22, v16, 27
    vxor.vv v20, v20, v22     /* v_Q = v20 */
    /* E = ror(P,26) ^ ror(P[(x+4)%5],27) */
    vror.vi v22, v18, 26
    la      t2, thunder_idx4
    vle64.v v24, (t2)
    vrgather.vv v26, v18, v24
    vror.vi v26, v26, 27
    vxor.vv v22, v22, v26     /* v_E = v22 */
    /* F = Q[(x+1)%5] ^ ror(Q[(x+3)%5],36) */
    la      t2, thunder_idx1
    vle64.v v24, (t2)
    vrgather.vv v26, v20, v24
    la      t2, thunder_idx3
    vle64.v v24, (t2)
    vrgather.vv v28, v20, v24
    vror.vi v28, v28, 36
    vxor.vv v26, v26, v28     /* v_F = v26 */
    /* state[x+5y] ^= E ^ ror(F, (theta_rotc[y]+26)%64) = {3,12,32,36,53} */
    vror.vi v28, v26, 3
    vxor.vv v28, v28, v22
    vxor.vv v8, v8, v28
    vse64.v v8, (a0)
    vror.vi v28, v26, 12
    vxor.vv v28, v28, v22
    vxor.vv v10, v10, v28
    addi    t1, a0, 40
    vse64.v v10, (t1)
    vror.vi v28, v26, 32
    vxor.vv v28, v28, v22
    vxor.vv v12, v12, v28
    addi    t1, a0, 80
    vse64.v v12, (t1)
    vror.vi v28, v26, 36
    vxor.vv v28, v28, v22
    vxor.vv v14, v14, v28
    addi    t1, a0, 120
    vse64.v v14, (t1)
    vror.vi v28, v26, 53
    vxor.vv v28, v28, v22
    vxor.vv v16, v16, v28
    addi    t1, a0, 160
    vse64.v v16, (t1)
    ret
.size pqf_thunder_theta, .-pqf_thunder_theta

/* pqf_thunder_chi(state): a0 = state. */
.globl pqf_thunder_chi
.type pqf_thunder_chi, @function
pqf_thunder_chi:
    li      t0, 5
    vsetvli zero, t0, e64, m2, ta, ma
    vle64.v v8, (a0)          /* t0 */
    addi    t1, a0, 40
    vle64.v v10, (t1)         /* t1 */
    addi    t1, a0, 80
    vle64.v v12, (t1)         /* t2 */
    addi    t1, a0, 120
    vle64.v v14, (t1)         /* t3 */
    addi    t1, a0, 160
    vle64.v v16, (t1)         /* t4 */
    /* out0 = t3 ^ ((~t1)&t2&(~t4)) = t3 ^ vandn(vandn(t2,t1),t4) */
    vandn.vv v18, v12, v10
    vandn.vv v18, v18, v16
    vxor.vv v18, v18, v14
    vse64.v v18, (a0)
    /* out1 = t4 ^ vandn(vandn(t3,t2),t0) */
    vandn.vv v18, v14, v12
    vandn.vv v18, v18, v8
    vxor.vv v18, v18, v16
    addi    t1, a0, 40
    vse64.v v18, (t1)
    /* out2 = t0 ^ vandn(vandn(t4,t3),t1) */
    vandn.vv v18, v16, v14
    vandn.vv v18, v18, v10
    vxor.vv v18, v18, v8
    addi    t1, a0, 80
    vse64.v v18, (t1)
    /* out3 = t1 ^ vandn(vandn(t0,t4),t2) */
    vandn.vv v18, v8, v16
    vandn.vv v18, v18, v12
    vxor.vv v18, v18, v10
    addi    t1, a0, 120
    vse64.v v18, (t1)
    /* out4 = t2 ^ vandn(vandn(t1,t0),t3) */
    vandn.vv v18, v10, v8
    vandn.vv v18, v18, v14
    vxor.vv v18, v18, v12
    addi    t1, a0, 160
    vse64.v v18, (t1)
    ret
.size pqf_thunder_chi, .-pqf_thunder_chi

/* pqf_thunder_pho(state): state[i]=ROTR(state[i],pho_rotc[i]), 25 lanes. */
.globl pqf_thunder_pho
.type pqf_thunder_pho, @function
pqf_thunder_pho:
    li      t0, 25
    vsetvli zero, t0, e64, m8, ta, ma
    vle64.v v8, (a0)
    la      t1, thunder_pho_rotc
    vle64.v v16, (t1)
    vror.vv v24, v8, v16
    vse64.v v24, (a0)
    ret
.size pqf_thunder_pho, .-pqf_thunder_pho


.section .rodata
.align 3
thunder_pho_rotc:
    .quad 45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43
thunder_idx1: .quad 1,2,3,4,0
thunder_idx3: .quad 3,4,0,1,2
thunder_idx4: .quad 4,0,1,2,3