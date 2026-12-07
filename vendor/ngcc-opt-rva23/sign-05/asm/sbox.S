/* sign-05 SM4th norm-witness: constant-time RVV vrgather over the 256-byte
 * inverse-norm LUT. Scalar secret-indexed table reads leak through cache;
 * vrgather executes in index-independent time. vd is kept disjoint from vs2
 * (K3 forbids vrgather.vv vd==vs2 overlap).
 * ABI: a0 = pointer to 256-byte LUT, a1 = pointer to n input bytes,
 *      a2 = pointer to n output nibbles, a3 = n. */
.text
.balign 4
.globl pqf_sm4_invnorm_batch
.type pqf_sm4_invnorm_batch, @function
pqf_sm4_invnorm_batch:
    /* load the whole 256-byte table into v8..v15 (e8 m8, VLEN=256) */
    li t0, 256
    vsetvli zero, t0, e8, m8, ta, ma
    vle8.v v8, (a0)
1:
    vsetvli t1, a3, e8, m8, ta, ma
    vle8.v v16, (a1)
    /* indices v16..v23 (m8); table v8..v15 (m8); dest v24..v31 (m8), disjoint */
    vrgather.vv v24, v8, v16
    vse8.v v24, (a2)
    add a1, a1, t1
    add a2, a2, t1
    sub a3, a3, t1
    bnez a3, 1b
    ret
.size pqf_sm4_invnorm_batch, .-pqf_sm4_invnorm_batch

/* single-byte constant-time GF8 inverse via vrgather over the 256-byte LUT.
 * a0 = LUT base, a1 = input byte value; returns inverse in a0. */
.balign 4
.globl pqf_bf8_inv1
.type pqf_bf8_inv1, @function
pqf_bf8_inv1:
    li t0, 256
    vsetvli zero, t0, e8, m8, ta, ma
    vle8.v v8, (a0)
    vmv.s.x v16, a1
    vrgather.vv v24, v8, v16
    vmv.x.s a0, v24
    ret
.size pqf_bf8_inv1, .-pqf_bf8_inv1
.section .note.GNU-stack,"",@progbits
