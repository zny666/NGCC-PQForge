/* RVV uint16 matrix kernels for Scloud+.
 * All arithmetic is uint16 wraparound, congruent mod 2^10 (2^10 | 2^16),
 * matching the reference accumulation semantics exactly.
 * VLEN-agnostic: vsetvli-driven loops, SEW=16, LMUL=1.
 * Kernels assume scloudplus_nbar == scloudplus_mbar == 8 (asserted in glue). */

.text
.balign 4

/* pqf_scloud_rvv_dot8: out8[k] += sum_{j<n} a[j] * s[k*sstride + j], k=0..7
 * a0=out8, a1=a, a2=s, a3=n, a4=sstride (elements) */
.globl pqf_scloud_rvv_dot8
.type pqf_scloud_rvv_dot8, @function
pqf_scloud_rvv_dot8:
    slli a4, a4, 1
    mv   t0, a2
    add  t1, t0, a4
    add  t2, t1, a4
    add  t3, t2, a4
    add  t4, t3, a4
    add  t5, t4, a4
    add  t6, t5, a4
    add  a6, t6, a4
    vsetvli a2, zero, e16, m1, ta, ma
    vmv.v.i v8, 0
    vmv.v.i v9, 0
    vmv.v.i v10, 0
    vmv.v.i v11, 0
    vmv.v.i v12, 0
    vmv.v.i v13, 0
    vmv.v.i v14, 0
    vmv.v.i v15, 0
.Ldot8_j:
    vsetvli a2, a3, e16, m1, tu, ma
    sub  a3, a3, a2
    slli a2, a2, 1
    vle16.v v16, (a1)
    vle16.v v17, (t0)
    vle16.v v18, (t1)
    vle16.v v19, (t2)
    vle16.v v20, (t3)
    vle16.v v21, (t4)
    vle16.v v22, (t5)
    vle16.v v23, (t6)
    vle16.v v24, (a6)
    vmacc.vv v8, v16, v17
    vmacc.vv v9, v16, v18
    vmacc.vv v10, v16, v19
    vmacc.vv v11, v16, v20
    vmacc.vv v12, v16, v21
    vmacc.vv v13, v16, v22
    vmacc.vv v14, v16, v23
    vmacc.vv v15, v16, v24
    add  a1, a1, a2
    add  t0, t0, a2
    add  t1, t1, a2
    add  t2, t2, a2
    add  t3, t3, a2
    add  t4, t4, a2
    add  t5, t5, a2
    add  t6, t6, a2
    add  a6, a6, a2
    bnez a3, .Ldot8_j
    vsetivli zero, 1, e16, m1, ta, ma
    vmv.s.x v0, zero
    vsetvli a2, zero, e16, m1, ta, ma
    vredsum.vs v8, v8, v0
    vredsum.vs v9, v9, v0
    vredsum.vs v10, v10, v0
    vredsum.vs v11, v11, v0
    vredsum.vs v12, v12, v0
    vredsum.vs v13, v13, v0
    vredsum.vs v14, v14, v0
    vredsum.vs v15, v15, v0
    vmv.x.s a2, v8
    vmv.x.s a3, v9
    vmv.x.s a4, v10
    vmv.x.s a5, v11
    vmv.x.s a6, v12
    vmv.x.s t0, v13
    vmv.x.s t1, v14
    vmv.x.s t2, v15
    lhu  t3, 0(a0)
    lhu  t4, 2(a0)
    lhu  t5, 4(a0)
    lhu  t6, 6(a0)
    add  a2, a2, t3
    add  a3, a3, t4
    add  a4, a4, t5
    add  a5, a5, t6
    sh   a2, 0(a0)
    sh   a3, 2(a0)
    sh   a4, 4(a0)
    sh   a5, 6(a0)
    lhu  t3, 8(a0)
    lhu  t4, 10(a0)
    lhu  t5, 12(a0)
    lhu  t6, 14(a0)
    add  a6, a6, t3
    add  t0, t0, t4
    add  t1, t1, t5
    add  t2, t2, t6
    sh   a6, 8(a0)
    sh   t0, 10(a0)
    sh   t1, 12(a0)
    sh   t2, 14(a0)
    ret
.size pqf_scloud_rvv_dot8, .-pqf_scloud_rvv_dot8

/* pqf_scloud_rvv_sa: c[p*n + q] += s[p*sstride] * a[q], p<mbar, q<n
 * a0=c, a1=a, a2=s scalars base, a3=n, a4=mbar, a5=sstride (elements) */
.globl pqf_scloud_rvv_sa
.type pqf_scloud_rvv_sa, @function
pqf_scloud_rvv_sa:
    slli a5, a5, 1
    slli a7, a3, 1
    mv   t0, a0
    mv   t1, a2
    li   t2, 0
.Lsa_p:
    lhu  t3, (t1)
    mv   t4, t0
    mv   t5, a1
    mv   t6, a3
.Lsa_j:
    vsetvli a6, t6, e16, m1, ta, ma
    sub  t6, t6, a6
    slli a6, a6, 1
    vle16.v v8, (t4)
    vle16.v v9, (t5)
    vmacc.vx v8, t3, v9
    vse16.v v8, (t4)
    add  t4, t4, a6
    add  t5, t5, a6
    bnez t6, .Lsa_j
    add  t0, t0, a7
    add  t1, t1, a5
    addi t2, t2, 1
    blt  t2, a4, .Lsa_p
    ret
.size pqf_scloud_rvv_sa, .-pqf_scloud_rvv_sa

/* pqf_scloud_rvv_sb: out[p*nbar + j] += sum_{k<m} s[p*sstride + k] * b[k*nbar + j]
 * a0=out, a1=s, a2=b, a3=m, a4=mbar, a5=sstride (elements), a6=nbar */
.globl pqf_scloud_rvv_sb
.type pqf_scloud_rvv_sb, @function
pqf_scloud_rvv_sb:
    addi sp, sp, -16
    sd   a3, 0(sp)
    slli a5, a5, 1
    slli a7, a6, 1
    vsetvli t0, zero, e16, m1, ta, ma
    mv   t1, a0
    mv   t2, a1
    li   t3, 0
.Lsb_p:
    mv   t4, t1
    mv   t5, a6
.Lsb_chunk:
    vsetvli t6, t5, e16, m1, ta, ma
    sub  t5, t5, t6
    sub  t0, a6, t5
    sub  t0, t0, t6
    slli t0, t0, 1
    add  t0, t0, a2
    vle16.v v8, (t4)
    mv   a0, t2
    mv   a1, t0
    sd   t6, 8(sp)
    ld   t0, 0(sp)
    li   a3, 0
.Lsb_k:
    lhu  t6, (a0)
    vle16.v v9, (a1)
    vmacc.vx v8, t6, v9
    addi a0, a0, 2
    add  a1, a1, a7
    addi a3, a3, 1
    blt  a3, t0, .Lsb_k
    vse16.v v8, (t4)
    ld   t6, 8(sp)
    slli t6, t6, 1
    add  t4, t4, t6
    bnez t5, .Lsb_chunk
    add  t1, t1, a7
    add  t2, t2, a5
    addi t3, t3, 1
    blt  t3, a4, .Lsb_p
    addi sp, sp, 16
    ret
.size pqf_scloud_rvv_sb, .-pqf_scloud_rvv_sb

/* pqf_scloud_rvv_dotn: out[k] += sum_{j<n} a[j] * s[k*sstride + j], k<ncols
 * a0=out, a1=a, a2=s, a3=n, a4=sstride (elements), a5=ncols */
.globl pqf_scloud_rvv_dotn
.type pqf_scloud_rvv_dotn, @function
pqf_scloud_rvv_dotn:
    slli a4, a4, 1
    mv   t0, a0
    mv   t1, a2
    li   t2, 0
.Ldotn_k:
    vsetvli a6, zero, e16, m1, ta, ma
    vmv.v.i v8, 0
    mv   t3, a1
    mv   t4, t1
    mv   t5, a3
.Ldotn_j:
    vsetvli a6, t5, e16, m1, tu, ma
    sub  t5, t5, a6
    slli a6, a6, 1
    vle16.v v9, (t3)
    vle16.v v10, (t4)
    vmacc.vv v8, v9, v10
    add  t3, t3, a6
    add  t4, t4, a6
    bnez t5, .Ldotn_j
    vsetivli zero, 1, e16, m1, ta, ma
    vmv.s.x v0, zero
    vsetvli a6, zero, e16, m1, ta, ma
    vredsum.vs v8, v8, v0
    vmv.x.s a6, v8
    lhu  t3, (t0)
    add  a6, a6, t3
    sh   a6, (t0)
    addi t0, t0, 2
    add  t1, t1, a4
    addi t2, t2, 1
    blt  t2, a5, .Ldotn_k
    ret
.size pqf_scloud_rvv_dotn, .-pqf_scloud_rvv_dotn

.section .note.GNU-stack,"",@progbits
