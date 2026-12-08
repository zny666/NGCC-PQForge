/* FEILIAN sbox_matrix RVV (K3, VLEN=256).
 * state[4][4] uint64 row-major. 4 independent columns vectorized (e64 m1 vl=4).
 * sbox_column ARX chain: a+=b; c+=d; d^=a rotr8; c+=Sigma0(d); b^=c rotr63;
 * a+=Sigma1(b). Sigma0=x^rotr5^rotr48, Sigma1=x^rotr11^rotr40.
 * Requires v + zvbb (vror.vi). */

.text
.globl pqf_feilian_sbox
.type pqf_feilian_sbox, @function
pqf_feilian_sbox:
    li      t0, 4
    vsetvli zero, t0, e64, m1, ta, ma
    vle64.v v1, (a0)          /* state[0][0..3] = a */
    addi    t1, a0, 32
    vle64.v v2, (t1)          /* state[1] = b */
    addi    t1, a0, 64
    vle64.v v3, (t1)          /* state[2] = c */
    addi    t1, a0, 96
    vle64.v v4, (t1)          /* state[3] = d */
    vadd.vv v1, v1, v2        /* a += b */
    vadd.vv v3, v3, v4        /* c += d */
    vxor.vv v4, v4, v1        /* d ^= a */
    vror.vi v4, v4, 8         /* d = rotr64(d,8) */
    /* Sigma0(d) = d ^ rotr(d,5) ^ rotr(d,48) */
    vror.vi v5, v4, 5
    vror.vi v6, v4, 48
    vxor.vv v5, v5, v6
    vxor.vv v5, v5, v4
    vadd.vv v3, v3, v5        /* c += Sigma0(d) */
    vxor.vv v2, v2, v3        /* b ^= c */
    vror.vi v2, v2, 63        /* b = rotr64(b,63) */
    /* Sigma1(b) = b ^ rotr(b,11) ^ rotr(b,40) */
    vror.vi v5, v2, 11
    vror.vi v6, v2, 40
    vxor.vv v5, v5, v6
    vxor.vv v5, v5, v2
    vadd.vv v1, v1, v5        /* a += Sigma1(b) */
    vse64.v v1, (a0)
    addi    t1, a0, 32
    vse64.v v2, (t1)
    addi    t1, a0, 64
    vse64.v v3, (t1)
    addi    t1, a0, 96
    vse64.v v4, (t1)
    ret
.size pqf_feilian_sbox, .-pqf_feilian_sbox