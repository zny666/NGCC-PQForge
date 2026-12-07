/* TSUOV four uint8 dot products -> uint32 sums, RVV.
 * sums[0]=a0·b0, [1]=a1·b1, [2]=a0·b1, [3]=a1·b0 (values < q=31, chunk<=32
 * so u16 chunk sums < 32*30*30 < 65536, accumulated into u32 scalars).
 * ABI: a0=a0vec, a1=a1vec, a2=b0vec, a3=b1vec, a4=len, a5=sums[4]. */
.text
.balign 4
.globl pqf_tsuov_dot4
.type pqf_tsuov_dot4, @function
pqf_tsuov_dot4:
    sw zero, 0(a5); sw zero, 4(a5); sw zero, 8(a5); sw zero, 12(a5)
    li t0, 0                    /* k offset */
    vsetivli zero, 1, e32, m1, ta, ma
    vmv.v.i v24, 0              /* zero for reduction */
.Ltd_chunk:
    sub t1, a4, t0
    vsetvli t2, t1, e8, m1, ta, ma
    add t3, a0, t0; vle8.v v1, (t3)
    add t3, a1, t0; vle8.v v2, (t3)
    add t3, a2, t0; vle8.v v3, (t3)
    add t3, a3, t0; vle8.v v4, (t3)
    vwmulu.vv v8, v1, v3        /* a0*b0 u16 m2 */
    vwmulu.vv v12, v2, v4       /* a1*b1 */
    vwmulu.vv v16, v1, v4       /* a0*b1 */
    vwmulu.vv v20, v2, v3       /* a1*b0 */
    vsetvli zero, t2, e16, m2, ta, ma
    vredsum.vs v25, v8, v24
    vmv.x.s t3, v25; lw t4, 0(a5); add t3, t3, t4; sw t3, 0(a5)
    vredsum.vs v25, v12, v24
    vmv.x.s t3, v25; lw t4, 4(a5); add t3, t3, t4; sw t3, 4(a5)
    vredsum.vs v25, v16, v24
    vmv.x.s t3, v25; lw t4, 8(a5); add t3, t3, t4; sw t3, 8(a5)
    vredsum.vs v25, v20, v24
    vmv.x.s t3, v25; lw t4, 12(a5); add t3, t3, t4; sw t3, 12(a5)
    add t0, t0, t2
    blt t0, a4, .Ltd_chunk
    ret
.size pqf_tsuov_dot4, .-pqf_tsuov_dot4
.section .note.GNU-stack,"",@progbits
