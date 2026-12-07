/* JuziHash RVV kernels for SpacemiT K3 (VLEN=256).
 * 256-byte SPN state. subbytes = 3 dependent 16-entry nibble gathers (vrgather);
 * MDS = circulant [2,3,1,1] GF(2^8) mix over 32-byte chunks (xtime + xor).
 * ABI: a0 = state pointer. */

.text
.balign 4
.globl pqf_juzi_subbytes
.type pqf_juzi_subbytes, @function
pqf_juzi_subbytes:
    /* load 16-entry S4 into v8 (e8 m1); indices are 0..15 so only v8 lanes used */
    la   t0, .Ljuzi_s4
    li   t1, 16
    vsetvli zero, t1, e8, m1, ta, ma
    vle8.v v8, (t0)
    li   t1, 128
    li   t2, 2
.Lsb_loop:
    vsetvli zero, t1, e8, m4, ta, ma
    vle8.v v4, (a0)            /* x */
    vsrl.vi v12, v4, 4         /* l0 = x>>4 */
    vand.vi v16, v4, 15        /* r0 = x&15 */
    vrgather.vv v20, v8, v16   /* S4[r0] */
    vxor.vv v20, v12, v20      /* r1 = l0 ^ S4[r0] */
    vrgather.vv v24, v8, v20   /* S4[r1] */
    vxor.vv v24, v16, v24      /* r2 = r0 ^ S4[r1] */
    vrgather.vv v28, v8, v24   /* S4[r2] */
    vxor.vv v28, v20, v28      /* r3 = r1 ^ S4[r2] */
    vsll.vi v24, v24, 4        /* r2<<4 */
    vor.vv  v4, v24, v28       /* (r2<<4)|r3 */
    vse8.v v4, (a0)
    addi a0, a0, 128
    addi t2, t2, -1
    bnez t2, .Lsb_loop
    ret
.size pqf_juzi_subbytes, .-pqf_juzi_subbytes

.balign 4
.globl pqf_juzi_mds
.type pqf_juzi_mds, @function
pqf_juzi_mds:
    li   t0, 27                /* 0x1b reduction constant */
    li   t1, 32
    li   t2, 2                 /* two groups */
    vsetvli zero, t1, e8, m1, ta, ma
.Lmds_loop:
    vle8.v v4, (a0)            /* x0 (chunk 0) */
    addi t3, a0, 32
    vle8.v v5, (t3)            /* x1 */
    addi t3, a0, 64
    vle8.v v6, (t3)            /* x2 */
    addi t3, a0, 96
    vle8.v v7, (t3)            /* x3 */
    /* xtime(x) = (x<<1) ^ ((x>>7) ? 0x1b : 0) */
    vsll.vi v8, v4, 1
    vsrl.vi v9, v4, 7
    vmsne.vi v0, v9, 0
    vxor.vx v8, v8, t0, v0.t   /* x0_2 */
    vsll.vi v9, v5, 1
    vsrl.vi v10, v5, 7
    vmsne.vi v0, v10, 0
    vxor.vx v9, v9, t0, v0.t   /* x1_2 */
    vsll.vi v10, v6, 1
    vsrl.vi v11, v6, 7
    vmsne.vi v0, v11, 0
    vxor.vx v10, v10, t0, v0.t /* x2_2 */
    vsll.vi v11, v7, 1
    vsrl.vi v12, v7, 7
    vmsne.vi v0, v12, 0
    vxor.vx v11, v11, t0, v0.t /* x3_2 */
    vxor.vv v12, v8, v4        /* x0_3 = x0_2 ^ x0 */
    vxor.vv v13, v9, v5        /* x1_3 */
    vxor.vv v14, v10, v6       /* x2_3 */
    vxor.vv v15, v11, v7       /* x3_3 */
    /* s0 = x0_2 ^ x1_3 ^ x2 ^ x3 */
    vxor.vv v16, v8, v13
    vxor.vv v16, v16, v6
    vxor.vv v16, v16, v7
    /* s1 = x0 ^ x1_2 ^ x2_3 ^ x3 */
    vxor.vv v17, v4, v9
    vxor.vv v17, v17, v14
    vxor.vv v17, v17, v7
    /* s2 = x0 ^ x1 ^ x2_2 ^ x3_3 */
    vxor.vv v18, v4, v5
    vxor.vv v18, v18, v10
    vxor.vv v18, v18, v15
    /* s3 = x0_3 ^ x1 ^ x2 ^ x3_2 */
    vxor.vv v19, v12, v5
    vxor.vv v19, v19, v6
    vxor.vv v19, v19, v11
    vse8.v v16, (a0)
    addi t3, a0, 32
    vse8.v v17, (t3)
    addi t3, a0, 64
    vse8.v v18, (t3)
    addi t3, a0, 96
    vse8.v v19, (t3)
    addi a0, a0, 128
    addi t2, t2, -1
    bnez t2, .Lmds_loop
    ret
.size pqf_juzi_mds, .-pqf_juzi_mds

.balign 4
.globl pqf_juzi_byteperm
.type pqf_juzi_byteperm, @function
pqf_juzi_byteperm:
    li   t0, 3
    remu t1, a1, t0            /* mode = round % 3 */
    la   t2, .Ljuzi_idx0
    beqz t1, .Lbp_got
    la   t2, .Ljuzi_idx1
    li   t3, 1
    beq  t1, t3, .Lbp_got
    la   t2, .Ljuzi_idx2
.Lbp_got:
    li   t0, 256
    vsetvli zero, t0, e8, m8, ta, ma
    vle8.v v16, (t2)           /* permutation index table */
    vle8.v v8, (a0)            /* state */
    vrgather.vv v24, v8, v16   /* out[i] = state[idx[i]] */
    vse8.v v24, (a0)
    ret
.size pqf_juzi_byteperm, .-pqf_juzi_byteperm

.section .rodata
.balign 16
.Ljuzi_s4:
.byte 9,0,4,11,13,12,3,15,1,10,2,6,7,5,8,14

.balign 16
.Ljuzi_idx0:
.byte 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
.byte 16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31
.byte 33,34,35,32,37,38,39,36,41,42,43,40,45,46,47,44
.byte 49,50,51,48,53,54,55,52,57,58,59,56,61,62,63,60
.byte 66,67,64,65,70,71,68,69,74,75,72,73,78,79,76,77
.byte 82,83,80,81,86,87,84,85,90,91,88,89,94,95,92,93
.byte 99,96,97,98,103,100,101,102,107,104,105,106,111,108,109,110
.byte 115,112,113,114,119,116,117,118,123,120,121,122,127,124,125,126
.byte 128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143
.byte 144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159
.byte 161,162,163,160,165,166,167,164,169,170,171,168,173,174,175,172
.byte 177,178,179,176,181,182,183,180,185,186,187,184,189,190,191,188
.byte 194,195,192,193,198,199,196,197,202,203,200,201,206,207,204,205
.byte 210,211,208,209,214,215,212,213,218,219,216,217,222,223,220,221
.byte 227,224,225,226,231,228,229,230,235,232,233,234,239,236,237,238
.byte 243,240,241,242,247,244,245,246,251,248,249,250,255,252,253,254

.balign 16
.Ljuzi_idx1:
.byte 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
.byte 16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31
.byte 36,37,38,39,40,41,42,43,44,45,46,47,32,33,34,35
.byte 52,53,54,55,56,57,58,59,60,61,62,63,48,49,50,51
.byte 72,73,74,75,76,77,78,79,64,65,66,67,68,69,70,71
.byte 88,89,90,91,92,93,94,95,80,81,82,83,84,85,86,87
.byte 108,109,110,111,96,97,98,99,100,101,102,103,104,105,106,107
.byte 124,125,126,127,112,113,114,115,116,117,118,119,120,121,122,123
.byte 128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143
.byte 144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159
.byte 164,165,166,167,168,169,170,171,172,173,174,175,160,161,162,163
.byte 180,181,182,183,184,185,186,187,188,189,190,191,176,177,178,179
.byte 200,201,202,203,204,205,206,207,192,193,194,195,196,197,198,199
.byte 216,217,218,219,220,221,222,223,208,209,210,211,212,213,214,215
.byte 236,237,238,239,224,225,226,227,228,229,230,231,232,233,234,235
.byte 252,253,254,255,240,241,242,243,244,245,246,247,248,249,250,251

.balign 16
.Ljuzi_idx2:
.byte 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15
.byte 16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31
.byte 48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63
.byte 160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175
.byte 192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207
.byte 208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223
.byte 240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255
.byte 96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111
.byte 128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143
.byte 144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159
.byte 176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191
.byte 32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47
.byte 64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79
.byte 80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95
.byte 112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127
.byte 224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239
.section .note.GNU-stack,"",@progbits