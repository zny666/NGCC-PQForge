/* MasterCube MAndRXs RVV (SpacemiT K3, VLEN=256, zvbb vror).
 * state_r[i][j] = (ror16(x,alpha) & ror16(x,beta)) ^ ror16(x,gamma) ^ y
 * over 48 independent uint16 lanes (xy_slice[6][8]). e16 m4, vl=48.
 * ABI: a0=state_l, a1=state_r (uint16*), a2=alpha, a3=beta, a4=gamma. */
.text
.balign 4
.globl pqf_mc_mandrxs
.type pqf_mc_mandrxs, @function
pqf_mc_mandrxs:
    li   t0, 48
    vsetvli zero, t0, e16, m4, ta, ma
    vle16.v v8, (a0)        /* x */
    vle16.v v12, (a1)       /* y */
    vror.vx v16, v8, a2     /* a = ror(x,alpha) */
    vror.vx v20, v8, a3     /* b = ror(x,beta) */
    vror.vx v24, v8, a4     /* c = ror(x,gamma) */
    vand.vv v16, v16, v20   /* a & b */
    vxor.vv v16, v16, v24   /* ^ c */
    vxor.vv v16, v16, v12   /* ^ y */
    vse16.v v16, (a1)
    ret
.size pqf_mc_mandrxs, .-pqf_mc_mandrxs
.section .note.GNU-stack,"",@progbits
