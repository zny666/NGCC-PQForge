/* MAMBA-Frost AES-128/256 ECB encryption, RVV zvkned (K3 ratified encodings).
 * 8 blocks per iteration (e32 m4 at VLEN=256), VLEN-agnostic vsetvli.
 * Cipher = AddRoundKey(0) + (Nr-1) middle rounds + final round (no MixColumns):
 *   vaesz.vs (key add), vaesem.vs (middle), vaesef.vs (final).
 * Round keys loaded one 128-bit group per register (e32 mf2 vl=4), .vs broadcast.
 * ABI: a0=plaintext, a1=block_count, a2=schedule, a3=ciphertext. */
.text
.balign 4
.globl pqf_aes128_ecb
.type pqf_aes128_ecb, @function
pqf_aes128_ecb:
    vsetivli zero, 4, e32, mf2, ta, mu
    vle32.v v1, (a2)
    addi t0, a2, 16
    vle32.v v2, (t0)
    addi t0, a2, 32
    vle32.v v3, (t0)
    addi t0, a2, 48
    vle32.v v4, (t0)
    addi t0, a2, 64
    vle32.v v5, (t0)
    addi t0, a2, 80
    vle32.v v6, (t0)
    addi t0, a2, 96
    vle32.v v7, (t0)
    addi t0, a2, 112
    vle32.v v8, (t0)
    addi t0, a2, 128
    vle32.v v9, (t0)
    addi t0, a2, 144
    vle32.v v10, (t0)
    addi t0, a2, 160
    vle32.v v11, (t0)
    mv t1, a0
    mv t2, a1
    mv t3, a3
.Lecb128_loop:
    beqz t2, .Lecb128_done
    li t4, 8
    bltu t2, t4, .Lecb128_tail
    mv t5, t4
    j .Lecb128_vl
.Lecb128_tail:
    mv t5, t2
.Lecb128_vl:
    slli t6, t5, 2
    vsetvli a6, t6, e32, m4, ta, mu
    vle32.v v16, (t1)
    vaesz.vs  v16, v1
    vaesem.vs v16, v2
    vaesem.vs v16, v3
    vaesem.vs v16, v4
    vaesem.vs v16, v5
    vaesem.vs v16, v6
    vaesem.vs v16, v7
    vaesem.vs v16, v8
    vaesem.vs v16, v9
    vaesem.vs v16, v10
    vaesef.vs v16, v11
    vse32.v v16, (t3)
    slli t6, a6, 2
    add t1, t1, t6
    add t3, t3, t6
    srli t6, a6, 2
    sub t2, t2, t6
    j .Lecb128_loop
.Lecb128_done:
    ret
.size pqf_aes128_ecb, .-pqf_aes128_ecb

.globl pqf_aes256_ecb
.type pqf_aes256_ecb, @function
pqf_aes256_ecb:
    vsetivli zero, 4, e32, mf2, ta, mu
    vle32.v v1, (a2)
    addi t0, a2, 16
    vle32.v v2, (t0)
    addi t0, a2, 32
    vle32.v v3, (t0)
    addi t0, a2, 48
    vle32.v v4, (t0)
    addi t0, a2, 64
    vle32.v v5, (t0)
    addi t0, a2, 80
    vle32.v v6, (t0)
    addi t0, a2, 96
    vle32.v v7, (t0)
    addi t0, a2, 112
    vle32.v v8, (t0)
    addi t0, a2, 128
    vle32.v v9, (t0)
    addi t0, a2, 144
    vle32.v v10, (t0)
    addi t0, a2, 160
    vle32.v v11, (t0)
    addi t0, a2, 176
    vle32.v v12, (t0)
    addi t0, a2, 192
    vle32.v v13, (t0)
    addi t0, a2, 208
    vle32.v v14, (t0)
    addi t0, a2, 224
    vle32.v v15, (t0)
    mv t1, a0
    mv t2, a1
    mv t3, a3
.Lecb256_loop:
    beqz t2, .Lecb256_done
    li t4, 8
    bltu t2, t4, .Lecb256_tail
    mv t5, t4
    j .Lecb256_vl
.Lecb256_tail:
    mv t5, t2
.Lecb256_vl:
    slli t6, t5, 2
    vsetvli a6, t6, e32, m4, ta, mu
    vle32.v v16, (t1)
    vaesz.vs  v16, v1
    vaesem.vs v16, v2
    vaesem.vs v16, v3
    vaesem.vs v16, v4
    vaesem.vs v16, v5
    vaesem.vs v16, v6
    vaesem.vs v16, v7
    vaesem.vs v16, v8
    vaesem.vs v16, v9
    vaesem.vs v16, v10
    vaesem.vs v16, v11
    vaesem.vs v16, v12
    vaesem.vs v16, v13
    vaesem.vs v16, v14
    vaesef.vs v16, v15
    vse32.v v16, (t3)
    slli t6, a6, 2
    add t1, t1, t6
    add t3, t3, t6
    srli t6, a6, 2
    sub t2, t2, t6
    j .Lecb256_loop
.Lecb256_done:
    ret
.size pqf_aes256_ecb, .-pqf_aes256_ecb
.section .note.GNU-stack,"",@progbits
