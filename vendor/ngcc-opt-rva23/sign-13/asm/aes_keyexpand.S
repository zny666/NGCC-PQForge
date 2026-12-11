/* AES-128 key expansion via zvkned vaeskf1.vi (ratified encoding, same family
 * as the vaesz/vaesem/vaesef already used by pqf_aes_enc_block). One instruction
 * per round key replaces RotWord + four sbox lookups + Rcon + four xors.
 * ABI: a0 = out (176 bytes, 11 round keys), a1 = key (16 bytes). */
.text
.balign 4
.globl pqf_aes128_key_expand
.type pqf_aes128_key_expand, @function
pqf_aes128_key_expand:
    vsetivli zero, 4, e32, m1, ta, ma
    vle32.v v1, (a1)
    mv   t0, a0
    vse32.v v1, (t0)
    vaeskf1.vi v2, v1, 1
    addi t0, t0, 16
    vse32.v v2, (t0)
    vaeskf1.vi v1, v2, 2
    addi t0, t0, 16
    vse32.v v1, (t0)
    vaeskf1.vi v2, v1, 3
    addi t0, t0, 16
    vse32.v v2, (t0)
    vaeskf1.vi v1, v2, 4
    addi t0, t0, 16
    vse32.v v1, (t0)
    vaeskf1.vi v2, v1, 5
    addi t0, t0, 16
    vse32.v v2, (t0)
    vaeskf1.vi v1, v2, 6
    addi t0, t0, 16
    vse32.v v1, (t0)
    vaeskf1.vi v2, v1, 7
    addi t0, t0, 16
    vse32.v v2, (t0)
    vaeskf1.vi v1, v2, 8
    addi t0, t0, 16
    vse32.v v1, (t0)
    vaeskf1.vi v2, v1, 9
    addi t0, t0, 16
    vse32.v v2, (t0)
    vaeskf1.vi v1, v2, 10
    addi t0, t0, 16
    vse32.v v1, (t0)
    ret
.size pqf_aes128_key_expand, .-pqf_aes128_key_expand
.section .note.GNU-stack,"",@progbits
