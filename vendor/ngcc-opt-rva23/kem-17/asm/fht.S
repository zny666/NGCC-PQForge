/* HEP-QC / QUBE Reed-Muller 128-point fast Walsh-Hadamard transform, RVV e16.
 * Matches the reference DIT ping-pong hadamard: per pass
 *   p2[i]    = p1[2i] + p1[2i+1]
 *   p2[i+64] = p1[2i] - p1[2i+1]
 * 7 passes alternating src/dst; result lands in dst. int16[128].
 * vlseg2e16 deinterleaves even/odd; vadd/vsub m4 (64 lanes). ABI: a0=src, a1=dst. */
.text
.balign 4
.globl pqf_rm_hadamard
.type pqf_rm_hadamard, @function
pqf_rm_hadamard:
    li t4, 64
    vsetvli zero, t4, e16, m4, ta, ma
    li t0, 0
    mv t1, a0
    mv t2, a1
.Lrm_pass:
    vlseg2e16.v v8, (t1)        /* v8..v11 = p1[2i], v12..v15 = p1[2i+1] */
    vadd.vv v16, v8, v12
    vsub.vv v20, v8, v12
    vse16.v v16, (t2)           /* p2[0:64] */
    addi t3, t2, 128
    vse16.v v20, (t3)           /* p2[64:128] */
    mv t3, t1
    mv t1, t2
    mv t2, t3
    addi t0, t0, 1
    li t3, 7
    blt t0, t3, .Lrm_pass
    ret
.size pqf_rm_hadamard, .-pqf_rm_hadamard
.section .note.GNU-stack,"",@progbits