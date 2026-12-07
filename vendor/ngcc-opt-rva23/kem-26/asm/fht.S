/* 128-point fast Walsh-Hadamard transform, RVV e32.
 * h[128] int32, in-place. Stages len=1,2,4 scalar (sub-vector butterflies);
 * len=8,16,32,64 vectorized (contiguous u/v halves, vadd/vsub).
 * Butterfly: h[i+j]=u+v, h[i+j+len]=u-v. ABI: a0=h. */
.text
.balign 4
.globl pqf_fht128
.type pqf_fht128, @function
pqf_fht128:
    li t0, 1
.Lfht_small:
    slli t1, t0, 1
    li t2, 0
.Lfht_sblock:
    li t3, 0
.Lfht_sj:
    add t4, t2, t3
    add t5, t4, t0
    slli t4, t4, 2
    add t4, a0, t4
    slli t5, t5, 2
    add t5, a0, t5
    lw t6, 0(t4)
    lw a1, 0(t5)
    add a2, t6, a1
    sub a3, t6, a1
    sw a2, 0(t4)
    sw a3, 0(t5)
    addi t3, t3, 1
    blt t3, t0, .Lfht_sj
    add t2, t2, t1
    li a4, 128
    blt t2, a4, .Lfht_sblock
    slli t0, t0, 1
    li a4, 8
    blt t0, a4, .Lfht_small
.Lfht_big:
    slli t1, t0, 1
    li t2, 0
.Lfht_bblock:
    slli t4, t2, 2
    add t4, a0, t4
    slli t5, t0, 2
    add t5, t4, t5
    mv a5, t0
.Lfht_bchunk:
    vsetvli a6, a5, e32, m1, ta, ma
    sub a5, a5, a6
    vle32.v v1, (t4)
    vle32.v v2, (t5)
    vadd.vv v3, v1, v2
    vsub.vv v4, v1, v2
    vse32.v v3, (t4)
    vse32.v v4, (t5)
    slli a6, a6, 2
    add t4, t4, a6
    add t5, t5, a6
    bnez a5, .Lfht_bchunk
    add t2, t2, t1
    li a4, 128
    blt t2, a4, .Lfht_bblock
    slli t0, t0, 1
    li a4, 128
    blt t0, a4, .Lfht_big
    ret
.size pqf_fht128, .-pqf_fht128
.section .note.GNU-stack,"",@progbits
