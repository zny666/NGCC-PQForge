/* BRQC GF(2^m) carry-less multiply-accumulate, RVV zvbc.
 * r[0] ^= clmul_lo(a,b); r[1] ^= clmul_hi(a,b)  (64x64 -> 128 carry-less).
 * Replaces the reference bit-serial shift-and-XOR polynomial multiply.
 * ABI: a0=r (uint64_t[2]), a1=a, a2=b. */
.text
.balign 4
.globl pqf_clmul_acc
.type pqf_clmul_acc, @function
pqf_clmul_acc:
    vsetivli zero, 1, e64, m1, ta, ma
    vmv.s.x v1, a1
    vmv.s.x v2, a2
    vclmul.vv v3, v1, v2
    vclmulh.vv v4, v1, v2
    vmv.x.s t0, v3
    vmv.x.s t1, v4
    ld t2, 0(a0)
    ld t3, 8(a0)
    xor t2, t2, t0
    xor t3, t3, t1
    sd t2, 0(a0)
    sd t3, 8(a0)
    ret
.size pqf_clmul_acc, .-pqf_clmul_acc
.section .note.GNU-stack,"",@progbits
