/* CHAMP fused mulmod, RISC-V mul/mulhu, register-only (gen_champ.py).
 * pqf_champ_mulmod256: mod 2^256-36113; pqf_champ_mulmod128: mod 2^128-15449.
 * Operand-scanning schoolbook + pseudo-Mersenne fold, no intermediate stores.
 * Do not edit by hand; regenerate. */
.text
.balign 4
.globl pqf_champ_mulmod256
.type pqf_champ_mulmod256, @function
pqf_champ_mulmod256:
    addi sp, sp, -96
    sd s0, 0(sp)
    sd s1, 8(sp)
    sd s2, 16(sp)
    sd s3, 24(sp)
    sd s4, 32(sp)
    sd s5, 40(sp)
    sd s6, 48(sp)
    sd s7, 56(sp)
    sd s8, 64(sp)
    sd s9, 72(sp)
    sd s10, 80(sp)
    sd s11, 88(sp)
    ld s0, 0(a1)
    ld s4, 0(a2)
    ld s1, 8(a1)
    ld s5, 8(a2)
    ld s2, 16(a1)
    ld s6, 16(a2)
    ld s3, 24(a1)
    ld s7, 24(a2)
    mv s8, zero
    mv s9, zero
    mv s10, zero
    mv s11, zero
    mv a3, zero
    mv a4, zero
    mv a5, zero
    mv a6, zero
    li t2, 0
    mul t0, s0, s4
    mulhu t1, s0, s4
    add t3, s8, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s8, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s0, s5
    mulhu t1, s0, s5
    add t3, s9, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s9, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s0, s6
    mulhu t1, s0, s6
    add t3, s10, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s10, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s0, s7
    mulhu t1, s0, s7
    add t3, s11, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s11, t5
    add t2, t1, t4
    add t2, t2, t6
    add a3, a3, t2
    li t2, 0
    mul t0, s1, s4
    mulhu t1, s1, s4
    add t3, s9, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s9, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s1, s5
    mulhu t1, s1, s5
    add t3, s10, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s10, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s1, s6
    mulhu t1, s1, s6
    add t3, s11, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s11, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s1, s7
    mulhu t1, s1, s7
    add t3, a3, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv a3, t5
    add t2, t1, t4
    add t2, t2, t6
    add a4, a4, t2
    li t2, 0
    mul t0, s2, s4
    mulhu t1, s2, s4
    add t3, s10, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s10, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s2, s5
    mulhu t1, s2, s5
    add t3, s11, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s11, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s2, s6
    mulhu t1, s2, s6
    add t3, a3, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv a3, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s2, s7
    mulhu t1, s2, s7
    add t3, a4, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv a4, t5
    add t2, t1, t4
    add t2, t2, t6
    add a5, a5, t2
    li t2, 0
    mul t0, s3, s4
    mulhu t1, s3, s4
    add t3, s11, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv s11, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s3, s5
    mulhu t1, s3, s5
    add t3, a3, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv a3, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s3, s6
    mulhu t1, s3, s6
    add t3, a4, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv a4, t5
    add t2, t1, t4
    add t2, t2, t6
    mul t0, s3, s7
    mulhu t1, s3, s7
    add t3, a5, t2
    sltu t4, t3, t2
    add t5, t3, t0
    sltu t6, t5, t3
    mv a5, t5
    add t2, t1, t4
    add t2, t2, t6
    add a6, a6, t2
    li a7, 36113
    li t2, 0
    mul t0, a3, a7
    mulhu t1, a3, a7
    add s0, t0, t2
    sltu t3, s0, t2
    add t2, t1, t3
    mul t0, a4, a7
    mulhu t1, a4, a7
    add s1, t0, t2
    sltu t3, s1, t2
    add t2, t1, t3
    mul t0, a5, a7
    mulhu t1, a5, a7
    add s2, t0, t2
    sltu t3, s2, t2
    add t2, t1, t3
    mul t0, a6, a7
    mulhu t1, a6, a7
    add s3, t0, t2
    sltu t3, s3, t2
    add t2, t1, t3
    mv s4, t2
    li t2, 0
    add t0, s8, s0
    sltu t1, t0, s8
    add t0, t0, t2
    sltu t3, t0, t2
    add t2, t1, t3
    mv s8, t0
    add t0, s9, s1
    sltu t1, t0, s9
    add t0, t0, t2
    sltu t3, t0, t2
    add t2, t1, t3
    mv s9, t0
    add t0, s10, s2
    sltu t1, t0, s10
    add t0, t0, t2
    sltu t3, t0, t2
    add t2, t1, t3
    mv s10, t0
    add t0, s11, s3
    sltu t1, t0, s11
    add t0, t0, t2
    sltu t3, t0, t2
    add t2, t1, t3
    mv s11, t0
    add s4, s4, t2
    mul t0, s4, a7
    add t1, s8, t0
    sltu t2, t1, s8
    mv s8, t1
    add t1, s9, t2
    sltu t2, t1, s9
    mv s9, t1
    add t1, s10, t2
    sltu t2, t1, s10
    mv s10, t1
    add t1, s11, t2
    sltu t2, t1, s11
    mv s11, t1
    beqz t2, .Lnc256
    add s8, s8, a7
    .Lnc256:
    li t0, -1
    bne s11, t0, .Ldone256
    bne s10, t0, .Ldone256
    bne s9, t0, .Ldone256
    li t0, 18446744073709515503
    bltu s8, t0, .Ldone256
    add t1, s8, a7
    sltu t2, t1, s8
    mv s8, t1
    add t1, s9, t2
    sltu t2, t1, s9
    mv s9, t1
    add t1, s10, t2
    sltu t2, t1, s10
    mv s10, t1
    add t1, s11, t2
    sltu t2, t1, s11
    mv s11, t1
    .Ldone256:
    sd s8, 0(a0)
    sd s9, 8(a0)
    sd s10, 16(a0)
    sd s11, 24(a0)
    ld s0, 0(sp)
    ld s1, 8(sp)
    ld s2, 16(sp)
    ld s3, 24(sp)
    ld s4, 32(sp)
    ld s5, 40(sp)
    ld s6, 48(sp)
    ld s7, 56(sp)
    ld s8, 64(sp)
    ld s9, 72(sp)
    ld s10, 80(sp)
    ld s11, 88(sp)
    addi sp, sp, 96
    ret
.size pqf_champ_mulmod256, .-pqf_champ_mulmod256
.globl pqf_champ_mulmod128
.type pqf_champ_mulmod128, @function
pqf_champ_mulmod128:
    mv a3, zero
    mv a4, zero
    mv a5, zero
    mv a6, zero
    ld t0, 0(a1)
    li t2, 0
    ld t1, 0(a2)
    mul t3, t0, t1
    mulhu t4, t0, t1
    add t5, a3, t2
    sltu t6, t5, t2
    add t5, t5, t3
    sltu t3, t5, t3
    mv a3, t5
    add t2, t4, t6
    add t2, t2, t3
    ld t1, 8(a2)
    mul t3, t0, t1
    mulhu t4, t0, t1
    add t5, a4, t2
    sltu t6, t5, t2
    add t5, t5, t3
    sltu t3, t5, t3
    mv a4, t5
    add t2, t4, t6
    add t2, t2, t3
    add a5, a5, t2
    ld t0, 8(a1)
    li t2, 0
    ld t1, 0(a2)
    mul t3, t0, t1
    mulhu t4, t0, t1
    add t5, a4, t2
    sltu t6, t5, t2
    add t5, t5, t3
    sltu t3, t5, t3
    mv a4, t5
    add t2, t4, t6
    add t2, t2, t3
    ld t1, 8(a2)
    mul t3, t0, t1
    mulhu t4, t0, t1
    add t5, a5, t2
    sltu t6, t5, t2
    add t5, t5, t3
    sltu t3, t5, t3
    mv a5, t5
    add t2, t4, t6
    add t2, t2, t3
    add a6, a6, t2
    li a7, 15449
    li t2, 0
    mul t0, a5, a7
    mulhu t1, a5, a7
    add t4, t0, t2
    sltu t3, t4, t2
    add t2, t1, t3
    mul t0, a6, a7
    mulhu t1, a6, a7
    add t5, t0, t2
    sltu t3, t5, t2
    add t2, t1, t3
    mv t6, t2
    li t2, 0
    add t0, a3, t4
    sltu t1, t0, a3
    add t0, t0, t2
    sltu t3, t0, t2
    add t2, t1, t3
    mv a3, t0
    add t0, a4, t5
    sltu t1, t0, a4
    add t0, t0, t2
    sltu t3, t0, t2
    add t2, t1, t3
    mv a4, t0
    add t6, t6, t2
    mul t0, t6, a7
    add t1, a3, t0
    sltu t2, t1, a3
    mv a3, t1
    add t1, a4, t2
    sltu t2, t1, a4
    mv a4, t1
    beqz t2, .Lnc128
    add a3, a3, a7
    sltu t3, a3, a7
    add a4, a4, t3
    .Lnc128:
    li t0, -1
    bne a4, t0, .Ldone128
    li t0, 18446744073709536167
    bltu a3, t0, .Ldone128
    add t1, a3, a7
    sltu t2, t1, a3
    mv a3, t1
    add t1, a4, t2
    sltu t2, t1, a4
    mv a4, t1
    .Ldone128:
    sd a3, 0(a0)
    sd a4, 8(a0)
    ret
.size pqf_champ_mulmod128, .-pqf_champ_mulmod128
.section .note.GNU-stack,"",@progbits
