/* BIKE gf2x cyclic rotation-xor RVV (SpacemiT K3, VLEN=256).
 * res[i] ^= window(p2, 64*i + rs) where p2 is the doubled cyclic polynomial
 * buffer and rs = r - shift. With base=rs/64, off=rs%64 this is a constant-offset
 * funnel shift across words: funnel(p2[base+i], p2[base+i+1], off). e64 m4.
 * ABI: a0=res(uint64*), a1=p2, a2=off, a3=base, a4=n(words). */
.text
.balign 4
.globl pqf_bike_rot
.type pqf_bike_rot, @function
pqf_bike_rot:
    slli t0, a3, 3
    add  t0, a1, t0          /* &p2[base] */
    mv   t1, zero            /* i */
    li   t2, 64
    sub  t2, t2, a2          /* 64-off */
.Lbr_loop:
    sub  t3, a4, t1
    li   t4, 16
    bltu t3, t4, .Lbr_vl
    mv   t3, t4
.Lbr_vl:
    vsetvli t3, t3, e64, m4, ta, ma
    slli t4, t1, 3
    add  t4, t0, t4
    vle64.v v8, (t4)         /* p2[base+i] */
    addi t4, t4, 8
    vle64.v v12, (t4)        /* p2[base+i+1] */
    beqz a2, .Lbr_off0
    vsrl.vx v16, v8, a2
    vsll.vx v20, v12, t2
    vor.vv  v16, v16, v20
    j    .Lbr_xor
.Lbr_off0:
    vmv.v.v v16, v8
.Lbr_xor:
    slli t4, t1, 3
    add  t4, a0, t4
    vle64.v v24, (t4)
    vxor.vv v24, v24, v16
    vse64.v v24, (t4)
    add  t1, t1, t3
    bltu t1, a4, .Lbr_loop
    ret
.size pqf_bike_rot, .-pqf_bike_rot
.section .note.GNU-stack,"",@progbits
