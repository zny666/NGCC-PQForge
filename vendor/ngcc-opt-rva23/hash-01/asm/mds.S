/* AFS GF(32) Cauchy MDS fixed XOR network (K3). a0=A[25], AFS_IDX(x,y)=x+5y. */
.text
.globl pqf_afs_mds
.type pqf_afs_mds, @function
pqf_afs_mds:
    addi    sp, sp, -304
    sd      s0, 0(sp)
    sd      s1, 8(sp)
    sd      s2, 16(sp)
    sd      s3, 24(sp)
    sd      s4, 32(sp)
    sd      s5, 40(sp)
    sd      s6, 48(sp)
    sd      s7, 56(sp)
    sd      s8, 64(sp)
    sd      s9, 72(sp)
    sd      s10, 80(sp)
    sd      s11, 88(sp)
    ld      s0, 0(a0)
    ld      s1, 8(a0)
    ld      s2, 16(a0)
    ld      s3, 24(a0)
    ld      s4, 32(a0)
    ld      s5, 40(a0)
    ld      s6, 48(a0)
    ld      s7, 56(a0)
    ld      s8, 64(a0)
    ld      s9, 72(a0)
    ld      s10, 80(a0)
    ld      s11, 88(a0)
    ld      t0, 96(a0)
    ld      t1, 104(a0)
    ld      t2, 112(a0)
    ld      t3, 120(a0)
    ld      t4, 128(a0)
    ld      t5, 136(a0)
    ld      t6, 144(a0)
    ld      a1, 152(a0)
    ld      a2, 160(a0)
    ld      a3, 168(a0)
    ld      a4, 176(a0)
    ld      a5, 184(a0)
    ld      a6, 192(a0)
    xor     a7, s0, s5
    xor     a7, a7, a2
    xor     a7, a7, s1
    xor     a7, a7, s6
    xor     a7, a7, a4
    xor     a7, a7, s3
    xor     a7, a7, s4
    xor     a7, a7, a1
    sd      a7, 96(sp)
    xor     a7, s5, a2
    xor     a7, a7, t4
    xor     a7, a7, a3
    xor     a7, a7, s2
    xor     a7, a7, a5
    xor     a7, a7, s4
    xor     a7, a7, t2
    sd      a7, 104(sp)
    xor     a7, s0, s5
    xor     a7, a7, s1
    xor     a7, a7, s6
    xor     a7, a7, a3
    xor     a7, a7, s2
    xor     a7, a7, t5
    xor     a7, a7, s3
    xor     a7, a7, t1
    xor     a7, a7, a6
    sd      a7, 112(sp)
    xor     a7, t3, a2
    xor     a7, a7, s6
    xor     a7, a7, a3
    xor     a7, a7, s2
    xor     a7, a7, t0
    xor     a7, a7, s3
    xor     a7, a7, t6
    xor     a7, a7, s4
    sd      a7, 120(sp)
    xor     a7, s0, s1
    xor     a7, a7, s11
    xor     a7, a7, s7
    xor     a7, a7, a4
    xor     a7, a7, s3
    xor     a7, a7, s8
    xor     a7, a7, a5
    xor     a7, a7, a1
    xor     a7, a7, a6
    sd      a7, 128(sp)
    xor     a7, s5, s10
    xor     a7, a7, s1
    xor     a7, a7, s6
    xor     a7, a7, s11
    xor     a7, a7, s2
    xor     a7, a7, s8
    xor     a7, a7, s9
    xor     a7, a7, a6
    sd      a7, 136(sp)
    xor     a7, s10, s1
    xor     a7, a7, a3
    xor     a7, a7, s7
    xor     a7, a7, s3
    xor     a7, a7, s9
    xor     a7, a7, a1
    sd      a7, 144(sp)
    xor     a7, s0, s5
    xor     a7, a7, s10
    xor     a7, a7, s6
    xor     a7, a7, s11
    xor     a7, a7, s7
    xor     a7, a7, a4
    xor     a7, a7, s8
    xor     a7, a7, t6
    xor     a7, a7, s4
    sd      a7, 152(sp)
    xor     a7, s0, a2
    xor     a7, a7, s11
    xor     a7, a7, s7
    xor     a7, a7, t5
    xor     a7, a7, s8
    xor     a7, a7, a5
    xor     a7, a7, s9
    sd      a7, 160(sp)
    xor     a7, s5, s6
    xor     a7, a7, t4
    xor     a7, a7, t0
    xor     a7, a7, s8
    xor     a7, a7, t1
    xor     a7, a7, s4
    xor     a7, a7, a6
    sd      a7, 168(sp)
    xor     a7, s5, s10
    xor     a7, a7, t3
    xor     a7, a7, a2
    xor     a7, a7, s11
    xor     a7, a7, t4
    xor     a7, a7, s7
    xor     a7, a7, a4
    xor     a7, a7, t1
    xor     a7, a7, s4
    xor     a7, a7, t2
    xor     a7, a7, a1
    sd      a7, 176(sp)
    xor     a7, s5, t3
    xor     a7, a7, a2
    xor     a7, a7, s1
    xor     a7, a7, s6
    xor     a7, a7, t4
    xor     a7, a7, a3
    xor     a7, a7, t0
    xor     a7, a7, s8
    xor     a7, a7, a5
    xor     a7, a7, a6
    sd      a7, 184(sp)
    xor     a7, s10, t3
    xor     a7, a7, s6
    xor     a7, a7, s11
    xor     a7, a7, t4
    xor     a7, a7, a3
    xor     a7, a7, s2
    xor     a7, a7, t0
    xor     a7, a7, t5
    xor     a7, a7, a5
    xor     a7, a7, s9
    xor     a7, a7, a6
    sd      a7, 192(sp)
    xor     a7, s0, s5
    xor     a7, a7, t3
    xor     a7, a7, a2
    xor     a7, a7, s6
    xor     a7, a7, t4
    xor     a7, a7, a3
    xor     a7, a7, a4
    xor     a7, a7, s3
    xor     a7, a7, t1
    xor     a7, a7, t6
    xor     a7, a7, t2
    sd      a7, 200(sp)
    xor     a7, s10, a3
    xor     a7, a7, s7
    xor     a7, a7, t5
    xor     a7, a7, a4
    xor     a7, a7, s8
    xor     a7, a7, t1
    xor     a7, a7, t6
    xor     a7, a7, a5
    xor     a7, a7, s4
    xor     a7, a7, s9
    xor     a7, a7, a1
    xor     a7, a7, a6
    sd      a7, 208(sp)
    xor     a7, s10, t3
    xor     a7, a7, a2
    xor     a7, a7, t4
    xor     a7, a7, a3
    xor     a7, a7, t0
    xor     a7, a7, t6
    xor     a7, a7, s9
    xor     a7, a7, a1
    xor     a7, a7, a6
    sd      a7, 216(sp)
    xor     a7, s10, a2
    xor     a7, a7, s6
    xor     a7, a7, s11
    xor     a7, a7, a3
    xor     a7, a7, t5
    xor     a7, a7, t1
    xor     a7, a7, s4
    sd      a7, 224(sp)
    xor     a7, t3, a2
    xor     a7, a7, s11
    xor     a7, a7, t4
    xor     a7, a7, a3
    xor     a7, a7, s7
    xor     a7, a7, t5
    xor     a7, a7, a4
    xor     a7, a7, s3
    xor     a7, a7, t2
    sd      a7, 232(sp)
    xor     a7, s5, s10
    xor     a7, a7, a2
    xor     a7, a7, s11
    xor     a7, a7, a3
    xor     a7, a7, s2
    xor     a7, a7, s8
    xor     a7, a7, t6
    xor     a7, a7, a5
    xor     a7, a7, a1
    sd      a7, 240(sp)
    xor     a7, t3, s1
    xor     a7, a7, t0
    xor     a7, a7, a4
    xor     a7, a7, t1
    xor     a7, a7, t6
    xor     a7, a7, a5
    xor     a7, a7, s9
    xor     a7, a7, t2
    xor     a7, a7, a6
    sd      a7, 248(sp)
    xor     a7, s0, t3
    xor     a7, a7, a2
    xor     a7, a7, s1
    xor     a7, a7, a3
    xor     a7, a7, t5
    xor     a7, a7, a5
    xor     a7, a7, t2
    xor     a7, a7, a6
    sd      a7, 256(sp)
    xor     a7, s0, t3
    xor     a7, a7, s11
    xor     a7, a7, t4
    xor     a7, a7, a4
    xor     a7, a7, t6
    xor     a7, a7, s9
    sd      a7, 264(sp)
    xor     a7, s0, a2
    xor     a7, a7, s1
    xor     a7, a7, t4
    xor     a7, a7, a3
    xor     a7, a7, t0
    xor     a7, a7, a4
    xor     a7, a7, s8
    xor     a7, a7, a1
    sd      a7, 272(sp)
    xor     a7, s10, t3
    xor     a7, a7, s1
    xor     a7, a7, t4
    xor     a7, a7, s7
    xor     a7, a7, t1
    xor     a7, a7, a5
    xor     a7, a7, a6
    sd      a7, 280(sp)
    xor     a7, a2, s6
    xor     a7, a7, s2
    xor     a7, a7, t5
    xor     a7, a7, s3
    xor     a7, a7, t6
    xor     a7, a7, a5
    xor     a7, a7, t2
    xor     a7, a7, a1
    sd      a7, 288(sp)
    ld      a7, 96(sp)
    sd      a7, 0(a0)
    ld      a7, 104(sp)
    sd      a7, 8(a0)
    ld      a7, 112(sp)
    sd      a7, 16(a0)
    ld      a7, 120(sp)
    sd      a7, 24(a0)
    ld      a7, 128(sp)
    sd      a7, 32(a0)
    ld      a7, 136(sp)
    sd      a7, 40(a0)
    ld      a7, 144(sp)
    sd      a7, 48(a0)
    ld      a7, 152(sp)
    sd      a7, 56(a0)
    ld      a7, 160(sp)
    sd      a7, 64(a0)
    ld      a7, 168(sp)
    sd      a7, 72(a0)
    ld      a7, 176(sp)
    sd      a7, 80(a0)
    ld      a7, 184(sp)
    sd      a7, 88(a0)
    ld      a7, 192(sp)
    sd      a7, 96(a0)
    ld      a7, 200(sp)
    sd      a7, 104(a0)
    ld      a7, 208(sp)
    sd      a7, 112(a0)
    ld      a7, 216(sp)
    sd      a7, 120(a0)
    ld      a7, 224(sp)
    sd      a7, 128(a0)
    ld      a7, 232(sp)
    sd      a7, 136(a0)
    ld      a7, 240(sp)
    sd      a7, 144(a0)
    ld      a7, 248(sp)
    sd      a7, 152(a0)
    ld      a7, 256(sp)
    sd      a7, 160(a0)
    ld      a7, 264(sp)
    sd      a7, 168(a0)
    ld      a7, 272(sp)
    sd      a7, 176(a0)
    ld      a7, 280(sp)
    sd      a7, 184(a0)
    ld      a7, 288(sp)
    sd      a7, 192(a0)
    ld      s0, 0(sp)
    ld      s1, 8(sp)
    ld      s2, 16(sp)
    ld      s3, 24(sp)
    ld      s4, 32(sp)
    ld      s5, 40(sp)
    ld      s6, 48(sp)
    ld      s7, 56(sp)
    ld      s8, 64(sp)
    ld      s9, 72(sp)
    ld      s10, 80(sp)
    ld      s11, 88(sp)
    addi    sp, sp, 304
    ret
.size pqf_afs_mds, .-pqf_afs_mds
