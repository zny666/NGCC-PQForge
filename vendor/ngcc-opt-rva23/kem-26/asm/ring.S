/* NSS-HQC ring rotation-XOR, RVV e64.
 * acc[start_t..end_t) ^= 64-bit windows of ext beginning at bit sh of word
 * `word`, advancing one word per output index:
 *   acc[t] ^= (ext[word+t] >> sh) | (ext[word+t+1] << (64-sh)).
 * sh==0 takes a plain copy-XOR path (RVV shifts mask to log2(SEW), so a
 * 64-bit left shift would alias to 0; the sh!=0 path keeps lsh in 1..63).
 * ext must have RING_WORDS+2 valid words (head replicated for wrap).
 * ABI: a0=acc, a1=ext, a2=start_t, a3=end_t, a4=word, a5=sh. */
.text
.balign 4
.globl pqf_ring_rot_xor
.type pqf_ring_rot_xor, @function
pqf_ring_rot_xor:
    sub t0, a3, a2
    blez t0, .Lrr_done
    slli t1, a2, 3
    add a0, a0, t1
    slli t1, a4, 3
    add a1, a1, t1
    beqz a5, .Lrr_sh0
    li t2, 64
    sub t3, t2, a5
.Lrr_loop:
    vsetvli t4, t0, e64, m1, ta, ma
    sub t0, t0, t4
    vle64.v v1, (a1)
    addi t5, a1, 8
    vle64.v v2, (t5)
    vsrl.vx v1, v1, a5
    vsll.vx v2, v2, t3
    vor.vv v1, v1, v2
    vle64.v v3, (a0)
    vxor.vv v3, v3, v1
    vse64.v v3, (a0)
    slli t4, t4, 3
    add a1, a1, t4
    add a0, a0, t4
    bnez t0, .Lrr_loop
    ret
.Lrr_sh0:
    vsetvli t4, t0, e64, m1, ta, ma
    sub t0, t0, t4
    vle64.v v1, (a1)
    vle64.v v3, (a0)
    vxor.vv v3, v3, v1
    vse64.v v3, (a0)
    slli t4, t4, 3
    add a1, a1, t4
    add a0, a0, t4
    bnez t0, .Lrr_sh0
.Lrr_done:
    ret
.size pqf_ring_rot_xor, .-pqf_ring_rot_xor
.section .note.GNU-stack,"",@progbits
