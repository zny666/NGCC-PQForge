/* Garnet subword: 16 independent AES-128 middle rounds (SubBytes+ShiftRows+
 * MixColumns+AddRoundKey) sharing one round key, via zvkned vaesem.vs.
 * The reference T-table aesround is exactly one AES middle round, so 16 scalar
 * rounds (256 T-table lookups) collapse to a single vaesem.vs over 16 blocks.
 * ABI: a0 = state (16 x 16 bytes, contiguous), a1 = round key (16 bytes). */
.text
.balign 4
.globl pqf_garnet_subword
.type pqf_garnet_subword, @function
pqf_garnet_subword:
    /* round key: one 128-bit group (e32 mf2, vl=4) */
    vsetivli zero, 4, e32, mf2, ta, ma
    vle32.v v1, (a1)
    /* state: 16 blocks = 64 words (e32 m8 at VLEN=256) */
    li   t0, 64
    vsetvli zero, t0, e32, m8, ta, ma
    vle32.v v16, (a0)
    vaesem.vs v16, v1          /* broadcast key to all 16 blocks */
    vse32.v v16, (a0)
    ret
.size pqf_garnet_subword, .-pqf_garnet_subword
.section .note.GNU-stack,"",@progbits
.text
/* mix_column_4x4: circulant [2,3,1,1] GF(2^128) mix, reduction poly 0x87.
 * 4 columns processed in parallel; column c uses state[c],state[c+4],
 * state[c+8],state[c+12] -> contiguous 64-byte blocks s0,s1,s2,s3.
 * ABI: a0 = state (16 x 16 bytes). */
.balign 4
.globl pqf_garnet_mixcol
.type pqf_garnet_mixcol, @function
pqf_garnet_mixcol:
    li   t0, 8                 /* 8 words = 4 u128 elements (e64 m2) */
    vsetvli zero, t0, e64, m2, ta, ma
    li   t1, 0x87
    li   t3, 63
    vle64.v v8, (a0)           /* s0 = state[0..3] */
    addi t2, a0, 64
    vle64.v v10, (t2)          /* s1 = state[4..7] */
    addi t2, a0, 128
    vle64.v v12, (t2)          /* s2 */
    addi t2, a0, 192
    vle64.v v14, (t2)          /* s3 */
    /* xtime(s0)->d0=v16 ; temps v24,v26,v28,v30 */
    vsll.vi v16, v8, 1
    vsrl.vx v24, v8, t3
    vslideup.vi v26, v24, 1
    vid.v v28
    vand.vi v28, v28, 1
    vmsne.vi v0, v28, 0
    vor.vv v16, v16, v26, v0.t
    vslidedown.vi v30, v24, 1
    vmseq.vi v0, v28, 0
    vmul.vx v30, v30, t1
    vxor.vv v16, v16, v30, v0.t
    /* xtime(s1)->d1=v18 */
    vsll.vi v18, v10, 1
    vsrl.vx v24, v10, t3
    vslideup.vi v26, v24, 1
    vmsne.vi v0, v28, 0
    vor.vv v18, v18, v26, v0.t
    vslidedown.vi v30, v24, 1
    vmseq.vi v0, v28, 0
    vmul.vx v30, v30, t1
    vxor.vv v18, v18, v30, v0.t
    /* xtime(s2)->d2=v20 */
    vsll.vi v20, v12, 1
    vsrl.vx v24, v12, t3
    vslideup.vi v26, v24, 1
    vmsne.vi v0, v28, 0
    vor.vv v20, v20, v26, v0.t
    vslidedown.vi v30, v24, 1
    vmseq.vi v0, v28, 0
    vmul.vx v30, v30, t1
    vxor.vv v20, v20, v30, v0.t
    /* xtime(s3)->d3=v22 */
    vsll.vi v22, v14, 1
    vsrl.vx v24, v14, t3
    vslideup.vi v26, v24, 1
    vmsne.vi v0, v28, 0
    vor.vv v22, v22, v26, v0.t
    vslidedown.vi v30, v24, 1
    vmseq.vi v0, v28, 0
    vmul.vx v30, v30, t1
    vxor.vv v22, v22, v30, v0.t
    /* t3 = d0^s0^s1^s2^d3 -> v24 -> state[12..15] */
    vxor.vv v24, v16, v8
    vxor.vv v24, v24, v10
    vxor.vv v24, v24, v12
    vxor.vv v24, v24, v22
    addi t2, a0, 192
    vse64.v v24, (t2)
    /* t0 = d0^d1^s1^s2^s3 -> v16 -> state[0..3] */
    vxor.vv v16, v16, v18
    vxor.vv v16, v16, v10
    vxor.vv v16, v16, v12
    vxor.vv v16, v16, v14
    vse64.v v16, (a0)
    /* t1 = s0^d1^d2^s2^s3 -> v18 -> state[4..7] */
    vxor.vv v18, v8, v18
    vxor.vv v18, v18, v20
    vxor.vv v18, v18, v12
    vxor.vv v18, v18, v14
    addi t2, a0, 64
    vse64.v v18, (t2)
    /* t2 = s0^s1^d2^d3^s3 -> v24 -> state[8..11] */
    vxor.vv v24, v8, v10
    vxor.vv v24, v24, v20
    vxor.vv v24, v24, v22
    vxor.vv v24, v24, v14
    addi t2, a0, 128
    vse64.v v24, (t2)
    ret
.size pqf_garnet_mixcol, .-pqf_garnet_mixcol

.section .note.GNU-stack,"",@progbits
