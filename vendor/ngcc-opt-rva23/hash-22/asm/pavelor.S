/* Pavelor aesenc: out = AESR(msg) ^ key, where AESR = SubBytes+ShiftRows+
 * MixColumns == zvkned vaesem.vs(msg, key). One instruction per 16-byte block.
 * ABI: a0=msg, a1=key, a2=out (each 16 bytes). */
.text
.balign 4
.globl pqf_pavelor_aesenc
.type pqf_pavelor_aesenc, @function
pqf_pavelor_aesenc:
    vsetivli zero, 4, e32, mf2, ta, ma
    vle32.v v1, (a0)
    vle32.v v2, (a1)
    vaesem.vs v1, v2
    vse32.v v1, (a2)
    ret
.size pqf_pavelor_aesenc, .-pqf_pavelor_aesenc
.section .note.GNU-stack,"",@progbits
