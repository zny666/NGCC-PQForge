/* UVW GF(p) row operations RVV (K3, VLEN=256). gf_elem_t = uint16, q<=1709.
 * Barrett mod-q via u64 widen. e16 m2 (vl=16) -> e32 m4 -> e64 m8.
 * Requires v. */

.text
/* pqf_uvw_row_sub_mul(dst, src, factor, n, q, M):
 * dst[c] = (dst[c] - factor*src[c] mod q) mod q.
 * a0=dst(u16*),a1=src(u16*),a2=factor,a3=n,a4=q,a5=M=floor(2^32/q) */
.globl pqf_uvw_row_sub_mul
.type pqf_uvw_row_sub_mul, @function
pqf_uvw_row_sub_mul:
    mv      t0, a0
    mv      t1, a1
    mv      t2, a3
    li      t5, 32
    beqz    t2, Lrs_done
Lrs_loop:
    vsetvli t3, t2, e16, m2, ta, ma
    vle16.v v8, (t1)              /* src u16 m2 */
    vsetvli zero, t3, e32, m4, ta, ma
    vzext.vf2 v12, v8             /* u32 m4 */
    vwmulu.vx v16, v12, a2        /* u64 product m8 */
    vsetvli zero, t3, e64, m8, ta, ma
    vmul.vx v24, v16, a5          /* product*M */
    vsrl.vx v24, v24, t5          /* quotient */
    vmul.vx v24, v24, a4          /* quotient*q */
    vsub.vv v16, v16, v24         /* remainder */
    vmsgeu.vx v0, v16, a4
    vsub.vx v16, v16, a4, v0.t    /* remainder %= q */
    vsetvli zero, t3, e32, m4, ta, ma
    vnsrl.wx v12, v16, zero       /* u32 m4 */
    vsetvli zero, t3, e16, m2, ta, ma
    vnsrl.wx v8, v12, zero        /* remainder u16 m2 */
    vle16.v v10, (t0)             /* dst u16 */
    vmsltu.vv v0, v10, v8         /* dst < rem ? */
    vadd.vx v10, v10, a4, v0.t    /* +q where underflow */
    vsub.vv v10, v10, v8          /* dst - rem */
    vse16.v v10, (t0)
    slli    t4, t3, 1
    add     t0, t0, t4
    add     t1, t1, t4
    sub     t2, t2, t3
    bnez    t2, Lrs_loop
Lrs_done:
    ret
.size pqf_uvw_row_sub_mul, .-pqf_uvw_row_sub_mul

/* pqf_uvw_scale_row(dst, scale, n, q, M): dst[c] = dst[c]*scale mod q.
 * a0=dst,a1=scale,a2=n,a3=q,a4=M */
.globl pqf_uvw_scale_row
.type pqf_uvw_scale_row, @function
pqf_uvw_scale_row:
    mv      t0, a0
    mv      t2, a2
    li      t5, 32
    beqz    t2, Lsc_done
Lsc_loop:
    vsetvli t3, t2, e16, m2, ta, ma
    vle16.v v8, (t0)
    vsetvli zero, t3, e32, m4, ta, ma
    vzext.vf2 v12, v8
    vwmulu.vx v16, v12, a1        /* u64 product */
    vsetvli zero, t3, e64, m8, ta, ma
    vmul.vx v24, v16, a4          /* product*M */
    vsrl.vx v24, v24, t5
    vmul.vx v24, v24, a3          /* quotient*q */
    vsub.vv v16, v16, v24
    vmsgeu.vx v0, v16, a3
    vsub.vx v16, v16, a3, v0.t
    vsetvli zero, t3, e32, m4, ta, ma
    vnsrl.wx v12, v16, zero
    vsetvli zero, t3, e16, m2, ta, ma
    vnsrl.wx v8, v12, zero
    vse16.v v8, (t0)
    slli    t4, t3, 1
    add     t0, t0, t4
    sub     t2, t2, t3
    bnez    t2, Lsc_loop
Lsc_done:
    ret
.size pqf_uvw_scale_row, .-pqf_uvw_scale_row