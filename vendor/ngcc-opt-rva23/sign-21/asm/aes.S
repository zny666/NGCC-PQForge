/* ReSolveD AES-128/192/256 single-block encrypt via zvkned (ratified encodings,
 * K3-verified). Replaces the soft sbox/shift_row/mix_column aes_encrypt.
 * Round keys are column-major 16 bytes at keys_base + r*stride (standard AES
 * byte order, matches reference load_state). vaesz=ARK0, vaesem=middle rounds,
 * vaesef=last round. ABI: a0=keys_base, a1=rounds, a2=in[16], a3=out[16], a4=stride. */
.text
.balign 4
.globl pqf_aes_enc_block
.type pqf_aes_enc_block, @function
pqf_aes_enc_block:
    vsetivli zero, 4, e32, m1, ta, ma
    vle32.v v16, (a2)        /* state = in */
    vle32.v v1, (a0)         /* round key 0 */
    vaesz.vs v16, v1
    li   t0, 1               /* r */
    mv   t1, a0              /* key ptr */
.Laes_mid:
    bge  t0, a1, .Laes_last
    add  t1, t1, a4
    vle32.v v1, (t1)
    vaesem.vs v16, v1
    addi t0, t0, 1
    j    .Laes_mid
.Laes_last:
    add  t1, t1, a4
    vle32.v v1, (t1)
    vaesef.vs v16, v1
    vse32.v v16, (a3)
    ret
.size pqf_aes_enc_block, .-pqf_aes_enc_block
.section .note.GNU-stack,"",@progbits
