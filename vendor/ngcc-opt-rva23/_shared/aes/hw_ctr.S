/* Hardware AES-128 CTR keystream for SpacemiT K3 (zvkned, ratified encodings
 * verified executable: vaesz.vs/vaesem.vs/vaesef.vs). 8 blocks per iteration
 * at VLEN=256 (e32 m4), VLEN-agnostic. Counter semantics identical to
 * ref/aes_reference.c: little-endian uint32 counter in word 0, zero pad,
 * raw keystream output. Keys loaded one 128-bit group per register (mf2);
 * the .vs form broadcasts each round key to all blocks.
 * NOTE: avoid vrgather vd==vs2 overlap (SIGILL on K3) - not used here. */

.text
.balign 4
.globl pqf_aes128_ctr_zero
.type pqf_aes128_ctr_zero, @function
/* a0=counter_start(u32), a1=block_count, a2=schedule(176B), a3=out */
pqf_aes128_ctr_zero:
    /* load 11 round keys, one group each (e32 mf2, vl=4) */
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
    mv   t1, a0           /* current counter */
    mv   t2, a1           /* remaining blocks */
    mv   t3, a3           /* out ptr */
.Lctr_loop:
    beqz t2, .Lctr_done
    /* vl = min(remaining, 8) blocks * 4 words */
    li   t4, 8
    bltu t2, t4, .Lctr_tail
    mv   t5, t4
    j    .Lctr_vl
.Lctr_tail:
    mv   t5, t2
.Lctr_vl:
    slli t6, t5, 2        /* vl in words = blocks*4 */
    vsetvli a6, t6, e32, m4, ta, mu
    /* build counter blocks: word0 = counter + blockid, else 0 */
    vid.v    v28          /* v28-v31 = element index */
    vsrl.vi  v20, v28, 2  /* block id */
    vadd.vx  v20, v20, t1
    vand.vi  v28, v28, 3
    vmseq.vi v0, v28, 0   /* mask: word0 lanes */
    vmv.v.i  v24, 0
    vmerge.vvm v16, v24, v20, v0   /* state v16-v19 */
    /* AES-128 encrypt */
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
    /* advance */
    slli t6, a6, 2        /* bytes = vl_words*4 */
    add  t3, t3, t6
    srli t6, a6, 2        /* blocks processed = vl_words/4 */
    add  t1, t1, t6
    sub  t2, t2, t6
    j    .Lctr_loop
.Lctr_done:
    ret
.size pqf_aes128_ctr_zero, .-pqf_aes128_ctr_zero
.section .note.GNU-stack,"",@progbits