/* DOVE GF(256) vector ops RVV (K3, VLEN=256). poly 0x11b. e8 m4 mask-based, e8 shift truncates bit7. Requires v. */
.text
/* pqf_gf256v_madd(accu,a,b,n): a0=accu,a1=a,a2=b,a3=n */
.globl pqf_gf256v_madd
.type pqf_gf256v_madd, @function
pqf_gf256v_madd:
    mv      t0, a0
    mv      t1, a1
    mv      t2, a3
    li      t5, 0x80
    li      t6, 1
    li      a4, 7
    li      a5, 0x1b
    beqz    t2, Lpqf_gf256v_madd_done
Lpqf_gf256v_madd_loop:
    vsetvli t3, t2, e8, m4, ta, ma
    vle8.v  v8, (t1)
    vle8.v  v12, (t0)
    andi    t4, a2, 1
    neg     t4, t4
    vand.vx v16, v8, t4
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a2, 1
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a2, 2
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a2, 3
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a2, 4
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a2, 5
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a2, 6
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a2, 7
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vse8.v  v12, (t0)
    add     t0, t0, t3
    add     t1, t1, t3
    sub     t2, t2, t3
    bnez    t2, Lpqf_gf256v_madd_loop
Lpqf_gf256v_madd_done:
    ret
.size pqf_gf256v_madd, .-pqf_gf256v_madd

/* pqf_gf256v_mul_scalar(a,b,n): a0=a,a1=b,a2=n */
.globl pqf_gf256v_mul_scalar
.type pqf_gf256v_mul_scalar, @function
pqf_gf256v_mul_scalar:
    mv      t0, a0
    mv      t2, a2
    mv      a3, a1
    li      t5, 0x80
    li      t6, 1
    li      a4, 7
    li      a5, 0x1b
    beqz    t2, Lpqf_gf256v_mul_scalar_done
Lpqf_gf256v_mul_scalar_loop:
    vsetvli t3, t2, e8, m4, ta, ma
    vle8.v  v8, (t0)
    andi    t4, a3, 1
    neg     t4, t4
    vand.vx v16, v8, t4
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a3, 1
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a3, 2
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a3, 3
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a3, 4
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a3, 5
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a3, 6
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vand.vx v20, v8, t5       /* msb = a&0x80 */
    vsll.vx v8, v8, t6        /* a<<1 (e8 drops bit7) */
    vsra.vx v20, v20, a4      /* msb>>7 -> 0/0xff */
    vand.vx v20, v20, a5      /* &0x1b */
    vxor.vv v8, v8, v20       /* a ^= reduce */
    srli    t4, a3, 7
    andi    t4, t4, 1
    neg     t4, t4
    vand.vx v24, v8, t4
    vxor.vv v16, v16, v24
    vse8.v  v16, (t0)
    add     t0, t0, t3
    sub     t2, t2, t3
    bnez    t2, Lpqf_gf256v_mul_scalar_loop
Lpqf_gf256v_mul_scalar_done:
    ret
.size pqf_gf256v_mul_scalar, .-pqf_gf256v_mul_scalar
