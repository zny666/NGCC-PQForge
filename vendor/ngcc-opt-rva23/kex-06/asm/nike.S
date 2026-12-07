/* MAMBA-NIKE uint16-mod-2^16 Toom-Cook-4 RVV kernels (SpacemiT K3, VLEN=256).
 * Port of the verified AArch64 nike_mul.S algebra. q=2^13 divides 2^16 so all
 * add/sub/shl wrap mod 2^16 (e16); Toom divisions use odd inverses mod 2^16
 * (3^-1=43691, 9^-1=36409, 15^-1=61167) via widening e32 mul + narrow. */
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
.section .note.GNU-stack,"",@progbits