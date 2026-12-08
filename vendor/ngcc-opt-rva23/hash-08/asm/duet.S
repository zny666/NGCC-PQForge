/* Duet permutation1920 RVV (K3, VLEN=256).
 * state1920_t = uint64[6][5] col-major (col stride 40 bytes).
 * sb: bitsliced 5-bit S-box, 6 independent columns (e64 m2 vl=6).
 * l64: per-word rotl triple, 30 words (e64 m8 vl=30, vror.vv).
 * Requires v + zvbb. */

.text
/* pqf_duet_sb(state, ncols): bitsliced S-box across ncols columns.
 * a0 = state, a1 = ncols (3 or 6). */
.globl pqf_duet_sb
.type pqf_duet_sb, @function
pqf_duet_sb:
    vsetvli zero, a1, e64, m2, ta, ma
    li      t6, 40            /* col stride */
    /* x0..x4 = state[*][0..4] -> v8,v10,v12,v14,v16 */
    vlse64.v v8, (a0), t6
    addi    a2, a0, 8
    vlse64.v v10, (a2), t6
    addi    a2, a0, 16
    vlse64.v v12, (a2), t6
    addi    a2, a0, 24
    vlse64.v v14, (a2), t6
    addi    a2, a0, 32
    vlse64.v v16, (a2), t6
    /* out0 = ~((x0^(x3&x4)) ^ ((x2&x4)^(x2&x3)) ... ) */
    vand.vv v18, v14, v16     /* t0 = x3&x4 */
    vxor.vv v20, v8, v18      /* t7 = x0^t0 */
    vand.vv v22, v12, v16     /* t1 = x2&x4 */
    vand.vv v24, v12, v14     /* t2 = x2&x3 */
    vxor.vv v22, v22, v24     /* t8 */
    vxor.vv v20, v20, v22     /* t11 */
    vand.vv v22, v10, v16     /* t3 = x1&x4 */
    vand.vv v24, v10, v12     /* t4 = x1&x2 */
    vxor.vv v22, v22, v24     /* t9 */
    vand.vv v24, v8, v10      /* t5 = x0&x1 */
    vxor.vv v26, v16, v12     /* t6 = x4^x2 */
    vxor.vv v24, v24, v26     /* t10 */
    vxor.vv v22, v22, v24     /* t12 */
    vxor.vv v20, v20, v22     /* t13 */
    vxor.vi v20, v20, -1      /* t14 = ~t13 */
    vsse64.v v20, (a0), t6    /* state[*][0] */
    /* out1 */
    vxor.vv v18, v14, v12     /* t17 = x3^x2 */
    vand.vv v20, v12, v16     /* t1 */
    vxor.vv v22, v8, v20      /* t18 = x0^t1 */
    vxor.vv v18, v18, v22     /* t21 */
    vand.vv v20, v12, v14     /* t2 */
    vand.vv v22, v10, v14     /* t15 = x1&x3 */
    vxor.vv v20, v20, v22     /* t19 */
    vand.vv v22, v10, v12     /* t4 */
    vand.vv v24, v8, v12      /* t16 = x0&x2 */
    vxor.vv v22, v22, v24     /* t20 */
    vxor.vv v20, v20, v22     /* t22 */
    vxor.vv v18, v18, v20     /* t23 */
    vxor.vi v18, v18, -1      /* t24 */
    addi    a2, a0, 8
    vsse64.v v18, (a2), t6    /* state[*][1] */
    /* out2 */
    vxor.vv v18, v12, v8      /* t26 = x2^x0 */
    vand.vv v20, v14, v16     /* t0 */
    vand.vv v22, v12, v16     /* t1 */
    vxor.vv v20, v20, v22     /* t27 */
    vxor.vv v18, v18, v20     /* t31 */
    vand.vv v20, v10, v16     /* t3 */
    vand.vv v22, v10, v14     /* t15 */
    vxor.vv v20, v20, v22     /* t28 */
    vand.vv v22, v10, v12     /* t4 */
    vand.vv v24, v8, v16      /* t25 = x0&x4 */
    vxor.vv v22, v22, v24     /* t29 */
    vxor.vv v20, v20, v22     /* t32 */
    vand.vv v22, v8, v12      /* t16 */
    vand.vv v24, v8, v10      /* t5 */
    vxor.vv v22, v22, v24     /* t30 */
    vxor.vv v18, v18, v22     /* t33 */
    vxor.vv v18, v18, v20     /* t34 */
    addi    a2, a0, 16
    vsse64.v v18, (a2), t6    /* state[*][2] */
    /* out3 */
    vxor.vv v18, v16, v14     /* t36 = x4^x3 */
    vxor.vv v20, v10, v8      /* t37 = x1^x0 */
    vxor.vv v18, v18, v20     /* t40 */
    vand.vv v20, v10, v12     /* t4 */
    vand.vv v22, v8, v14      /* t35 = x0&x3 */
    vxor.vv v20, v20, v22     /* t38 */
    vand.vv v22, v8, v12      /* t16 */
    vand.vv v24, v8, v10      /* t5 */
    vxor.vv v22, v22, v24     /* t39 */
    vxor.vv v20, v20, v22     /* t41 */
    vxor.vv v18, v18, v20     /* t42 */
    vxor.vi v18, v18, -1      /* t43 */
    addi    a2, a0, 24
    vsse64.v v18, (a2), t6    /* state[*][3] */
    /* out4 */
    vxor.vv v18, v10, v8      /* t45 = x1^x0 */
    vand.vv v20, v10, v16     /* t3 */
    vand.vv v22, v10, v14     /* t15 */
    vxor.vv v20, v20, v22     /* t46 */
    vxor.vv v18, v18, v20     /* t49 */
    vand.vv v20, v10, v12     /* t4 */
    vand.vv v22, v8, v16      /* t25 */
    vxor.vv v20, v20, v22     /* t47 */
    vand.vv v22, v8, v10      /* t5 */
    vxor.vv v24, v16, v12     /* t44 = x4^x2 */
    vxor.vv v22, v22, v24     /* t48 */
    vxor.vv v20, v20, v22     /* t50 */
    vxor.vv v18, v18, v20     /* t51 */
    addi    a2, a0, 32
    vsse64.v v18, (a2), t6    /* state[*][4] */
    ret
.size pqf_duet_sb, .-pqf_duet_sb

/* pqf_duet_l64(state, nwords): per-word rotl(i)^rotl(i+21)^rotl(i+43).
 * a0 = state, a1 = nwords (15 or 30), e64 m4 loop, zvbb vror.vv. */
.globl pqf_duet_l64
.type pqf_duet_l64, @function
pqf_duet_l64:
    mv      t0, a1
    la      t1, duet_s0
    la      t2, duet_s21
    la      t3, duet_s43
    mv      a2, a0
Ll64:
    vsetvli t4, t0, e64, m4, ta, ma
    vle64.v v8, (a2)
    vle64.v v12, (t1)
    vror.vv v16, v8, v12      /* rotl(word, i) */
    vle64.v v12, (t2)
    vror.vv v20, v8, v12      /* rotl(word, i+21) */
    vxor.vv v16, v16, v20
    vle64.v v12, (t3)
    vror.vv v20, v8, v12      /* rotl(word, i+43) */
    vxor.vv v16, v16, v20
    vse64.v v16, (a2)
    slli    t5, t4, 3
    add     a2, a2, t5
    add     t1, t1, t5
    add     t2, t2, t5
    add     t3, t3, t5
    sub     t0, t0, t4
    bnez    t0, Ll64
    ret
.size pqf_duet_l64, .-pqf_duet_l64


.section .rodata
.align 3
duet_s0:
    .quad 0,63,62,61,60,59,58,57,56,55,54,53,52,51,50,49,48,47,46,45,44,43,42,41,40,39,38,37,36,35
duet_s21:
    .quad 43,42,41,40,39,38,37,36,35,34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14
duet_s43:
    .quad 21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0,63,62,61,60,59,58,57,56