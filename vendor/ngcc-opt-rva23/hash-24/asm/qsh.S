/* QuantaSylva RVV kernels (generated). ARX quarter-round + plane vrgather. */
.text
.balign 4
.globl pqf_qsh_galong64
.type pqf_qsh_galong64, @function
pqf_qsh_galong64:
    vsetivli zero, 16, e64, m4, ta, ma
    beqz a1, .Lax0_64
    li t0, 32
    addi t1, a0, 0
    vlse64.v v8, (t1), t0
    addi t1, a0, 8
    vlse64.v v12, (t1), t0
    addi t1, a0, 16
    vlse64.v v16, (t1), t0
    addi t1, a0, 24
    vlse64.v v20, (t1), t0
    vror.vi v24, v12, 63
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 32
    vror.vi v24, v20, 33
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 36
    vmv.v.v v24, v12
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 48
    vror.vi v24, v20, 48
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 49
    addi t1, a0, 0
    vsse64.v v8, (t1), t0
    addi t1, a0, 8
    vsse64.v v12, (t1), t0
    addi t1, a0, 16
    vsse64.v v16, (t1), t0
    addi t1, a0, 24
    vsse64.v v20, (t1), t0
    ret
    .Lax0_64:
    addi t1, a0, 0
    vle64.v v8, (t1)
    addi t1, a0, 128
    vle64.v v12, (t1)
    addi t1, a0, 256
    vle64.v v16, (t1)
    addi t1, a0, 384
    vle64.v v20, (t1)
    vror.vi v24, v12, 63
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 32
    vror.vi v24, v20, 33
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 36
    vmv.v.v v24, v12
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 48
    vror.vi v24, v20, 48
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 49
    addi t1, a0, 0
    vse64.v v8, (t1)
    addi t1, a0, 128
    vse64.v v12, (t1)
    addi t1, a0, 256
    vse64.v v16, (t1)
    addi t1, a0, 384
    vse64.v v20, (t1)
    ret
.size pqf_qsh_galong64, .-pqf_qsh_galong64
.globl pqf_qsh_galong32
.type pqf_qsh_galong32, @function
pqf_qsh_galong32:
    li      t0, 16
    vsetvli zero, t0, e32, m2, ta, ma
    beqz    a1, .Lax0_32
    li      t0, 32
    vlse32.v v8, (a0), t0
    addi    t1, a0, 8
    vlse32.v v12, (t1), t0
    addi    t1, a0, 16
    vlse32.v v16, (t1), t0
    addi    t1, a0, 24
    vlse32.v v20, (t1), t0
    vror.vi v24, v12, 31      /* rotl1 */
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 16      /* rotl16 */
    vror.vi v24, v20, 17      /* rotl15 */
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 20      /* rotl12 */
    vadd.vv v8, v8, v12
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 24      /* rotl8 */
    vror.vi v24, v20, 24      /* rotl8 */
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 25      /* rotl7 */
    li      t0, 32
    vsse32.v v8, (a0), t0
    addi    t1, a0, 8
    vsse32.v v12, (t1), t0
    addi    t1, a0, 16
    vsse32.v v16, (t1), t0
    addi    t1, a0, 24
    vsse32.v v20, (t1), t0
    ret
.Lax0_32:
    li      t0, 8
    vlse32.v v8, (a0), t0
    addi    t1, a0, 128
    vlse32.v v12, (t1), t0
    addi    t1, a0, 256
    vlse32.v v16, (t1), t0
    addi    t1, a0, 384
    vlse32.v v20, (t1), t0
    vror.vi v24, v12, 31      /* rotl1 */
    vadd.vv v8, v8, v24
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 16      /* rotl16 */
    vror.vi v24, v20, 17      /* rotl15 */
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 20      /* rotl12 */
    vadd.vv v8, v8, v12
    vxor.vv v20, v20, v8
    vror.vi v20, v20, 24      /* rotl8 */
    vror.vi v24, v20, 24      /* rotl8 */
    vadd.vv v16, v16, v24
    vxor.vv v12, v12, v16
    vror.vi v12, v12, 25      /* rotl7 */
    li      t0, 8
    vsse32.v v8, (a0), t0
    addi    t1, a0, 128
    vsse32.v v12, (t1), t0
    addi    t1, a0, 256
    vsse32.v v16, (t1), t0
    addi    t1, a0, 384
    vsse32.v v20, (t1), t0
    ret
.size pqf_qsh_galong32, .-pqf_qsh_galong32
.globl pqf_qsh_plane
.type pqf_qsh_plane, @function
pqf_qsh_plane:
    /* a0=s, a1=dir, a2=plane, a3=index table (uint64[64]) */
    /* e64 m8 VLMAX=32 at VLEN=256; the plane permutation preserves the
     * low/high 32-word halves, so gather each half separately. */
    li t0, 32
    vsetvli zero, t0, e64, m8, ta, ma
    vle64.v v16, (a0)
    vle64.v v24, (a3)
    vrgather.vv v8, v16, v24
    vse64.v v8, (a0)
    addi t1, a0, 256
    addi t2, a3, 256
    vle64.v v16, (t1)
    vle64.v v24, (t2)
    li t3, 32
    vsub.vx v24, v24, t3
    vrgather.vv v8, v16, v24
    vse64.v v8, (t1)
    ret
.size pqf_qsh_plane, .-pqf_qsh_plane
.globl pqf_qsh_plane_0
.type pqf_qsh_plane_0, @function
pqf_qsh_plane_0:
    ld      t0, 128(a0)
    ld      t1, 136(a0)
    ld      t2, 144(a0)
    ld      t3, 152(a0)
    sd      t1, 128(a0)
    sd      t2, 136(a0)
    sd      t3, 144(a0)
    sd      t0, 152(a0)
    ld      t0, 160(a0)
    ld      t1, 168(a0)
    ld      t2, 176(a0)
    ld      t3, 184(a0)
    sd      t1, 160(a0)
    sd      t2, 168(a0)
    sd      t3, 176(a0)
    sd      t0, 184(a0)
    ld      t0, 192(a0)
    ld      t1, 200(a0)
    ld      t2, 208(a0)
    ld      t3, 216(a0)
    sd      t1, 192(a0)
    sd      t2, 200(a0)
    sd      t3, 208(a0)
    sd      t0, 216(a0)
    ld      t0, 224(a0)
    ld      t1, 232(a0)
    ld      t2, 240(a0)
    ld      t3, 248(a0)
    sd      t1, 224(a0)
    sd      t2, 232(a0)
    sd      t3, 240(a0)
    sd      t0, 248(a0)
    ld      t0, 256(a0)
    ld      t1, 272(a0)
    sd      t1, 256(a0)
    sd      t0, 272(a0)
    ld      t0, 264(a0)
    ld      t1, 280(a0)
    sd      t1, 264(a0)
    sd      t0, 280(a0)
    ld      t0, 288(a0)
    ld      t1, 304(a0)
    sd      t1, 288(a0)
    sd      t0, 304(a0)
    ld      t0, 296(a0)
    ld      t1, 312(a0)
    sd      t1, 296(a0)
    sd      t0, 312(a0)
    ld      t0, 320(a0)
    ld      t1, 336(a0)
    sd      t1, 320(a0)
    sd      t0, 336(a0)
    ld      t0, 328(a0)
    ld      t1, 344(a0)
    sd      t1, 328(a0)
    sd      t0, 344(a0)
    ld      t0, 352(a0)
    ld      t1, 368(a0)
    sd      t1, 352(a0)
    sd      t0, 368(a0)
    ld      t0, 360(a0)
    ld      t1, 376(a0)
    sd      t1, 360(a0)
    sd      t0, 376(a0)
    ld      t0, 384(a0)
    ld      t1, 408(a0)
    ld      t2, 400(a0)
    ld      t3, 392(a0)
    sd      t1, 384(a0)
    sd      t2, 408(a0)
    sd      t3, 400(a0)
    sd      t0, 392(a0)
    ld      t0, 416(a0)
    ld      t1, 440(a0)
    ld      t2, 432(a0)
    ld      t3, 424(a0)
    sd      t1, 416(a0)
    sd      t2, 440(a0)
    sd      t3, 432(a0)
    sd      t0, 424(a0)
    ld      t0, 448(a0)
    ld      t1, 472(a0)
    ld      t2, 464(a0)
    ld      t3, 456(a0)
    sd      t1, 448(a0)
    sd      t2, 472(a0)
    sd      t3, 464(a0)
    sd      t0, 456(a0)
    ld      t0, 480(a0)
    ld      t1, 504(a0)
    ld      t2, 496(a0)
    ld      t3, 488(a0)
    sd      t1, 480(a0)
    sd      t2, 504(a0)
    sd      t3, 496(a0)
    sd      t0, 488(a0)
    ret
.size pqf_qsh_plane_0, .-pqf_qsh_plane_0
.globl pqf_qsh_plane_1
.type pqf_qsh_plane_1, @function
pqf_qsh_plane_1:
    ld      t0, 8(a0)
    ld      t1, 40(a0)
    ld      t2, 72(a0)
    ld      t3, 104(a0)
    sd      t1, 8(a0)
    sd      t2, 40(a0)
    sd      t3, 72(a0)
    sd      t0, 104(a0)
    ld      t0, 16(a0)
    ld      t1, 80(a0)
    sd      t1, 16(a0)
    sd      t0, 80(a0)
    ld      t0, 24(a0)
    ld      t1, 120(a0)
    ld      t2, 88(a0)
    ld      t3, 56(a0)
    sd      t1, 24(a0)
    sd      t2, 120(a0)
    sd      t3, 88(a0)
    sd      t0, 56(a0)
    ld      t0, 48(a0)
    ld      t1, 112(a0)
    sd      t1, 48(a0)
    sd      t0, 112(a0)
    ld      t0, 136(a0)
    ld      t1, 168(a0)
    ld      t2, 200(a0)
    ld      t3, 232(a0)
    sd      t1, 136(a0)
    sd      t2, 168(a0)
    sd      t3, 200(a0)
    sd      t0, 232(a0)
    ld      t0, 144(a0)
    ld      t1, 208(a0)
    sd      t1, 144(a0)
    sd      t0, 208(a0)
    ld      t0, 152(a0)
    ld      t1, 248(a0)
    ld      t2, 216(a0)
    ld      t3, 184(a0)
    sd      t1, 152(a0)
    sd      t2, 248(a0)
    sd      t3, 216(a0)
    sd      t0, 184(a0)
    ld      t0, 176(a0)
    ld      t1, 240(a0)
    sd      t1, 176(a0)
    sd      t0, 240(a0)
    ld      t0, 264(a0)
    ld      t1, 296(a0)
    ld      t2, 328(a0)
    ld      t3, 360(a0)
    sd      t1, 264(a0)
    sd      t2, 296(a0)
    sd      t3, 328(a0)
    sd      t0, 360(a0)
    ld      t0, 272(a0)
    ld      t1, 336(a0)
    sd      t1, 272(a0)
    sd      t0, 336(a0)
    ld      t0, 280(a0)
    ld      t1, 376(a0)
    ld      t2, 344(a0)
    ld      t3, 312(a0)
    sd      t1, 280(a0)
    sd      t2, 376(a0)
    sd      t3, 344(a0)
    sd      t0, 312(a0)
    ld      t0, 304(a0)
    ld      t1, 368(a0)
    sd      t1, 304(a0)
    sd      t0, 368(a0)
    ld      t0, 392(a0)
    ld      t1, 424(a0)
    ld      t2, 456(a0)
    ld      t3, 488(a0)
    sd      t1, 392(a0)
    sd      t2, 424(a0)
    sd      t3, 456(a0)
    sd      t0, 488(a0)
    ld      t0, 400(a0)
    ld      t1, 464(a0)
    sd      t1, 400(a0)
    sd      t0, 464(a0)
    ld      t0, 408(a0)
    ld      t1, 504(a0)
    ld      t2, 472(a0)
    ld      t3, 440(a0)
    sd      t1, 408(a0)
    sd      t2, 504(a0)
    sd      t3, 472(a0)
    sd      t0, 440(a0)
    ld      t0, 432(a0)
    ld      t1, 496(a0)
    sd      t1, 432(a0)
    sd      t0, 496(a0)
    ret
.size pqf_qsh_plane_1, .-pqf_qsh_plane_1
.globl pqf_qsh_plane_2
.type pqf_qsh_plane_2, @function
pqf_qsh_plane_2:
    ld      t0, 128(a0)
    ld      t1, 152(a0)
    ld      t2, 144(a0)
    ld      t3, 136(a0)
    sd      t1, 128(a0)
    sd      t2, 152(a0)
    sd      t3, 144(a0)
    sd      t0, 136(a0)
    ld      t0, 160(a0)
    ld      t1, 184(a0)
    ld      t2, 176(a0)
    ld      t3, 168(a0)
    sd      t1, 160(a0)
    sd      t2, 184(a0)
    sd      t3, 176(a0)
    sd      t0, 168(a0)
    ld      t0, 192(a0)
    ld      t1, 216(a0)
    ld      t2, 208(a0)
    ld      t3, 200(a0)
    sd      t1, 192(a0)
    sd      t2, 216(a0)
    sd      t3, 208(a0)
    sd      t0, 200(a0)
    ld      t0, 224(a0)
    ld      t1, 248(a0)
    ld      t2, 240(a0)
    ld      t3, 232(a0)
    sd      t1, 224(a0)
    sd      t2, 248(a0)
    sd      t3, 240(a0)
    sd      t0, 232(a0)
    ld      t0, 256(a0)
    ld      t1, 272(a0)
    sd      t1, 256(a0)
    sd      t0, 272(a0)
    ld      t0, 264(a0)
    ld      t1, 280(a0)
    sd      t1, 264(a0)
    sd      t0, 280(a0)
    ld      t0, 288(a0)
    ld      t1, 304(a0)
    sd      t1, 288(a0)
    sd      t0, 304(a0)
    ld      t0, 296(a0)
    ld      t1, 312(a0)
    sd      t1, 296(a0)
    sd      t0, 312(a0)
    ld      t0, 320(a0)
    ld      t1, 336(a0)
    sd      t1, 320(a0)
    sd      t0, 336(a0)
    ld      t0, 328(a0)
    ld      t1, 344(a0)
    sd      t1, 328(a0)
    sd      t0, 344(a0)
    ld      t0, 352(a0)
    ld      t1, 368(a0)
    sd      t1, 352(a0)
    sd      t0, 368(a0)
    ld      t0, 360(a0)
    ld      t1, 376(a0)
    sd      t1, 360(a0)
    sd      t0, 376(a0)
    ld      t0, 384(a0)
    ld      t1, 392(a0)
    ld      t2, 400(a0)
    ld      t3, 408(a0)
    sd      t1, 384(a0)
    sd      t2, 392(a0)
    sd      t3, 400(a0)
    sd      t0, 408(a0)
    ld      t0, 416(a0)
    ld      t1, 424(a0)
    ld      t2, 432(a0)
    ld      t3, 440(a0)
    sd      t1, 416(a0)
    sd      t2, 424(a0)
    sd      t3, 432(a0)
    sd      t0, 440(a0)
    ld      t0, 448(a0)
    ld      t1, 456(a0)
    ld      t2, 464(a0)
    ld      t3, 472(a0)
    sd      t1, 448(a0)
    sd      t2, 456(a0)
    sd      t3, 464(a0)
    sd      t0, 472(a0)
    ld      t0, 480(a0)
    ld      t1, 488(a0)
    ld      t2, 496(a0)
    ld      t3, 504(a0)
    sd      t1, 480(a0)
    sd      t2, 488(a0)
    sd      t3, 496(a0)
    sd      t0, 504(a0)
    ret
.size pqf_qsh_plane_2, .-pqf_qsh_plane_2
.globl pqf_qsh_plane_3
.type pqf_qsh_plane_3, @function
pqf_qsh_plane_3:
    ld      t0, 8(a0)
    ld      t1, 104(a0)
    ld      t2, 72(a0)
    ld      t3, 40(a0)
    sd      t1, 8(a0)
    sd      t2, 104(a0)
    sd      t3, 72(a0)
    sd      t0, 40(a0)
    ld      t0, 16(a0)
    ld      t1, 80(a0)
    sd      t1, 16(a0)
    sd      t0, 80(a0)
    ld      t0, 24(a0)
    ld      t1, 56(a0)
    ld      t2, 88(a0)
    ld      t3, 120(a0)
    sd      t1, 24(a0)
    sd      t2, 56(a0)
    sd      t3, 88(a0)
    sd      t0, 120(a0)
    ld      t0, 48(a0)
    ld      t1, 112(a0)
    sd      t1, 48(a0)
    sd      t0, 112(a0)
    ld      t0, 136(a0)
    ld      t1, 232(a0)
    ld      t2, 200(a0)
    ld      t3, 168(a0)
    sd      t1, 136(a0)
    sd      t2, 232(a0)
    sd      t3, 200(a0)
    sd      t0, 168(a0)
    ld      t0, 144(a0)
    ld      t1, 208(a0)
    sd      t1, 144(a0)
    sd      t0, 208(a0)
    ld      t0, 152(a0)
    ld      t1, 184(a0)
    ld      t2, 216(a0)
    ld      t3, 248(a0)
    sd      t1, 152(a0)
    sd      t2, 184(a0)
    sd      t3, 216(a0)
    sd      t0, 248(a0)
    ld      t0, 176(a0)
    ld      t1, 240(a0)
    sd      t1, 176(a0)
    sd      t0, 240(a0)
    ld      t0, 264(a0)
    ld      t1, 360(a0)
    ld      t2, 328(a0)
    ld      t3, 296(a0)
    sd      t1, 264(a0)
    sd      t2, 360(a0)
    sd      t3, 328(a0)
    sd      t0, 296(a0)
    ld      t0, 272(a0)
    ld      t1, 336(a0)
    sd      t1, 272(a0)
    sd      t0, 336(a0)
    ld      t0, 280(a0)
    ld      t1, 312(a0)
    ld      t2, 344(a0)
    ld      t3, 376(a0)
    sd      t1, 280(a0)
    sd      t2, 312(a0)
    sd      t3, 344(a0)
    sd      t0, 376(a0)
    ld      t0, 304(a0)
    ld      t1, 368(a0)
    sd      t1, 304(a0)
    sd      t0, 368(a0)
    ld      t0, 392(a0)
    ld      t1, 488(a0)
    ld      t2, 456(a0)
    ld      t3, 424(a0)
    sd      t1, 392(a0)
    sd      t2, 488(a0)
    sd      t3, 456(a0)
    sd      t0, 424(a0)
    ld      t0, 400(a0)
    ld      t1, 464(a0)
    sd      t1, 400(a0)
    sd      t0, 464(a0)
    ld      t0, 408(a0)
    ld      t1, 440(a0)
    ld      t2, 472(a0)
    ld      t3, 504(a0)
    sd      t1, 408(a0)
    sd      t2, 440(a0)
    sd      t3, 472(a0)
    sd      t0, 504(a0)
    ld      t0, 432(a0)
    ld      t1, 496(a0)
    sd      t1, 432(a0)
    sd      t0, 496(a0)
    ret
.size pqf_qsh_plane_3, .-pqf_qsh_plane_3

.section .note.GNU-stack,"",@progbits
