/* vistrutah AES rounds via zvkned (ratified encodings, K3-verified).
 *
 * The reference aes_round is SubBytes + ShiftRows + MixColumns + AddRoundKey on
 * a 16-byte state, which is exactly vaesem.vs; aes_final_round drops MixColumns,
 * which is exactly vaesef.vs. One instruction replaces the bitsliced algebraic
 * S-box chain (x^254 over GF(2^8), eight bytes in parallel per uint64) plus the
 * byte-wise ShiftRows and MixColumns.
 *
 * ABI for both: a0 = state[16] (updated in place), a1 = round_key[16].
 * vd (v16) must not overlap vs2 (v1); vaesem/vaesef forbid vd == vs2.
 */
.text
.balign 4
.globl pqf_vistrutah_aesem
.type pqf_vistrutah_aesem, @function
pqf_vistrutah_aesem:
    vsetivli zero, 4, e32, m1, ta, ma
    vle32.v v16, (a0)
    vle32.v v1, (a1)
    vaesem.vs v16, v1
    vse32.v v16, (a0)
    ret
.size pqf_vistrutah_aesem, .-pqf_vistrutah_aesem

.balign 4
.globl pqf_vistrutah_aesef
.type pqf_vistrutah_aesef, @function
pqf_vistrutah_aesef:
    vsetivli zero, 4, e32, m1, ta, ma
    vle32.v v16, (a0)
    vle32.v v1, (a1)
    vaesef.vs v16, v1
    vse32.v v16, (a0)
    ret
.size pqf_vistrutah_aesef, .-pqf_vistrutah_aesef
.section .note.GNU-stack,"",@progbits
