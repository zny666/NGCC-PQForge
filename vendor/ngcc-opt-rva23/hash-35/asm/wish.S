/* Wish hash RVV kernels (K3 zvkned + zvbb).
 * pqf_wish_aesr: one vaesem.vs (zero round key) over ALL lanes at once.
 *   AESR == SubBytes+ShiftRows+MixColumns == vaesem with key=0.
 *   state layout lane[col*4+row] == AES column-major word layout, so each
 *   128-bit element group is exactly one AES state. e32 m8, vl=num_lanes*4.
 * pqf_wish_mix: byte permutation temp[b]=state[mix[b]] via vrgather.vv (e8).
 *   vd != vs2 (K3 overlap rule). mix8 indices are uint8 (0..255).
 * ABI aesr: a0=state, a1=num_lanes.  ABI mix: a0=state, a1=mix8, a2=nbytes. */
.text
.balign 4
.globl pqf_wish_aesr
.type pqf_wish_aesr, @function
pqf_wish_aesr:
    vsetivli t2, 4, e32, m1, ta, ma
    vmv.v.i v16, 0
    slli t0, a1, 2
    vsetvli t1, t0, e32, m8, ta, ma
    vle32.v v8, (a0)
    vaesem.vs v8, v16
    vse32.v v8, (a0)
    ret
.size pqf_wish_aesr, .-pqf_wish_aesr

.globl pqf_wish_mix
.type pqf_wish_mix, @function
pqf_wish_mix:
    vsetvli t0, a2, e8, m8, ta, ma
    vle8.v v8, (a0)
    vle8.v v16, (a1)
    vrgather.vv v24, v8, v16
    vse8.v v24, (a0)
    ret
.size pqf_wish_mix, .-pqf_wish_mix
.section .note.GNU-stack,"",@progbits
