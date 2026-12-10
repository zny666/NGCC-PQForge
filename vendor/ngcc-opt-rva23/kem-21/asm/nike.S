/* MAMBA-NIKE uint16-mod-2^16 Toom-Cook-4 RVV kernels (SpacemiT K3, VLEN=256).
 * Port of the verified AArch64 nike_mul.S algebra. q=2^13 divides 2^16 so all
 * add/sub/shl wrap mod 2^16 (e16); Toom divisions become multiplies by the odd
 * inverses mod 2^16 (3^-1=43691, 9^-1=36409, 15^-1=61167) using plain e16 vmul,
 * which keeps exactly the low 16 bits.
 *
 * Evaluation order: inf, 2, 1, -1, 1/2, -1/2, 0 (the 1/2 points carry the
 * usual factor 8).  With C0..C6 the product coefficients in y=x^k:
 *   C6=p0, C0=p6
 *   h1=(p2-p3)/2      = C1+C3+C5
 *   g1=(p2+p3)/2-C0-C6 = C2+C4
 *   g2=(p4+p5)/2-64C0-C6 = 16C2+4C4
 *   C2=(g2-4g1)/12, C4=g1-C2
 *   h2=(p4-p5)/4      = 16C1+4C3+C5
 *   fh=p1-C0-4C2-16C4-64C6 = 2C1+8C3+32C5
 *   rd=h2-h1 = 15C1+3C3
 *   re=fh-2h1 = 6C3+30C5
 *   C3=(2*(16h1-h2)-re)/18, C1=(rd-3C3)/15, C5=h1-C1-C3
 * Each /2 loses one known bit, so the values stay correct modulo 2^13 after
 * the /12, /18 and /15 steps -- exactly what the final `& (q-1)` needs.  No
 * intermediate masking is required: bits >=13 never feed a right shift and
 * are discarded by the fold.
 */
.text
.balign 4
.globl pqf_nike_eval7
.type pqf_nike_eval7, @function
/* a0=dst(7k), a1=src(4k), a2=k. order: inf,2,1,-1,1/2,-1/2,0 */
pqf_nike_eval7:
    addi sp, sp, -96
    sd s0,0(sp); sd s1,8(sp); sd s2,16(sp); sd s3,24(sp)
    sd s4,32(sp); sd s5,40(sp); sd s6,48(sp); sd s7,56(sp)
    sd s8,64(sp); sd s9,72(sp); sd s10,80(sp)
    slli t0, a2, 1
    mv s0, a1; add s1,s0,t0; add s2,s1,t0; add s3,s2,t0
    mv s4, a0; add s5,s4,t0; add s6,s5,t0; add s7,s6,t0
    add s8,s7,t0; add s9,s8,t0; add s10,s9,t0
    mv t1, a2
.Lev_loop:
    vsetvli t3, t1, e16, m1, ta, ma
    vle16.v v0,(s0); vle16.v v1,(s1); vle16.v v2,(s2); vle16.v v3,(s3)
    vse16.v v3,(s4)                       /* inf = a3 */
    vsll.vi v4,v3,3; vsll.vi v5,v2,2; vadd.vv v4,v4,v5
    vsll.vi v5,v1,1; vadd.vv v4,v4,v5; vadd.vv v4,v4,v0
    vse16.v v4,(s5)                       /* 2 */
    vadd.vv v4,v0,v2; vadd.vv v5,v1,v3
    vadd.vv v6,v4,v5; vse16.v v6,(s6)     /* 1 */
    vsub.vv v7,v4,v5; vse16.v v7,(s7)     /* -1 */
    vsll.vi v4,v0,3; vsll.vi v5,v1,2; vadd.vv v4,v4,v5
    vsll.vi v5,v2,1; vadd.vv v4,v4,v5; vadd.vv v4,v4,v3
    vse16.v v4,(s8)                       /* 1/2 */
    vsll.vi v6,v0,3; vsll.vi v7,v1,2; vsub.vv v6,v6,v7
    vsll.vi v7,v2,1; vadd.vv v6,v6,v7; vsub.vv v6,v6,v3
    vse16.v v6,(s9)                       /* -1/2 */
    vse16.v v0,(s10)                      /* 0 */
    slli t4,t3,1
    add s0,s0,t4; add s1,s1,t4; add s2,s2,t4; add s3,s3,t4
    add s4,s4,t4; add s5,s5,t4; add s6,s6,t4; add s7,s7,t4
    add s8,s8,t4; add s9,s9,t4; add s10,s10,t4
    sub t1,t1,t3
    bnez t1,.Lev_loop
    ld s0,0(sp); ld s1,8(sp); ld s2,16(sp); ld s3,24(sp)
    ld s4,32(sp); ld s5,40(sp); ld s6,48(sp); ld s7,56(sp)
    ld s8,64(sp); ld s9,72(sp); ld s10,80(sp)
    addi sp,sp,96
    ret
.size pqf_nike_eval7, .-pqf_nike_eval7

.balign 4
.globl pqf_nike_conv64_acc
.type pqf_nike_conv64_acc, @function
/* a0=out(128,pre-zeroed), a1=a(64), a2=b(64). schoolbook mod 2^16 accumulate */
pqf_nike_conv64_acc:
    li t0, 64
    vsetvli zero, t0, e16, m4, ta, ma
    vle16.v v8, (a2)            /* b[0..63] */
    mv t0, zero
.Lcv_i:
    li t1, 64
    bge t0, t1, .Lcv_done
    slli t2, t0, 1
    add t2, a1, t2
    lhu t3, 0(t2)             /* ai */
    slli t2, t0, 1
    add t2, a0, t2            /* &out[i] */
    vmul.vx v12, v8, t3
    vle16.v v16, (t2)
    vadd.vv v16, v16, v12
    vse16.v v16, (t2)
    addi t0, t0, 1
    j .Lcv_i
.Lcv_done:
    ret
.size pqf_nike_conv64_acc, .-pqf_nike_conv64_acc

.balign 4
.globl pqf_nike_conv64
.type pqf_nike_conv64, @function
pqf_nike_conv64:
    addi sp,sp,-16
    sd ra,0(sp)
    li a3, 128
    slli a3,a3,1
    mv a4,a0
    mv a5,a1
    mv a6,a2
    /* memset out 0 */
    li t0,128
    vsetvli zero,t0,e16,m4,ta,ma
    vmv.v.i v16,0
    vse16.v v16,(a4)
    addi a4,a4,128
    vmv.v.i v16,0
    vse16.v v16,(a4)
    mv a1,a5
    mv a2,a6
    call pqf_nike_conv64_acc
    ld ra,0(sp)
    addi sp,sp,16
    ret
.size pqf_nike_conv64, .-pqf_nike_conv64

.balign 4
.globl pqf_nike_conv32
.type pqf_nike_conv32, @function
pqf_nike_conv32:
    li t0,64
    vsetvli zero,t0,e16,m4,ta,ma
    vmv.v.i v16,0
    vse16.v v16,(a0)
    li t0,32
    vsetvli zero,t0,e16,m2,ta,ma
    vle16.v v8,(a2)
    mv t0,zero
.Lc32_i:
    li t1,32
    bge t0,t1,.Lc32_done
    slli t2,t0,1
    add t2,a1,t2
    lhu t3,0(t2)
    slli t2,t0,1
    add t2,a0,t2
    vmul.vx v12,v8,t3
    vle16.v v16,(t2)
    vadd.vv v16,v16,v12
    vse16.v v16,(t2)
    addi t0,t0,1
    j .Lc32_i
.Lc32_done:
    ret
.size pqf_nike_conv32, .-pqf_nike_conv32

.balign 4
.globl pqf_nike_interp7
.type pqf_nike_interp7, @function
/* a0=out(8k, accumulate), a1=pe(7 x 2k), a2=k.  Interpolation index runs over
 * 2k, and out[i+j*k] overlaps between j, so this accumulates. */
pqf_nike_interp7:
    addi sp, sp, -96
    sd s0,0(sp); sd s1,8(sp); sd s2,16(sp); sd s3,24(sp)
    sd s4,32(sp); sd s5,40(sp); sd s6,48(sp); sd s7,56(sp)
    sd s8,64(sp); sd s9,72(sp); sd s10,80(sp); sd s11,88(sp)
    li t0, 43691                  /* 3^-1  mod 2^16 */
    li t1, 36409                  /* 9^-1  mod 2^16 */
    li t2, 61167                  /* 15^-1 mod 2^16 */
    li t4, 3
    slli t5, a2, 2                /* pe point stride = 4k bytes */
    mv s0, a1
    add s1,s0,t5; add s2,s1,t5; add s3,s2,t5
    add s4,s3,t5; add s5,s4,t5; add s6,s5,t5
    slli t6, a2, 1                /* out block stride = 2k bytes */
    mv s7, a0
    add s8,s7,t6; add s9,s8,t6; add s10,s9,t6; add s11,s10,t6
    add a3,s11,t6; add a4,a3,t6
    slli a5, a2, 1                /* L = 2k */
.Lip_loop:
    vsetvli a6, a5, e16, m2, ta, ma
    vle16.v v24,(s2); vle16.v v26,(s3)
    vadd.vv v16,v24,v26; vsrl.vi v16,v16,1     /* even1 */
    vsub.vv v6,v24,v26;  vsrl.vi v6,v6,1       /* h1 */
    vle16.v v2,(s6)                            /* C0 */
    vle16.v v4,(s0)                            /* C6 */
    vsub.vv v8,v16,v2; vsub.vv v8,v8,v4        /* g1 */
    vle16.v v24,(s4); vle16.v v26,(s5)
    vadd.vv v10,v24,v26; vsrl.vi v10,v10,1     /* even2 */
    vsub.vv v12,v24,v26; vsrl.vi v12,v12,1     /* odd2 */
    vsll.vi v16,v2,6
    vsub.vv v10,v10,v16; vsub.vv v10,v10,v4    /* g2 */
    vsll.vi v16,v8,2
    vsub.vv v10,v10,v16; vsrl.vi v10,v10,2     /* (g2-4g1)/4 */
    vmul.vx v10,v10,t0                         /* C2 */
    vsub.vv v8,v8,v10                          /* C4 */
    vsrl.vi v12,v12,1                          /* h2 */
    vle16.v v0,(s1)
    vsll.vi v16,v10,2; vsub.vv v0,v0,v16
    vsll.vi v16,v8,4;  vsub.vv v0,v0,v16
    vsll.vi v16,v4,6;  vsub.vv v0,v0,v16
    vsub.vv v0,v0,v2                           /* fh */
    vsub.vv v14,v12,v6                         /* rd */
    vsll.vi v16,v6,1;  vsub.vv v0,v0,v16       /* re */
    vsll.vi v16,v6,4;  vsub.vv v16,v16,v12     /* 16h1-h2 */
    vsll.vi v16,v16,1; vsub.vv v0,v16,v0       /* 18*C3 */
    vsrl.vi v0,v0,1
    vmul.vx v18,v0,t1                          /* C3 */
    vmul.vx v16,v18,t4
    vsub.vv v16,v14,v16                        /* 15*C1 */
    vmul.vx v20,v16,t2                         /* C1 */
    vsub.vv v22,v6,v20; vsub.vv v22,v22,v18    /* C5 */
    vle16.v v24,(s7);  vadd.vv v24,v24,v2;  vse16.v v24,(s7)
    vle16.v v24,(s8);  vadd.vv v24,v24,v20; vse16.v v24,(s8)
    vle16.v v24,(s9);  vadd.vv v24,v24,v10; vse16.v v24,(s9)
    vle16.v v24,(s10); vadd.vv v24,v24,v18; vse16.v v24,(s10)
    vle16.v v24,(s11); vadd.vv v24,v24,v8;  vse16.v v24,(s11)
    vle16.v v24,(a3);  vadd.vv v24,v24,v22; vse16.v v24,(a3)
    vle16.v v24,(a4);  vadd.vv v24,v24,v4;  vse16.v v24,(a4)
    slli a7, a6, 1
    add s0,s0,a7; add s1,s1,a7; add s2,s2,a7; add s3,s3,a7
    add s4,s4,a7; add s5,s5,a7; add s6,s6,a7
    add s7,s7,a7; add s8,s8,a7; add s9,s9,a7; add s10,s10,a7
    add s11,s11,a7; add a3,a3,a7; add a4,a4,a7
    sub a5,a5,a6
    bnez a5,.Lip_loop
    ld s0,0(sp); ld s1,8(sp); ld s2,16(sp); ld s3,24(sp)
    ld s4,32(sp); ld s5,40(sp); ld s6,48(sp); ld s7,56(sp)
    ld s8,64(sp); ld s9,72(sp); ld s10,80(sp); ld s11,88(sp)
    addi sp,sp,96
    ret
.size pqf_nike_interp7, .-pqf_nike_interp7
.section .note.GNU-stack,"",@progbits