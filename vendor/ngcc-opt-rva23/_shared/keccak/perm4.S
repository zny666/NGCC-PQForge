    .text
    .balign 4
    .globl pqf_keccak4_permute
    .type pqf_keccak4_permute, @function
    /* a0 = uint64_t s[25][4] lane-major; 4 independent Keccak-f1600 states */
    pqf_keccak4_permute:
    vsetivli zero, 4, e64, m1, ta, ma
    mv t5, a0
    vle64.v v1, (t5)
    addi t5, t5, 32
    vle64.v v2, (t5)
    addi t5, t5, 32
    vle64.v v3, (t5)
    addi t5, t5, 32
    vle64.v v4, (t5)
    addi t5, t5, 32
    vle64.v v5, (t5)
    addi t5, t5, 32
    vle64.v v6, (t5)
    addi t5, t5, 32
    vle64.v v7, (t5)
    addi t5, t5, 32
    vle64.v v8, (t5)
    addi t5, t5, 32
    vle64.v v9, (t5)
    addi t5, t5, 32
    vle64.v v10, (t5)
    addi t5, t5, 32
    vle64.v v11, (t5)
    addi t5, t5, 32
    vle64.v v12, (t5)
    addi t5, t5, 32
    vle64.v v13, (t5)
    addi t5, t5, 32
    vle64.v v14, (t5)
    addi t5, t5, 32
    vle64.v v15, (t5)
    addi t5, t5, 32
    vle64.v v16, (t5)
    addi t5, t5, 32
    vle64.v v17, (t5)
    addi t5, t5, 32
    vle64.v v18, (t5)
    addi t5, t5, 32
    vle64.v v19, (t5)
    addi t5, t5, 32
    vle64.v v20, (t5)
    addi t5, t5, 32
    vle64.v v21, (t5)
    addi t5, t5, 32
    vle64.v v22, (t5)
    addi t5, t5, 32
    vle64.v v23, (t5)
    addi t5, t5, 32
    vle64.v v24, (t5)
    addi t5, t5, 32
    vle64.v v25, (t5)
    la t6, .Lrc
    /* round 0 */
    vxor.vv v26, v1, v6
    vxor.vv v27, v2, v7
    vxor.vv v28, v3, v8
    vxor.vv v29, v4, v9
    vxor.vv v30, v5, v10
    vxor.vv v26, v26, v11
    vxor.vv v27, v27, v12
    vxor.vv v28, v28, v13
    vxor.vv v29, v29, v14
    vxor.vv v30, v30, v15
    vxor.vv v26, v26, v16
    vxor.vv v27, v27, v17
    vxor.vv v28, v28, v18
    vxor.vv v29, v29, v19
    vxor.vv v30, v30, v20
    vxor.vv v26, v26, v21
    vxor.vv v27, v27, v22
    vxor.vv v28, v28, v23
    vxor.vv v29, v29, v24
    vxor.vv v30, v30, v25
    vxor.vv v1, v1, v30
    vxor.vv v6, v6, v30
    vxor.vv v11, v11, v30
    vxor.vv v16, v16, v30
    vxor.vv v21, v21, v30
    vxor.vv v2, v2, v26
    vxor.vv v7, v7, v26
    vxor.vv v12, v12, v26
    vxor.vv v17, v17, v26
    vxor.vv v22, v22, v26
    vxor.vv v3, v3, v27
    vxor.vv v8, v8, v27
    vxor.vv v13, v13, v27
    vxor.vv v18, v18, v27
    vxor.vv v23, v23, v27
    vxor.vv v4, v4, v28
    vxor.vv v9, v9, v28
    vxor.vv v14, v14, v28
    vxor.vv v19, v19, v28
    vxor.vv v24, v24, v28
    vxor.vv v5, v5, v29
    vxor.vv v10, v10, v29
    vxor.vv v15, v15, v29
    vxor.vv v20, v20, v29
    vxor.vv v25, v25, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v6, v6, v27
    vxor.vv v11, v11, v27
    vxor.vv v16, v16, v27
    vxor.vv v21, v21, v27
    vxor.vv v2, v2, v28
    vxor.vv v7, v7, v28
    vxor.vv v12, v12, v28
    vxor.vv v17, v17, v28
    vxor.vv v22, v22, v28
    vxor.vv v3, v3, v29
    vxor.vv v8, v8, v29
    vxor.vv v13, v13, v29
    vxor.vv v18, v18, v29
    vxor.vv v23, v23, v29
    vxor.vv v4, v4, v30
    vxor.vv v9, v9, v30
    vxor.vv v14, v14, v30
    vxor.vv v19, v19, v30
    vxor.vv v24, v24, v30
    vxor.vv v5, v5, v26
    vxor.vv v10, v10, v26
    vxor.vv v15, v15, v26
    vxor.vv v20, v20, v26
    vxor.vv v25, v25, v26
    vror.vi v2, v2, 63
    vror.vi v3, v3, 2
    vror.vi v4, v4, 36
    vror.vi v5, v5, 37
    vror.vi v6, v6, 28
    vror.vi v7, v7, 20
    vror.vi v8, v8, 58
    vror.vi v9, v9, 9
    vror.vi v10, v10, 44
    vror.vi v11, v11, 61
    vror.vi v12, v12, 54
    vror.vi v13, v13, 21
    vror.vi v14, v14, 39
    vror.vi v15, v15, 25
    vror.vi v16, v16, 23
    vror.vi v17, v17, 19
    vror.vi v18, v18, 49
    vror.vi v19, v19, 43
    vror.vi v20, v20, 56
    vror.vi v21, v21, 46
    vror.vi v22, v22, 62
    vror.vi v23, v23, 3
    vror.vi v24, v24, 8
    vror.vi v25, v25, 50
    vnot.v v26, v1
    vnot.v v29, v4
    vand.vv v26, v26, v7
    vand.vv v29, v29, v10
    vnot.v v27, v25
    vnot.v v30, v23
    vand.vv v27, v27, v1
    vand.vv v30, v30, v4
    vnot.v v28, v19
    vnot.v v31, v17
    vand.vv v28, v28, v25
    vand.vv v31, v31, v23
    vxor.vv v25, v25, v26
    vxor.vv v23, v23, v29
    vnot.v v26, v13
    vnot.v v29, v11
    vand.vv v26, v26, v19
    vand.vv v29, v29, v17
    vxor.vv v19, v19, v27
    vxor.vv v17, v17, v30
    vnot.v v27, v7
    vnot.v v30, v10
    vand.vv v27, v27, v13
    vand.vv v30, v30, v11
    vxor.vv v13, v13, v28
    vxor.vv v11, v11, v31
    vxor.vv v7, v7, v26
    vxor.vv v10, v10, v29
    vxor.vv v1, v1, v27
    vxor.vv v4, v4, v30
    vnot.v v26, v2
    vnot.v v29, v5
    vand.vv v26, v26, v8
    vand.vv v29, v29, v6
    vnot.v v27, v21
    vnot.v v30, v24
    vand.vv v27, v27, v2
    vand.vv v30, v30, v5
    vnot.v v28, v20
    vnot.v v31, v18
    vand.vv v28, v28, v21
    vand.vv v31, v31, v24
    vxor.vv v21, v21, v26
    vxor.vv v24, v24, v29
    vnot.v v26, v14
    vnot.v v29, v12
    vand.vv v26, v26, v20
    vand.vv v29, v29, v18
    vxor.vv v20, v20, v27
    vxor.vv v18, v18, v30
    vnot.v v27, v8
    vnot.v v30, v6
    vand.vv v27, v27, v14
    vand.vv v30, v30, v12
    vxor.vv v14, v14, v28
    vxor.vv v12, v12, v31
    vxor.vv v8, v8, v26
    vxor.vv v6, v6, v29
    vxor.vv v2, v2, v27
    vxor.vv v5, v5, v30
    vnot.v v26, v3
    vand.vv v26, v26, v9
    vnot.v v27, v22
    vand.vv v27, v27, v3
    vnot.v v28, v16
    vand.vv v28, v28, v22
    vxor.vv v22, v22, v26
    vnot.v v26, v15
    vand.vv v26, v26, v16
    vxor.vv v16, v16, v27
    vnot.v v27, v9
    vand.vv v27, v27, v15
    vxor.vv v15, v15, v28
    vxor.vv v9, v9, v26
    vxor.vv v3, v3, v27
    ld t0, 0(t6)
    vxor.vx v1, v1, t0
    /* round 1 */
    vxor.vv v26, v1, v4
    vxor.vv v27, v7, v10
    vxor.vv v28, v13, v11
    vxor.vv v29, v19, v17
    vxor.vv v30, v25, v23
    vxor.vv v26, v26, v2
    vxor.vv v27, v27, v8
    vxor.vv v28, v28, v14
    vxor.vv v29, v29, v20
    vxor.vv v30, v30, v21
    vxor.vv v26, v26, v5
    vxor.vv v27, v27, v6
    vxor.vv v28, v28, v12
    vxor.vv v29, v29, v18
    vxor.vv v30, v30, v24
    vxor.vv v26, v26, v3
    vxor.vv v27, v27, v9
    vxor.vv v28, v28, v15
    vxor.vv v29, v29, v16
    vxor.vv v30, v30, v22
    vxor.vv v1, v1, v30
    vxor.vv v4, v4, v30
    vxor.vv v2, v2, v30
    vxor.vv v5, v5, v30
    vxor.vv v3, v3, v30
    vxor.vv v7, v7, v26
    vxor.vv v10, v10, v26
    vxor.vv v8, v8, v26
    vxor.vv v6, v6, v26
    vxor.vv v9, v9, v26
    vxor.vv v13, v13, v27
    vxor.vv v11, v11, v27
    vxor.vv v14, v14, v27
    vxor.vv v12, v12, v27
    vxor.vv v15, v15, v27
    vxor.vv v19, v19, v28
    vxor.vv v17, v17, v28
    vxor.vv v20, v20, v28
    vxor.vv v18, v18, v28
    vxor.vv v16, v16, v28
    vxor.vv v25, v25, v29
    vxor.vv v23, v23, v29
    vxor.vv v21, v21, v29
    vxor.vv v24, v24, v29
    vxor.vv v22, v22, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v4, v4, v27
    vxor.vv v2, v2, v27
    vxor.vv v5, v5, v27
    vxor.vv v3, v3, v27
    vxor.vv v7, v7, v28
    vxor.vv v10, v10, v28
    vxor.vv v8, v8, v28
    vxor.vv v6, v6, v28
    vxor.vv v9, v9, v28
    vxor.vv v13, v13, v29
    vxor.vv v11, v11, v29
    vxor.vv v14, v14, v29
    vxor.vv v12, v12, v29
    vxor.vv v15, v15, v29
    vxor.vv v19, v19, v30
    vxor.vv v17, v17, v30
    vxor.vv v20, v20, v30
    vxor.vv v18, v18, v30
    vxor.vv v16, v16, v30
    vxor.vv v25, v25, v26
    vxor.vv v23, v23, v26
    vxor.vv v21, v21, v26
    vxor.vv v24, v24, v26
    vxor.vv v22, v22, v26
    vror.vi v7, v7, 63
    vror.vi v13, v13, 2
    vror.vi v19, v19, 36
    vror.vi v25, v25, 37
    vror.vi v4, v4, 28
    vror.vi v10, v10, 20
    vror.vi v11, v11, 58
    vror.vi v17, v17, 9
    vror.vi v23, v23, 44
    vror.vi v2, v2, 61
    vror.vi v8, v8, 54
    vror.vi v14, v14, 21
    vror.vi v20, v20, 39
    vror.vi v21, v21, 25
    vror.vi v5, v5, 23
    vror.vi v6, v6, 19
    vror.vi v12, v12, 49
    vror.vi v18, v18, 43
    vror.vi v24, v24, 56
    vror.vi v3, v3, 46
    vror.vi v9, v9, 62
    vror.vi v15, v15, 3
    vror.vi v16, v16, 8
    vror.vi v22, v22, 50
    vnot.v v26, v1
    vnot.v v29, v19
    vand.vv v26, v26, v10
    vand.vv v29, v29, v23
    vnot.v v27, v22
    vnot.v v30, v15
    vand.vv v27, v27, v1
    vand.vv v30, v30, v19
    vnot.v v28, v18
    vnot.v v31, v6
    vand.vv v28, v28, v22
    vand.vv v31, v31, v15
    vxor.vv v22, v22, v26
    vxor.vv v15, v15, v29
    vnot.v v26, v14
    vnot.v v29, v2
    vand.vv v26, v26, v18
    vand.vv v29, v29, v6
    vxor.vv v18, v18, v27
    vxor.vv v6, v6, v30
    vnot.v v27, v10
    vnot.v v30, v23
    vand.vv v27, v27, v14
    vand.vv v30, v30, v2
    vxor.vv v14, v14, v28
    vxor.vv v2, v2, v31
    vxor.vv v10, v10, v26
    vxor.vv v23, v23, v29
    vxor.vv v1, v1, v27
    vxor.vv v19, v19, v30
    vnot.v v26, v7
    vnot.v v29, v25
    vand.vv v26, v26, v11
    vand.vv v29, v29, v4
    vnot.v v27, v3
    vnot.v v30, v16
    vand.vv v27, v27, v7
    vand.vv v30, v30, v25
    vnot.v v28, v24
    vnot.v v31, v12
    vand.vv v28, v28, v3
    vand.vv v31, v31, v16
    vxor.vv v3, v3, v26
    vxor.vv v16, v16, v29
    vnot.v v26, v20
    vnot.v v29, v8
    vand.vv v26, v26, v24
    vand.vv v29, v29, v12
    vxor.vv v24, v24, v27
    vxor.vv v12, v12, v30
    vnot.v v27, v11
    vnot.v v30, v4
    vand.vv v27, v27, v20
    vand.vv v30, v30, v8
    vxor.vv v20, v20, v28
    vxor.vv v8, v8, v31
    vxor.vv v11, v11, v26
    vxor.vv v4, v4, v29
    vxor.vv v7, v7, v27
    vxor.vv v25, v25, v30
    vnot.v v26, v13
    vand.vv v26, v26, v17
    vnot.v v27, v9
    vand.vv v27, v27, v13
    vnot.v v28, v5
    vand.vv v28, v28, v9
    vxor.vv v9, v9, v26
    vnot.v v26, v21
    vand.vv v26, v26, v5
    vxor.vv v5, v5, v27
    vnot.v v27, v17
    vand.vv v27, v27, v21
    vxor.vv v21, v21, v28
    vxor.vv v17, v17, v26
    vxor.vv v13, v13, v27
    ld t0, 8(t6)
    vxor.vx v1, v1, t0
    /* round 2 */
    vxor.vv v26, v1, v19
    vxor.vv v27, v10, v23
    vxor.vv v28, v14, v2
    vxor.vv v29, v18, v6
    vxor.vv v30, v22, v15
    vxor.vv v26, v26, v7
    vxor.vv v27, v27, v11
    vxor.vv v28, v28, v20
    vxor.vv v29, v29, v24
    vxor.vv v30, v30, v3
    vxor.vv v26, v26, v25
    vxor.vv v27, v27, v4
    vxor.vv v28, v28, v8
    vxor.vv v29, v29, v12
    vxor.vv v30, v30, v16
    vxor.vv v26, v26, v13
    vxor.vv v27, v27, v17
    vxor.vv v28, v28, v21
    vxor.vv v29, v29, v5
    vxor.vv v30, v30, v9
    vxor.vv v1, v1, v30
    vxor.vv v19, v19, v30
    vxor.vv v7, v7, v30
    vxor.vv v25, v25, v30
    vxor.vv v13, v13, v30
    vxor.vv v10, v10, v26
    vxor.vv v23, v23, v26
    vxor.vv v11, v11, v26
    vxor.vv v4, v4, v26
    vxor.vv v17, v17, v26
    vxor.vv v14, v14, v27
    vxor.vv v2, v2, v27
    vxor.vv v20, v20, v27
    vxor.vv v8, v8, v27
    vxor.vv v21, v21, v27
    vxor.vv v18, v18, v28
    vxor.vv v6, v6, v28
    vxor.vv v24, v24, v28
    vxor.vv v12, v12, v28
    vxor.vv v5, v5, v28
    vxor.vv v22, v22, v29
    vxor.vv v15, v15, v29
    vxor.vv v3, v3, v29
    vxor.vv v16, v16, v29
    vxor.vv v9, v9, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v19, v19, v27
    vxor.vv v7, v7, v27
    vxor.vv v25, v25, v27
    vxor.vv v13, v13, v27
    vxor.vv v10, v10, v28
    vxor.vv v23, v23, v28
    vxor.vv v11, v11, v28
    vxor.vv v4, v4, v28
    vxor.vv v17, v17, v28
    vxor.vv v14, v14, v29
    vxor.vv v2, v2, v29
    vxor.vv v20, v20, v29
    vxor.vv v8, v8, v29
    vxor.vv v21, v21, v29
    vxor.vv v18, v18, v30
    vxor.vv v6, v6, v30
    vxor.vv v24, v24, v30
    vxor.vv v12, v12, v30
    vxor.vv v5, v5, v30
    vxor.vv v22, v22, v26
    vxor.vv v15, v15, v26
    vxor.vv v3, v3, v26
    vxor.vv v16, v16, v26
    vxor.vv v9, v9, v26
    vror.vi v10, v10, 63
    vror.vi v14, v14, 2
    vror.vi v18, v18, 36
    vror.vi v22, v22, 37
    vror.vi v19, v19, 28
    vror.vi v23, v23, 20
    vror.vi v2, v2, 58
    vror.vi v6, v6, 9
    vror.vi v15, v15, 44
    vror.vi v7, v7, 61
    vror.vi v11, v11, 54
    vror.vi v20, v20, 21
    vror.vi v24, v24, 39
    vror.vi v3, v3, 25
    vror.vi v25, v25, 23
    vror.vi v4, v4, 19
    vror.vi v8, v8, 49
    vror.vi v12, v12, 43
    vror.vi v16, v16, 56
    vror.vi v13, v13, 46
    vror.vi v17, v17, 62
    vror.vi v21, v21, 3
    vror.vi v5, v5, 8
    vror.vi v9, v9, 50
    vnot.v v26, v1
    vnot.v v29, v18
    vand.vv v26, v26, v23
    vand.vv v29, v29, v15
    vnot.v v27, v9
    vnot.v v30, v21
    vand.vv v27, v27, v1
    vand.vv v30, v30, v18
    vnot.v v28, v12
    vnot.v v31, v4
    vand.vv v28, v28, v9
    vand.vv v31, v31, v21
    vxor.vv v9, v9, v26
    vxor.vv v21, v21, v29
    vnot.v v26, v20
    vnot.v v29, v7
    vand.vv v26, v26, v12
    vand.vv v29, v29, v4
    vxor.vv v12, v12, v27
    vxor.vv v4, v4, v30
    vnot.v v27, v23
    vnot.v v30, v15
    vand.vv v27, v27, v20
    vand.vv v30, v30, v7
    vxor.vv v20, v20, v28
    vxor.vv v7, v7, v31
    vxor.vv v23, v23, v26
    vxor.vv v15, v15, v29
    vxor.vv v1, v1, v27
    vxor.vv v18, v18, v30
    vnot.v v26, v10
    vnot.v v29, v22
    vand.vv v26, v26, v2
    vand.vv v29, v29, v19
    vnot.v v27, v13
    vnot.v v30, v5
    vand.vv v27, v27, v10
    vand.vv v30, v30, v22
    vnot.v v28, v16
    vnot.v v31, v8
    vand.vv v28, v28, v13
    vand.vv v31, v31, v5
    vxor.vv v13, v13, v26
    vxor.vv v5, v5, v29
    vnot.v v26, v24
    vnot.v v29, v11
    vand.vv v26, v26, v16
    vand.vv v29, v29, v8
    vxor.vv v16, v16, v27
    vxor.vv v8, v8, v30
    vnot.v v27, v2
    vnot.v v30, v19
    vand.vv v27, v27, v24
    vand.vv v30, v30, v11
    vxor.vv v24, v24, v28
    vxor.vv v11, v11, v31
    vxor.vv v2, v2, v26
    vxor.vv v19, v19, v29
    vxor.vv v10, v10, v27
    vxor.vv v22, v22, v30
    vnot.v v26, v14
    vand.vv v26, v26, v6
    vnot.v v27, v17
    vand.vv v27, v27, v14
    vnot.v v28, v25
    vand.vv v28, v28, v17
    vxor.vv v17, v17, v26
    vnot.v v26, v3
    vand.vv v26, v26, v25
    vxor.vv v25, v25, v27
    vnot.v v27, v6
    vand.vv v27, v27, v3
    vxor.vv v3, v3, v28
    vxor.vv v6, v6, v26
    vxor.vv v14, v14, v27
    ld t0, 16(t6)
    vxor.vx v1, v1, t0
    /* round 3 */
    vxor.vv v26, v1, v18
    vxor.vv v27, v23, v15
    vxor.vv v28, v20, v7
    vxor.vv v29, v12, v4
    vxor.vv v30, v9, v21
    vxor.vv v26, v26, v10
    vxor.vv v27, v27, v2
    vxor.vv v28, v28, v24
    vxor.vv v29, v29, v16
    vxor.vv v30, v30, v13
    vxor.vv v26, v26, v22
    vxor.vv v27, v27, v19
    vxor.vv v28, v28, v11
    vxor.vv v29, v29, v8
    vxor.vv v30, v30, v5
    vxor.vv v26, v26, v14
    vxor.vv v27, v27, v6
    vxor.vv v28, v28, v3
    vxor.vv v29, v29, v25
    vxor.vv v30, v30, v17
    vxor.vv v1, v1, v30
    vxor.vv v18, v18, v30
    vxor.vv v10, v10, v30
    vxor.vv v22, v22, v30
    vxor.vv v14, v14, v30
    vxor.vv v23, v23, v26
    vxor.vv v15, v15, v26
    vxor.vv v2, v2, v26
    vxor.vv v19, v19, v26
    vxor.vv v6, v6, v26
    vxor.vv v20, v20, v27
    vxor.vv v7, v7, v27
    vxor.vv v24, v24, v27
    vxor.vv v11, v11, v27
    vxor.vv v3, v3, v27
    vxor.vv v12, v12, v28
    vxor.vv v4, v4, v28
    vxor.vv v16, v16, v28
    vxor.vv v8, v8, v28
    vxor.vv v25, v25, v28
    vxor.vv v9, v9, v29
    vxor.vv v21, v21, v29
    vxor.vv v13, v13, v29
    vxor.vv v5, v5, v29
    vxor.vv v17, v17, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v18, v18, v27
    vxor.vv v10, v10, v27
    vxor.vv v22, v22, v27
    vxor.vv v14, v14, v27
    vxor.vv v23, v23, v28
    vxor.vv v15, v15, v28
    vxor.vv v2, v2, v28
    vxor.vv v19, v19, v28
    vxor.vv v6, v6, v28
    vxor.vv v20, v20, v29
    vxor.vv v7, v7, v29
    vxor.vv v24, v24, v29
    vxor.vv v11, v11, v29
    vxor.vv v3, v3, v29
    vxor.vv v12, v12, v30
    vxor.vv v4, v4, v30
    vxor.vv v16, v16, v30
    vxor.vv v8, v8, v30
    vxor.vv v25, v25, v30
    vxor.vv v9, v9, v26
    vxor.vv v21, v21, v26
    vxor.vv v13, v13, v26
    vxor.vv v5, v5, v26
    vxor.vv v17, v17, v26
    vror.vi v23, v23, 63
    vror.vi v20, v20, 2
    vror.vi v12, v12, 36
    vror.vi v9, v9, 37
    vror.vi v18, v18, 28
    vror.vi v15, v15, 20
    vror.vi v7, v7, 58
    vror.vi v4, v4, 9
    vror.vi v21, v21, 44
    vror.vi v10, v10, 61
    vror.vi v2, v2, 54
    vror.vi v24, v24, 21
    vror.vi v16, v16, 39
    vror.vi v13, v13, 25
    vror.vi v22, v22, 23
    vror.vi v19, v19, 19
    vror.vi v11, v11, 49
    vror.vi v8, v8, 43
    vror.vi v5, v5, 56
    vror.vi v14, v14, 46
    vror.vi v6, v6, 62
    vror.vi v3, v3, 3
    vror.vi v25, v25, 8
    vror.vi v17, v17, 50
    vnot.v v26, v1
    vnot.v v29, v12
    vand.vv v26, v26, v15
    vand.vv v29, v29, v21
    vnot.v v27, v17
    vnot.v v30, v3
    vand.vv v27, v27, v1
    vand.vv v30, v30, v12
    vnot.v v28, v8
    vnot.v v31, v19
    vand.vv v28, v28, v17
    vand.vv v31, v31, v3
    vxor.vv v17, v17, v26
    vxor.vv v3, v3, v29
    vnot.v v26, v24
    vnot.v v29, v10
    vand.vv v26, v26, v8
    vand.vv v29, v29, v19
    vxor.vv v8, v8, v27
    vxor.vv v19, v19, v30
    vnot.v v27, v15
    vnot.v v30, v21
    vand.vv v27, v27, v24
    vand.vv v30, v30, v10
    vxor.vv v24, v24, v28
    vxor.vv v10, v10, v31
    vxor.vv v15, v15, v26
    vxor.vv v21, v21, v29
    vxor.vv v1, v1, v27
    vxor.vv v12, v12, v30
    vnot.v v26, v23
    vnot.v v29, v9
    vand.vv v26, v26, v7
    vand.vv v29, v29, v18
    vnot.v v27, v14
    vnot.v v30, v25
    vand.vv v27, v27, v23
    vand.vv v30, v30, v9
    vnot.v v28, v5
    vnot.v v31, v11
    vand.vv v28, v28, v14
    vand.vv v31, v31, v25
    vxor.vv v14, v14, v26
    vxor.vv v25, v25, v29
    vnot.v v26, v16
    vnot.v v29, v2
    vand.vv v26, v26, v5
    vand.vv v29, v29, v11
    vxor.vv v5, v5, v27
    vxor.vv v11, v11, v30
    vnot.v v27, v7
    vnot.v v30, v18
    vand.vv v27, v27, v16
    vand.vv v30, v30, v2
    vxor.vv v16, v16, v28
    vxor.vv v2, v2, v31
    vxor.vv v7, v7, v26
    vxor.vv v18, v18, v29
    vxor.vv v23, v23, v27
    vxor.vv v9, v9, v30
    vnot.v v26, v20
    vand.vv v26, v26, v4
    vnot.v v27, v6
    vand.vv v27, v27, v20
    vnot.v v28, v22
    vand.vv v28, v28, v6
    vxor.vv v6, v6, v26
    vnot.v v26, v13
    vand.vv v26, v26, v22
    vxor.vv v22, v22, v27
    vnot.v v27, v4
    vand.vv v27, v27, v13
    vxor.vv v13, v13, v28
    vxor.vv v4, v4, v26
    vxor.vv v20, v20, v27
    ld t0, 24(t6)
    vxor.vx v1, v1, t0
    /* round 4 */
    vxor.vv v26, v1, v12
    vxor.vv v27, v15, v21
    vxor.vv v28, v24, v10
    vxor.vv v29, v8, v19
    vxor.vv v30, v17, v3
    vxor.vv v26, v26, v23
    vxor.vv v27, v27, v7
    vxor.vv v28, v28, v16
    vxor.vv v29, v29, v5
    vxor.vv v30, v30, v14
    vxor.vv v26, v26, v9
    vxor.vv v27, v27, v18
    vxor.vv v28, v28, v2
    vxor.vv v29, v29, v11
    vxor.vv v30, v30, v25
    vxor.vv v26, v26, v20
    vxor.vv v27, v27, v4
    vxor.vv v28, v28, v13
    vxor.vv v29, v29, v22
    vxor.vv v30, v30, v6
    vxor.vv v1, v1, v30
    vxor.vv v12, v12, v30
    vxor.vv v23, v23, v30
    vxor.vv v9, v9, v30
    vxor.vv v20, v20, v30
    vxor.vv v15, v15, v26
    vxor.vv v21, v21, v26
    vxor.vv v7, v7, v26
    vxor.vv v18, v18, v26
    vxor.vv v4, v4, v26
    vxor.vv v24, v24, v27
    vxor.vv v10, v10, v27
    vxor.vv v16, v16, v27
    vxor.vv v2, v2, v27
    vxor.vv v13, v13, v27
    vxor.vv v8, v8, v28
    vxor.vv v19, v19, v28
    vxor.vv v5, v5, v28
    vxor.vv v11, v11, v28
    vxor.vv v22, v22, v28
    vxor.vv v17, v17, v29
    vxor.vv v3, v3, v29
    vxor.vv v14, v14, v29
    vxor.vv v25, v25, v29
    vxor.vv v6, v6, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v12, v12, v27
    vxor.vv v23, v23, v27
    vxor.vv v9, v9, v27
    vxor.vv v20, v20, v27
    vxor.vv v15, v15, v28
    vxor.vv v21, v21, v28
    vxor.vv v7, v7, v28
    vxor.vv v18, v18, v28
    vxor.vv v4, v4, v28
    vxor.vv v24, v24, v29
    vxor.vv v10, v10, v29
    vxor.vv v16, v16, v29
    vxor.vv v2, v2, v29
    vxor.vv v13, v13, v29
    vxor.vv v8, v8, v30
    vxor.vv v19, v19, v30
    vxor.vv v5, v5, v30
    vxor.vv v11, v11, v30
    vxor.vv v22, v22, v30
    vxor.vv v17, v17, v26
    vxor.vv v3, v3, v26
    vxor.vv v14, v14, v26
    vxor.vv v25, v25, v26
    vxor.vv v6, v6, v26
    vror.vi v15, v15, 63
    vror.vi v24, v24, 2
    vror.vi v8, v8, 36
    vror.vi v17, v17, 37
    vror.vi v12, v12, 28
    vror.vi v21, v21, 20
    vror.vi v10, v10, 58
    vror.vi v19, v19, 9
    vror.vi v3, v3, 44
    vror.vi v23, v23, 61
    vror.vi v7, v7, 54
    vror.vi v16, v16, 21
    vror.vi v5, v5, 39
    vror.vi v14, v14, 25
    vror.vi v9, v9, 23
    vror.vi v18, v18, 19
    vror.vi v2, v2, 49
    vror.vi v11, v11, 43
    vror.vi v25, v25, 56
    vror.vi v20, v20, 46
    vror.vi v4, v4, 62
    vror.vi v13, v13, 3
    vror.vi v22, v22, 8
    vror.vi v6, v6, 50
    vnot.v v26, v1
    vnot.v v29, v8
    vand.vv v26, v26, v21
    vand.vv v29, v29, v3
    vnot.v v27, v6
    vnot.v v30, v13
    vand.vv v27, v27, v1
    vand.vv v30, v30, v8
    vnot.v v28, v11
    vnot.v v31, v18
    vand.vv v28, v28, v6
    vand.vv v31, v31, v13
    vxor.vv v6, v6, v26
    vxor.vv v13, v13, v29
    vnot.v v26, v16
    vnot.v v29, v23
    vand.vv v26, v26, v11
    vand.vv v29, v29, v18
    vxor.vv v11, v11, v27
    vxor.vv v18, v18, v30
    vnot.v v27, v21
    vnot.v v30, v3
    vand.vv v27, v27, v16
    vand.vv v30, v30, v23
    vxor.vv v16, v16, v28
    vxor.vv v23, v23, v31
    vxor.vv v21, v21, v26
    vxor.vv v3, v3, v29
    vxor.vv v1, v1, v27
    vxor.vv v8, v8, v30
    vnot.v v26, v15
    vnot.v v29, v17
    vand.vv v26, v26, v10
    vand.vv v29, v29, v12
    vnot.v v27, v20
    vnot.v v30, v22
    vand.vv v27, v27, v15
    vand.vv v30, v30, v17
    vnot.v v28, v25
    vnot.v v31, v2
    vand.vv v28, v28, v20
    vand.vv v31, v31, v22
    vxor.vv v20, v20, v26
    vxor.vv v22, v22, v29
    vnot.v v26, v5
    vnot.v v29, v7
    vand.vv v26, v26, v25
    vand.vv v29, v29, v2
    vxor.vv v25, v25, v27
    vxor.vv v2, v2, v30
    vnot.v v27, v10
    vnot.v v30, v12
    vand.vv v27, v27, v5
    vand.vv v30, v30, v7
    vxor.vv v5, v5, v28
    vxor.vv v7, v7, v31
    vxor.vv v10, v10, v26
    vxor.vv v12, v12, v29
    vxor.vv v15, v15, v27
    vxor.vv v17, v17, v30
    vnot.v v26, v24
    vand.vv v26, v26, v19
    vnot.v v27, v4
    vand.vv v27, v27, v24
    vnot.v v28, v9
    vand.vv v28, v28, v4
    vxor.vv v4, v4, v26
    vnot.v v26, v14
    vand.vv v26, v26, v9
    vxor.vv v9, v9, v27
    vnot.v v27, v19
    vand.vv v27, v27, v14
    vxor.vv v14, v14, v28
    vxor.vv v19, v19, v26
    vxor.vv v24, v24, v27
    ld t0, 32(t6)
    vxor.vx v1, v1, t0
    /* round 5 */
    vxor.vv v26, v1, v8
    vxor.vv v27, v21, v3
    vxor.vv v28, v16, v23
    vxor.vv v29, v11, v18
    vxor.vv v30, v6, v13
    vxor.vv v26, v26, v15
    vxor.vv v27, v27, v10
    vxor.vv v28, v28, v5
    vxor.vv v29, v29, v25
    vxor.vv v30, v30, v20
    vxor.vv v26, v26, v17
    vxor.vv v27, v27, v12
    vxor.vv v28, v28, v7
    vxor.vv v29, v29, v2
    vxor.vv v30, v30, v22
    vxor.vv v26, v26, v24
    vxor.vv v27, v27, v19
    vxor.vv v28, v28, v14
    vxor.vv v29, v29, v9
    vxor.vv v30, v30, v4
    vxor.vv v1, v1, v30
    vxor.vv v8, v8, v30
    vxor.vv v15, v15, v30
    vxor.vv v17, v17, v30
    vxor.vv v24, v24, v30
    vxor.vv v21, v21, v26
    vxor.vv v3, v3, v26
    vxor.vv v10, v10, v26
    vxor.vv v12, v12, v26
    vxor.vv v19, v19, v26
    vxor.vv v16, v16, v27
    vxor.vv v23, v23, v27
    vxor.vv v5, v5, v27
    vxor.vv v7, v7, v27
    vxor.vv v14, v14, v27
    vxor.vv v11, v11, v28
    vxor.vv v18, v18, v28
    vxor.vv v25, v25, v28
    vxor.vv v2, v2, v28
    vxor.vv v9, v9, v28
    vxor.vv v6, v6, v29
    vxor.vv v13, v13, v29
    vxor.vv v20, v20, v29
    vxor.vv v22, v22, v29
    vxor.vv v4, v4, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v8, v8, v27
    vxor.vv v15, v15, v27
    vxor.vv v17, v17, v27
    vxor.vv v24, v24, v27
    vxor.vv v21, v21, v28
    vxor.vv v3, v3, v28
    vxor.vv v10, v10, v28
    vxor.vv v12, v12, v28
    vxor.vv v19, v19, v28
    vxor.vv v16, v16, v29
    vxor.vv v23, v23, v29
    vxor.vv v5, v5, v29
    vxor.vv v7, v7, v29
    vxor.vv v14, v14, v29
    vxor.vv v11, v11, v30
    vxor.vv v18, v18, v30
    vxor.vv v25, v25, v30
    vxor.vv v2, v2, v30
    vxor.vv v9, v9, v30
    vxor.vv v6, v6, v26
    vxor.vv v13, v13, v26
    vxor.vv v20, v20, v26
    vxor.vv v22, v22, v26
    vxor.vv v4, v4, v26
    vror.vi v21, v21, 63
    vror.vi v16, v16, 2
    vror.vi v11, v11, 36
    vror.vi v6, v6, 37
    vror.vi v8, v8, 28
    vror.vi v3, v3, 20
    vror.vi v23, v23, 58
    vror.vi v18, v18, 9
    vror.vi v13, v13, 44
    vror.vi v15, v15, 61
    vror.vi v10, v10, 54
    vror.vi v5, v5, 21
    vror.vi v25, v25, 39
    vror.vi v20, v20, 25
    vror.vi v17, v17, 23
    vror.vi v12, v12, 19
    vror.vi v7, v7, 49
    vror.vi v2, v2, 43
    vror.vi v22, v22, 56
    vror.vi v24, v24, 46
    vror.vi v19, v19, 62
    vror.vi v14, v14, 3
    vror.vi v9, v9, 8
    vror.vi v4, v4, 50
    vnot.v v26, v1
    vnot.v v29, v11
    vand.vv v26, v26, v3
    vand.vv v29, v29, v13
    vnot.v v27, v4
    vnot.v v30, v14
    vand.vv v27, v27, v1
    vand.vv v30, v30, v11
    vnot.v v28, v2
    vnot.v v31, v12
    vand.vv v28, v28, v4
    vand.vv v31, v31, v14
    vxor.vv v4, v4, v26
    vxor.vv v14, v14, v29
    vnot.v v26, v5
    vnot.v v29, v15
    vand.vv v26, v26, v2
    vand.vv v29, v29, v12
    vxor.vv v2, v2, v27
    vxor.vv v12, v12, v30
    vnot.v v27, v3
    vnot.v v30, v13
    vand.vv v27, v27, v5
    vand.vv v30, v30, v15
    vxor.vv v5, v5, v28
    vxor.vv v15, v15, v31
    vxor.vv v3, v3, v26
    vxor.vv v13, v13, v29
    vxor.vv v1, v1, v27
    vxor.vv v11, v11, v30
    vnot.v v26, v21
    vnot.v v29, v6
    vand.vv v26, v26, v23
    vand.vv v29, v29, v8
    vnot.v v27, v24
    vnot.v v30, v9
    vand.vv v27, v27, v21
    vand.vv v30, v30, v6
    vnot.v v28, v22
    vnot.v v31, v7
    vand.vv v28, v28, v24
    vand.vv v31, v31, v9
    vxor.vv v24, v24, v26
    vxor.vv v9, v9, v29
    vnot.v v26, v25
    vnot.v v29, v10
    vand.vv v26, v26, v22
    vand.vv v29, v29, v7
    vxor.vv v22, v22, v27
    vxor.vv v7, v7, v30
    vnot.v v27, v23
    vnot.v v30, v8
    vand.vv v27, v27, v25
    vand.vv v30, v30, v10
    vxor.vv v25, v25, v28
    vxor.vv v10, v10, v31
    vxor.vv v23, v23, v26
    vxor.vv v8, v8, v29
    vxor.vv v21, v21, v27
    vxor.vv v6, v6, v30
    vnot.v v26, v16
    vand.vv v26, v26, v18
    vnot.v v27, v19
    vand.vv v27, v27, v16
    vnot.v v28, v17
    vand.vv v28, v28, v19
    vxor.vv v19, v19, v26
    vnot.v v26, v20
    vand.vv v26, v26, v17
    vxor.vv v17, v17, v27
    vnot.v v27, v18
    vand.vv v27, v27, v20
    vxor.vv v20, v20, v28
    vxor.vv v18, v18, v26
    vxor.vv v16, v16, v27
    ld t0, 40(t6)
    vxor.vx v1, v1, t0
    /* round 6 */
    vxor.vv v26, v1, v11
    vxor.vv v27, v3, v13
    vxor.vv v28, v5, v15
    vxor.vv v29, v2, v12
    vxor.vv v30, v4, v14
    vxor.vv v26, v26, v21
    vxor.vv v27, v27, v23
    vxor.vv v28, v28, v25
    vxor.vv v29, v29, v22
    vxor.vv v30, v30, v24
    vxor.vv v26, v26, v6
    vxor.vv v27, v27, v8
    vxor.vv v28, v28, v10
    vxor.vv v29, v29, v7
    vxor.vv v30, v30, v9
    vxor.vv v26, v26, v16
    vxor.vv v27, v27, v18
    vxor.vv v28, v28, v20
    vxor.vv v29, v29, v17
    vxor.vv v30, v30, v19
    vxor.vv v1, v1, v30
    vxor.vv v11, v11, v30
    vxor.vv v21, v21, v30
    vxor.vv v6, v6, v30
    vxor.vv v16, v16, v30
    vxor.vv v3, v3, v26
    vxor.vv v13, v13, v26
    vxor.vv v23, v23, v26
    vxor.vv v8, v8, v26
    vxor.vv v18, v18, v26
    vxor.vv v5, v5, v27
    vxor.vv v15, v15, v27
    vxor.vv v25, v25, v27
    vxor.vv v10, v10, v27
    vxor.vv v20, v20, v27
    vxor.vv v2, v2, v28
    vxor.vv v12, v12, v28
    vxor.vv v22, v22, v28
    vxor.vv v7, v7, v28
    vxor.vv v17, v17, v28
    vxor.vv v4, v4, v29
    vxor.vv v14, v14, v29
    vxor.vv v24, v24, v29
    vxor.vv v9, v9, v29
    vxor.vv v19, v19, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v11, v11, v27
    vxor.vv v21, v21, v27
    vxor.vv v6, v6, v27
    vxor.vv v16, v16, v27
    vxor.vv v3, v3, v28
    vxor.vv v13, v13, v28
    vxor.vv v23, v23, v28
    vxor.vv v8, v8, v28
    vxor.vv v18, v18, v28
    vxor.vv v5, v5, v29
    vxor.vv v15, v15, v29
    vxor.vv v25, v25, v29
    vxor.vv v10, v10, v29
    vxor.vv v20, v20, v29
    vxor.vv v2, v2, v30
    vxor.vv v12, v12, v30
    vxor.vv v22, v22, v30
    vxor.vv v7, v7, v30
    vxor.vv v17, v17, v30
    vxor.vv v4, v4, v26
    vxor.vv v14, v14, v26
    vxor.vv v24, v24, v26
    vxor.vv v9, v9, v26
    vxor.vv v19, v19, v26
    vror.vi v3, v3, 63
    vror.vi v5, v5, 2
    vror.vi v2, v2, 36
    vror.vi v4, v4, 37
    vror.vi v11, v11, 28
    vror.vi v13, v13, 20
    vror.vi v15, v15, 58
    vror.vi v12, v12, 9
    vror.vi v14, v14, 44
    vror.vi v21, v21, 61
    vror.vi v23, v23, 54
    vror.vi v25, v25, 21
    vror.vi v22, v22, 39
    vror.vi v24, v24, 25
    vror.vi v6, v6, 23
    vror.vi v8, v8, 19
    vror.vi v10, v10, 49
    vror.vi v7, v7, 43
    vror.vi v9, v9, 56
    vror.vi v16, v16, 46
    vror.vi v18, v18, 62
    vror.vi v20, v20, 3
    vror.vi v17, v17, 8
    vror.vi v19, v19, 50
    vnot.v v26, v1
    vnot.v v29, v2
    vand.vv v26, v26, v13
    vand.vv v29, v29, v14
    vnot.v v27, v19
    vnot.v v30, v20
    vand.vv v27, v27, v1
    vand.vv v30, v30, v2
    vnot.v v28, v7
    vnot.v v31, v8
    vand.vv v28, v28, v19
    vand.vv v31, v31, v20
    vxor.vv v19, v19, v26
    vxor.vv v20, v20, v29
    vnot.v v26, v25
    vnot.v v29, v21
    vand.vv v26, v26, v7
    vand.vv v29, v29, v8
    vxor.vv v7, v7, v27
    vxor.vv v8, v8, v30
    vnot.v v27, v13
    vnot.v v30, v14
    vand.vv v27, v27, v25
    vand.vv v30, v30, v21
    vxor.vv v25, v25, v28
    vxor.vv v21, v21, v31
    vxor.vv v13, v13, v26
    vxor.vv v14, v14, v29
    vxor.vv v1, v1, v27
    vxor.vv v2, v2, v30
    vnot.v v26, v3
    vnot.v v29, v4
    vand.vv v26, v26, v15
    vand.vv v29, v29, v11
    vnot.v v27, v16
    vnot.v v30, v17
    vand.vv v27, v27, v3
    vand.vv v30, v30, v4
    vnot.v v28, v9
    vnot.v v31, v10
    vand.vv v28, v28, v16
    vand.vv v31, v31, v17
    vxor.vv v16, v16, v26
    vxor.vv v17, v17, v29
    vnot.v v26, v22
    vnot.v v29, v23
    vand.vv v26, v26, v9
    vand.vv v29, v29, v10
    vxor.vv v9, v9, v27
    vxor.vv v10, v10, v30
    vnot.v v27, v15
    vnot.v v30, v11
    vand.vv v27, v27, v22
    vand.vv v30, v30, v23
    vxor.vv v22, v22, v28
    vxor.vv v23, v23, v31
    vxor.vv v15, v15, v26
    vxor.vv v11, v11, v29
    vxor.vv v3, v3, v27
    vxor.vv v4, v4, v30
    vnot.v v26, v5
    vand.vv v26, v26, v12
    vnot.v v27, v18
    vand.vv v27, v27, v5
    vnot.v v28, v6
    vand.vv v28, v28, v18
    vxor.vv v18, v18, v26
    vnot.v v26, v24
    vand.vv v26, v26, v6
    vxor.vv v6, v6, v27
    vnot.v v27, v12
    vand.vv v27, v27, v24
    vxor.vv v24, v24, v28
    vxor.vv v12, v12, v26
    vxor.vv v5, v5, v27
    ld t0, 48(t6)
    vxor.vx v1, v1, t0
    /* round 7 */
    vxor.vv v26, v1, v2
    vxor.vv v27, v13, v14
    vxor.vv v28, v25, v21
    vxor.vv v29, v7, v8
    vxor.vv v30, v19, v20
    vxor.vv v26, v26, v3
    vxor.vv v27, v27, v15
    vxor.vv v28, v28, v22
    vxor.vv v29, v29, v9
    vxor.vv v30, v30, v16
    vxor.vv v26, v26, v4
    vxor.vv v27, v27, v11
    vxor.vv v28, v28, v23
    vxor.vv v29, v29, v10
    vxor.vv v30, v30, v17
    vxor.vv v26, v26, v5
    vxor.vv v27, v27, v12
    vxor.vv v28, v28, v24
    vxor.vv v29, v29, v6
    vxor.vv v30, v30, v18
    vxor.vv v1, v1, v30
    vxor.vv v2, v2, v30
    vxor.vv v3, v3, v30
    vxor.vv v4, v4, v30
    vxor.vv v5, v5, v30
    vxor.vv v13, v13, v26
    vxor.vv v14, v14, v26
    vxor.vv v15, v15, v26
    vxor.vv v11, v11, v26
    vxor.vv v12, v12, v26
    vxor.vv v25, v25, v27
    vxor.vv v21, v21, v27
    vxor.vv v22, v22, v27
    vxor.vv v23, v23, v27
    vxor.vv v24, v24, v27
    vxor.vv v7, v7, v28
    vxor.vv v8, v8, v28
    vxor.vv v9, v9, v28
    vxor.vv v10, v10, v28
    vxor.vv v6, v6, v28
    vxor.vv v19, v19, v29
    vxor.vv v20, v20, v29
    vxor.vv v16, v16, v29
    vxor.vv v17, v17, v29
    vxor.vv v18, v18, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v2, v2, v27
    vxor.vv v3, v3, v27
    vxor.vv v4, v4, v27
    vxor.vv v5, v5, v27
    vxor.vv v13, v13, v28
    vxor.vv v14, v14, v28
    vxor.vv v15, v15, v28
    vxor.vv v11, v11, v28
    vxor.vv v12, v12, v28
    vxor.vv v25, v25, v29
    vxor.vv v21, v21, v29
    vxor.vv v22, v22, v29
    vxor.vv v23, v23, v29
    vxor.vv v24, v24, v29
    vxor.vv v7, v7, v30
    vxor.vv v8, v8, v30
    vxor.vv v9, v9, v30
    vxor.vv v10, v10, v30
    vxor.vv v6, v6, v30
    vxor.vv v19, v19, v26
    vxor.vv v20, v20, v26
    vxor.vv v16, v16, v26
    vxor.vv v17, v17, v26
    vxor.vv v18, v18, v26
    vror.vi v13, v13, 63
    vror.vi v25, v25, 2
    vror.vi v7, v7, 36
    vror.vi v19, v19, 37
    vror.vi v2, v2, 28
    vror.vi v14, v14, 20
    vror.vi v21, v21, 58
    vror.vi v8, v8, 9
    vror.vi v20, v20, 44
    vror.vi v3, v3, 61
    vror.vi v15, v15, 54
    vror.vi v22, v22, 21
    vror.vi v9, v9, 39
    vror.vi v16, v16, 25
    vror.vi v4, v4, 23
    vror.vi v11, v11, 19
    vror.vi v23, v23, 49
    vror.vi v10, v10, 43
    vror.vi v17, v17, 56
    vror.vi v5, v5, 46
    vror.vi v12, v12, 62
    vror.vi v24, v24, 3
    vror.vi v6, v6, 8
    vror.vi v18, v18, 50
    vnot.v v26, v1
    vnot.v v29, v7
    vand.vv v26, v26, v14
    vand.vv v29, v29, v20
    vnot.v v27, v18
    vnot.v v30, v24
    vand.vv v27, v27, v1
    vand.vv v30, v30, v7
    vnot.v v28, v10
    vnot.v v31, v11
    vand.vv v28, v28, v18
    vand.vv v31, v31, v24
    vxor.vv v18, v18, v26
    vxor.vv v24, v24, v29
    vnot.v v26, v22
    vnot.v v29, v3
    vand.vv v26, v26, v10
    vand.vv v29, v29, v11
    vxor.vv v10, v10, v27
    vxor.vv v11, v11, v30
    vnot.v v27, v14
    vnot.v v30, v20
    vand.vv v27, v27, v22
    vand.vv v30, v30, v3
    vxor.vv v22, v22, v28
    vxor.vv v3, v3, v31
    vxor.vv v14, v14, v26
    vxor.vv v20, v20, v29
    vxor.vv v1, v1, v27
    vxor.vv v7, v7, v30
    vnot.v v26, v13
    vnot.v v29, v19
    vand.vv v26, v26, v21
    vand.vv v29, v29, v2
    vnot.v v27, v5
    vnot.v v30, v6
    vand.vv v27, v27, v13
    vand.vv v30, v30, v19
    vnot.v v28, v17
    vnot.v v31, v23
    vand.vv v28, v28, v5
    vand.vv v31, v31, v6
    vxor.vv v5, v5, v26
    vxor.vv v6, v6, v29
    vnot.v v26, v9
    vnot.v v29, v15
    vand.vv v26, v26, v17
    vand.vv v29, v29, v23
    vxor.vv v17, v17, v27
    vxor.vv v23, v23, v30
    vnot.v v27, v21
    vnot.v v30, v2
    vand.vv v27, v27, v9
    vand.vv v30, v30, v15
    vxor.vv v9, v9, v28
    vxor.vv v15, v15, v31
    vxor.vv v21, v21, v26
    vxor.vv v2, v2, v29
    vxor.vv v13, v13, v27
    vxor.vv v19, v19, v30
    vnot.v v26, v25
    vand.vv v26, v26, v8
    vnot.v v27, v12
    vand.vv v27, v27, v25
    vnot.v v28, v4
    vand.vv v28, v28, v12
    vxor.vv v12, v12, v26
    vnot.v v26, v16
    vand.vv v26, v26, v4
    vxor.vv v4, v4, v27
    vnot.v v27, v8
    vand.vv v27, v27, v16
    vxor.vv v16, v16, v28
    vxor.vv v8, v8, v26
    vxor.vv v25, v25, v27
    ld t0, 56(t6)
    vxor.vx v1, v1, t0
    /* round 8 */
    vxor.vv v26, v1, v7
    vxor.vv v27, v14, v20
    vxor.vv v28, v22, v3
    vxor.vv v29, v10, v11
    vxor.vv v30, v18, v24
    vxor.vv v26, v26, v13
    vxor.vv v27, v27, v21
    vxor.vv v28, v28, v9
    vxor.vv v29, v29, v17
    vxor.vv v30, v30, v5
    vxor.vv v26, v26, v19
    vxor.vv v27, v27, v2
    vxor.vv v28, v28, v15
    vxor.vv v29, v29, v23
    vxor.vv v30, v30, v6
    vxor.vv v26, v26, v25
    vxor.vv v27, v27, v8
    vxor.vv v28, v28, v16
    vxor.vv v29, v29, v4
    vxor.vv v30, v30, v12
    vxor.vv v1, v1, v30
    vxor.vv v7, v7, v30
    vxor.vv v13, v13, v30
    vxor.vv v19, v19, v30
    vxor.vv v25, v25, v30
    vxor.vv v14, v14, v26
    vxor.vv v20, v20, v26
    vxor.vv v21, v21, v26
    vxor.vv v2, v2, v26
    vxor.vv v8, v8, v26
    vxor.vv v22, v22, v27
    vxor.vv v3, v3, v27
    vxor.vv v9, v9, v27
    vxor.vv v15, v15, v27
    vxor.vv v16, v16, v27
    vxor.vv v10, v10, v28
    vxor.vv v11, v11, v28
    vxor.vv v17, v17, v28
    vxor.vv v23, v23, v28
    vxor.vv v4, v4, v28
    vxor.vv v18, v18, v29
    vxor.vv v24, v24, v29
    vxor.vv v5, v5, v29
    vxor.vv v6, v6, v29
    vxor.vv v12, v12, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v7, v7, v27
    vxor.vv v13, v13, v27
    vxor.vv v19, v19, v27
    vxor.vv v25, v25, v27
    vxor.vv v14, v14, v28
    vxor.vv v20, v20, v28
    vxor.vv v21, v21, v28
    vxor.vv v2, v2, v28
    vxor.vv v8, v8, v28
    vxor.vv v22, v22, v29
    vxor.vv v3, v3, v29
    vxor.vv v9, v9, v29
    vxor.vv v15, v15, v29
    vxor.vv v16, v16, v29
    vxor.vv v10, v10, v30
    vxor.vv v11, v11, v30
    vxor.vv v17, v17, v30
    vxor.vv v23, v23, v30
    vxor.vv v4, v4, v30
    vxor.vv v18, v18, v26
    vxor.vv v24, v24, v26
    vxor.vv v5, v5, v26
    vxor.vv v6, v6, v26
    vxor.vv v12, v12, v26
    vror.vi v14, v14, 63
    vror.vi v22, v22, 2
    vror.vi v10, v10, 36
    vror.vi v18, v18, 37
    vror.vi v7, v7, 28
    vror.vi v20, v20, 20
    vror.vi v3, v3, 58
    vror.vi v11, v11, 9
    vror.vi v24, v24, 44
    vror.vi v13, v13, 61
    vror.vi v21, v21, 54
    vror.vi v9, v9, 21
    vror.vi v17, v17, 39
    vror.vi v5, v5, 25
    vror.vi v19, v19, 23
    vror.vi v2, v2, 19
    vror.vi v15, v15, 49
    vror.vi v23, v23, 43
    vror.vi v6, v6, 56
    vror.vi v25, v25, 46
    vror.vi v8, v8, 62
    vror.vi v16, v16, 3
    vror.vi v4, v4, 8
    vror.vi v12, v12, 50
    vnot.v v26, v1
    vnot.v v29, v10
    vand.vv v26, v26, v20
    vand.vv v29, v29, v24
    vnot.v v27, v12
    vnot.v v30, v16
    vand.vv v27, v27, v1
    vand.vv v30, v30, v10
    vnot.v v28, v23
    vnot.v v31, v2
    vand.vv v28, v28, v12
    vand.vv v31, v31, v16
    vxor.vv v12, v12, v26
    vxor.vv v16, v16, v29
    vnot.v v26, v9
    vnot.v v29, v13
    vand.vv v26, v26, v23
    vand.vv v29, v29, v2
    vxor.vv v23, v23, v27
    vxor.vv v2, v2, v30
    vnot.v v27, v20
    vnot.v v30, v24
    vand.vv v27, v27, v9
    vand.vv v30, v30, v13
    vxor.vv v9, v9, v28
    vxor.vv v13, v13, v31
    vxor.vv v20, v20, v26
    vxor.vv v24, v24, v29
    vxor.vv v1, v1, v27
    vxor.vv v10, v10, v30
    vnot.v v26, v14
    vnot.v v29, v18
    vand.vv v26, v26, v3
    vand.vv v29, v29, v7
    vnot.v v27, v25
    vnot.v v30, v4
    vand.vv v27, v27, v14
    vand.vv v30, v30, v18
    vnot.v v28, v6
    vnot.v v31, v15
    vand.vv v28, v28, v25
    vand.vv v31, v31, v4
    vxor.vv v25, v25, v26
    vxor.vv v4, v4, v29
    vnot.v v26, v17
    vnot.v v29, v21
    vand.vv v26, v26, v6
    vand.vv v29, v29, v15
    vxor.vv v6, v6, v27
    vxor.vv v15, v15, v30
    vnot.v v27, v3
    vnot.v v30, v7
    vand.vv v27, v27, v17
    vand.vv v30, v30, v21
    vxor.vv v17, v17, v28
    vxor.vv v21, v21, v31
    vxor.vv v3, v3, v26
    vxor.vv v7, v7, v29
    vxor.vv v14, v14, v27
    vxor.vv v18, v18, v30
    vnot.v v26, v22
    vand.vv v26, v26, v11
    vnot.v v27, v8
    vand.vv v27, v27, v22
    vnot.v v28, v19
    vand.vv v28, v28, v8
    vxor.vv v8, v8, v26
    vnot.v v26, v5
    vand.vv v26, v26, v19
    vxor.vv v19, v19, v27
    vnot.v v27, v11
    vand.vv v27, v27, v5
    vxor.vv v5, v5, v28
    vxor.vv v11, v11, v26
    vxor.vv v22, v22, v27
    ld t0, 64(t6)
    vxor.vx v1, v1, t0
    /* round 9 */
    vxor.vv v26, v1, v10
    vxor.vv v27, v20, v24
    vxor.vv v28, v9, v13
    vxor.vv v29, v23, v2
    vxor.vv v30, v12, v16
    vxor.vv v26, v26, v14
    vxor.vv v27, v27, v3
    vxor.vv v28, v28, v17
    vxor.vv v29, v29, v6
    vxor.vv v30, v30, v25
    vxor.vv v26, v26, v18
    vxor.vv v27, v27, v7
    vxor.vv v28, v28, v21
    vxor.vv v29, v29, v15
    vxor.vv v30, v30, v4
    vxor.vv v26, v26, v22
    vxor.vv v27, v27, v11
    vxor.vv v28, v28, v5
    vxor.vv v29, v29, v19
    vxor.vv v30, v30, v8
    vxor.vv v1, v1, v30
    vxor.vv v10, v10, v30
    vxor.vv v14, v14, v30
    vxor.vv v18, v18, v30
    vxor.vv v22, v22, v30
    vxor.vv v20, v20, v26
    vxor.vv v24, v24, v26
    vxor.vv v3, v3, v26
    vxor.vv v7, v7, v26
    vxor.vv v11, v11, v26
    vxor.vv v9, v9, v27
    vxor.vv v13, v13, v27
    vxor.vv v17, v17, v27
    vxor.vv v21, v21, v27
    vxor.vv v5, v5, v27
    vxor.vv v23, v23, v28
    vxor.vv v2, v2, v28
    vxor.vv v6, v6, v28
    vxor.vv v15, v15, v28
    vxor.vv v19, v19, v28
    vxor.vv v12, v12, v29
    vxor.vv v16, v16, v29
    vxor.vv v25, v25, v29
    vxor.vv v4, v4, v29
    vxor.vv v8, v8, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v10, v10, v27
    vxor.vv v14, v14, v27
    vxor.vv v18, v18, v27
    vxor.vv v22, v22, v27
    vxor.vv v20, v20, v28
    vxor.vv v24, v24, v28
    vxor.vv v3, v3, v28
    vxor.vv v7, v7, v28
    vxor.vv v11, v11, v28
    vxor.vv v9, v9, v29
    vxor.vv v13, v13, v29
    vxor.vv v17, v17, v29
    vxor.vv v21, v21, v29
    vxor.vv v5, v5, v29
    vxor.vv v23, v23, v30
    vxor.vv v2, v2, v30
    vxor.vv v6, v6, v30
    vxor.vv v15, v15, v30
    vxor.vv v19, v19, v30
    vxor.vv v12, v12, v26
    vxor.vv v16, v16, v26
    vxor.vv v25, v25, v26
    vxor.vv v4, v4, v26
    vxor.vv v8, v8, v26
    vror.vi v20, v20, 63
    vror.vi v9, v9, 2
    vror.vi v23, v23, 36
    vror.vi v12, v12, 37
    vror.vi v10, v10, 28
    vror.vi v24, v24, 20
    vror.vi v13, v13, 58
    vror.vi v2, v2, 9
    vror.vi v16, v16, 44
    vror.vi v14, v14, 61
    vror.vi v3, v3, 54
    vror.vi v17, v17, 21
    vror.vi v6, v6, 39
    vror.vi v25, v25, 25
    vror.vi v18, v18, 23
    vror.vi v7, v7, 19
    vror.vi v21, v21, 49
    vror.vi v15, v15, 43
    vror.vi v4, v4, 56
    vror.vi v22, v22, 46
    vror.vi v11, v11, 62
    vror.vi v5, v5, 3
    vror.vi v19, v19, 8
    vror.vi v8, v8, 50
    vnot.v v26, v1
    vnot.v v29, v23
    vand.vv v26, v26, v24
    vand.vv v29, v29, v16
    vnot.v v27, v8
    vnot.v v30, v5
    vand.vv v27, v27, v1
    vand.vv v30, v30, v23
    vnot.v v28, v15
    vnot.v v31, v7
    vand.vv v28, v28, v8
    vand.vv v31, v31, v5
    vxor.vv v8, v8, v26
    vxor.vv v5, v5, v29
    vnot.v v26, v17
    vnot.v v29, v14
    vand.vv v26, v26, v15
    vand.vv v29, v29, v7
    vxor.vv v15, v15, v27
    vxor.vv v7, v7, v30
    vnot.v v27, v24
    vnot.v v30, v16
    vand.vv v27, v27, v17
    vand.vv v30, v30, v14
    vxor.vv v17, v17, v28
    vxor.vv v14, v14, v31
    vxor.vv v24, v24, v26
    vxor.vv v16, v16, v29
    vxor.vv v1, v1, v27
    vxor.vv v23, v23, v30
    vnot.v v26, v20
    vnot.v v29, v12
    vand.vv v26, v26, v13
    vand.vv v29, v29, v10
    vnot.v v27, v22
    vnot.v v30, v19
    vand.vv v27, v27, v20
    vand.vv v30, v30, v12
    vnot.v v28, v4
    vnot.v v31, v21
    vand.vv v28, v28, v22
    vand.vv v31, v31, v19
    vxor.vv v22, v22, v26
    vxor.vv v19, v19, v29
    vnot.v v26, v6
    vnot.v v29, v3
    vand.vv v26, v26, v4
    vand.vv v29, v29, v21
    vxor.vv v4, v4, v27
    vxor.vv v21, v21, v30
    vnot.v v27, v13
    vnot.v v30, v10
    vand.vv v27, v27, v6
    vand.vv v30, v30, v3
    vxor.vv v6, v6, v28
    vxor.vv v3, v3, v31
    vxor.vv v13, v13, v26
    vxor.vv v10, v10, v29
    vxor.vv v20, v20, v27
    vxor.vv v12, v12, v30
    vnot.v v26, v9
    vand.vv v26, v26, v2
    vnot.v v27, v11
    vand.vv v27, v27, v9
    vnot.v v28, v18
    vand.vv v28, v28, v11
    vxor.vv v11, v11, v26
    vnot.v v26, v25
    vand.vv v26, v26, v18
    vxor.vv v18, v18, v27
    vnot.v v27, v2
    vand.vv v27, v27, v25
    vxor.vv v25, v25, v28
    vxor.vv v2, v2, v26
    vxor.vv v9, v9, v27
    ld t0, 72(t6)
    vxor.vx v1, v1, t0
    /* round 10 */
    vxor.vv v26, v1, v23
    vxor.vv v27, v24, v16
    vxor.vv v28, v17, v14
    vxor.vv v29, v15, v7
    vxor.vv v30, v8, v5
    vxor.vv v26, v26, v20
    vxor.vv v27, v27, v13
    vxor.vv v28, v28, v6
    vxor.vv v29, v29, v4
    vxor.vv v30, v30, v22
    vxor.vv v26, v26, v12
    vxor.vv v27, v27, v10
    vxor.vv v28, v28, v3
    vxor.vv v29, v29, v21
    vxor.vv v30, v30, v19
    vxor.vv v26, v26, v9
    vxor.vv v27, v27, v2
    vxor.vv v28, v28, v25
    vxor.vv v29, v29, v18
    vxor.vv v30, v30, v11
    vxor.vv v1, v1, v30
    vxor.vv v23, v23, v30
    vxor.vv v20, v20, v30
    vxor.vv v12, v12, v30
    vxor.vv v9, v9, v30
    vxor.vv v24, v24, v26
    vxor.vv v16, v16, v26
    vxor.vv v13, v13, v26
    vxor.vv v10, v10, v26
    vxor.vv v2, v2, v26
    vxor.vv v17, v17, v27
    vxor.vv v14, v14, v27
    vxor.vv v6, v6, v27
    vxor.vv v3, v3, v27
    vxor.vv v25, v25, v27
    vxor.vv v15, v15, v28
    vxor.vv v7, v7, v28
    vxor.vv v4, v4, v28
    vxor.vv v21, v21, v28
    vxor.vv v18, v18, v28
    vxor.vv v8, v8, v29
    vxor.vv v5, v5, v29
    vxor.vv v22, v22, v29
    vxor.vv v19, v19, v29
    vxor.vv v11, v11, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v23, v23, v27
    vxor.vv v20, v20, v27
    vxor.vv v12, v12, v27
    vxor.vv v9, v9, v27
    vxor.vv v24, v24, v28
    vxor.vv v16, v16, v28
    vxor.vv v13, v13, v28
    vxor.vv v10, v10, v28
    vxor.vv v2, v2, v28
    vxor.vv v17, v17, v29
    vxor.vv v14, v14, v29
    vxor.vv v6, v6, v29
    vxor.vv v3, v3, v29
    vxor.vv v25, v25, v29
    vxor.vv v15, v15, v30
    vxor.vv v7, v7, v30
    vxor.vv v4, v4, v30
    vxor.vv v21, v21, v30
    vxor.vv v18, v18, v30
    vxor.vv v8, v8, v26
    vxor.vv v5, v5, v26
    vxor.vv v22, v22, v26
    vxor.vv v19, v19, v26
    vxor.vv v11, v11, v26
    vror.vi v24, v24, 63
    vror.vi v17, v17, 2
    vror.vi v15, v15, 36
    vror.vi v8, v8, 37
    vror.vi v23, v23, 28
    vror.vi v16, v16, 20
    vror.vi v14, v14, 58
    vror.vi v7, v7, 9
    vror.vi v5, v5, 44
    vror.vi v20, v20, 61
    vror.vi v13, v13, 54
    vror.vi v6, v6, 21
    vror.vi v4, v4, 39
    vror.vi v22, v22, 25
    vror.vi v12, v12, 23
    vror.vi v10, v10, 19
    vror.vi v3, v3, 49
    vror.vi v21, v21, 43
    vror.vi v19, v19, 56
    vror.vi v9, v9, 46
    vror.vi v2, v2, 62
    vror.vi v25, v25, 3
    vror.vi v18, v18, 8
    vror.vi v11, v11, 50
    vnot.v v26, v1
    vnot.v v29, v15
    vand.vv v26, v26, v16
    vand.vv v29, v29, v5
    vnot.v v27, v11
    vnot.v v30, v25
    vand.vv v27, v27, v1
    vand.vv v30, v30, v15
    vnot.v v28, v21
    vnot.v v31, v10
    vand.vv v28, v28, v11
    vand.vv v31, v31, v25
    vxor.vv v11, v11, v26
    vxor.vv v25, v25, v29
    vnot.v v26, v6
    vnot.v v29, v20
    vand.vv v26, v26, v21
    vand.vv v29, v29, v10
    vxor.vv v21, v21, v27
    vxor.vv v10, v10, v30
    vnot.v v27, v16
    vnot.v v30, v5
    vand.vv v27, v27, v6
    vand.vv v30, v30, v20
    vxor.vv v6, v6, v28
    vxor.vv v20, v20, v31
    vxor.vv v16, v16, v26
    vxor.vv v5, v5, v29
    vxor.vv v1, v1, v27
    vxor.vv v15, v15, v30
    vnot.v v26, v24
    vnot.v v29, v8
    vand.vv v26, v26, v14
    vand.vv v29, v29, v23
    vnot.v v27, v9
    vnot.v v30, v18
    vand.vv v27, v27, v24
    vand.vv v30, v30, v8
    vnot.v v28, v19
    vnot.v v31, v3
    vand.vv v28, v28, v9
    vand.vv v31, v31, v18
    vxor.vv v9, v9, v26
    vxor.vv v18, v18, v29
    vnot.v v26, v4
    vnot.v v29, v13
    vand.vv v26, v26, v19
    vand.vv v29, v29, v3
    vxor.vv v19, v19, v27
    vxor.vv v3, v3, v30
    vnot.v v27, v14
    vnot.v v30, v23
    vand.vv v27, v27, v4
    vand.vv v30, v30, v13
    vxor.vv v4, v4, v28
    vxor.vv v13, v13, v31
    vxor.vv v14, v14, v26
    vxor.vv v23, v23, v29
    vxor.vv v24, v24, v27
    vxor.vv v8, v8, v30
    vnot.v v26, v17
    vand.vv v26, v26, v7
    vnot.v v27, v2
    vand.vv v27, v27, v17
    vnot.v v28, v12
    vand.vv v28, v28, v2
    vxor.vv v2, v2, v26
    vnot.v v26, v22
    vand.vv v26, v26, v12
    vxor.vv v12, v12, v27
    vnot.v v27, v7
    vand.vv v27, v27, v22
    vxor.vv v22, v22, v28
    vxor.vv v7, v7, v26
    vxor.vv v17, v17, v27
    ld t0, 80(t6)
    vxor.vx v1, v1, t0
    /* round 11 */
    vxor.vv v26, v1, v15
    vxor.vv v27, v16, v5
    vxor.vv v28, v6, v20
    vxor.vv v29, v21, v10
    vxor.vv v30, v11, v25
    vxor.vv v26, v26, v24
    vxor.vv v27, v27, v14
    vxor.vv v28, v28, v4
    vxor.vv v29, v29, v19
    vxor.vv v30, v30, v9
    vxor.vv v26, v26, v8
    vxor.vv v27, v27, v23
    vxor.vv v28, v28, v13
    vxor.vv v29, v29, v3
    vxor.vv v30, v30, v18
    vxor.vv v26, v26, v17
    vxor.vv v27, v27, v7
    vxor.vv v28, v28, v22
    vxor.vv v29, v29, v12
    vxor.vv v30, v30, v2
    vxor.vv v1, v1, v30
    vxor.vv v15, v15, v30
    vxor.vv v24, v24, v30
    vxor.vv v8, v8, v30
    vxor.vv v17, v17, v30
    vxor.vv v16, v16, v26
    vxor.vv v5, v5, v26
    vxor.vv v14, v14, v26
    vxor.vv v23, v23, v26
    vxor.vv v7, v7, v26
    vxor.vv v6, v6, v27
    vxor.vv v20, v20, v27
    vxor.vv v4, v4, v27
    vxor.vv v13, v13, v27
    vxor.vv v22, v22, v27
    vxor.vv v21, v21, v28
    vxor.vv v10, v10, v28
    vxor.vv v19, v19, v28
    vxor.vv v3, v3, v28
    vxor.vv v12, v12, v28
    vxor.vv v11, v11, v29
    vxor.vv v25, v25, v29
    vxor.vv v9, v9, v29
    vxor.vv v18, v18, v29
    vxor.vv v2, v2, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v15, v15, v27
    vxor.vv v24, v24, v27
    vxor.vv v8, v8, v27
    vxor.vv v17, v17, v27
    vxor.vv v16, v16, v28
    vxor.vv v5, v5, v28
    vxor.vv v14, v14, v28
    vxor.vv v23, v23, v28
    vxor.vv v7, v7, v28
    vxor.vv v6, v6, v29
    vxor.vv v20, v20, v29
    vxor.vv v4, v4, v29
    vxor.vv v13, v13, v29
    vxor.vv v22, v22, v29
    vxor.vv v21, v21, v30
    vxor.vv v10, v10, v30
    vxor.vv v19, v19, v30
    vxor.vv v3, v3, v30
    vxor.vv v12, v12, v30
    vxor.vv v11, v11, v26
    vxor.vv v25, v25, v26
    vxor.vv v9, v9, v26
    vxor.vv v18, v18, v26
    vxor.vv v2, v2, v26
    vror.vi v16, v16, 63
    vror.vi v6, v6, 2
    vror.vi v21, v21, 36
    vror.vi v11, v11, 37
    vror.vi v15, v15, 28
    vror.vi v5, v5, 20
    vror.vi v20, v20, 58
    vror.vi v10, v10, 9
    vror.vi v25, v25, 44
    vror.vi v24, v24, 61
    vror.vi v14, v14, 54
    vror.vi v4, v4, 21
    vror.vi v19, v19, 39
    vror.vi v9, v9, 25
    vror.vi v8, v8, 23
    vror.vi v23, v23, 19
    vror.vi v13, v13, 49
    vror.vi v3, v3, 43
    vror.vi v18, v18, 56
    vror.vi v17, v17, 46
    vror.vi v7, v7, 62
    vror.vi v22, v22, 3
    vror.vi v12, v12, 8
    vror.vi v2, v2, 50
    vnot.v v26, v1
    vnot.v v29, v21
    vand.vv v26, v26, v5
    vand.vv v29, v29, v25
    vnot.v v27, v2
    vnot.v v30, v22
    vand.vv v27, v27, v1
    vand.vv v30, v30, v21
    vnot.v v28, v3
    vnot.v v31, v23
    vand.vv v28, v28, v2
    vand.vv v31, v31, v22
    vxor.vv v2, v2, v26
    vxor.vv v22, v22, v29
    vnot.v v26, v4
    vnot.v v29, v24
    vand.vv v26, v26, v3
    vand.vv v29, v29, v23
    vxor.vv v3, v3, v27
    vxor.vv v23, v23, v30
    vnot.v v27, v5
    vnot.v v30, v25
    vand.vv v27, v27, v4
    vand.vv v30, v30, v24
    vxor.vv v4, v4, v28
    vxor.vv v24, v24, v31
    vxor.vv v5, v5, v26
    vxor.vv v25, v25, v29
    vxor.vv v1, v1, v27
    vxor.vv v21, v21, v30
    vnot.v v26, v16
    vnot.v v29, v11
    vand.vv v26, v26, v20
    vand.vv v29, v29, v15
    vnot.v v27, v17
    vnot.v v30, v12
    vand.vv v27, v27, v16
    vand.vv v30, v30, v11
    vnot.v v28, v18
    vnot.v v31, v13
    vand.vv v28, v28, v17
    vand.vv v31, v31, v12
    vxor.vv v17, v17, v26
    vxor.vv v12, v12, v29
    vnot.v v26, v19
    vnot.v v29, v14
    vand.vv v26, v26, v18
    vand.vv v29, v29, v13
    vxor.vv v18, v18, v27
    vxor.vv v13, v13, v30
    vnot.v v27, v20
    vnot.v v30, v15
    vand.vv v27, v27, v19
    vand.vv v30, v30, v14
    vxor.vv v19, v19, v28
    vxor.vv v14, v14, v31
    vxor.vv v20, v20, v26
    vxor.vv v15, v15, v29
    vxor.vv v16, v16, v27
    vxor.vv v11, v11, v30
    vnot.v v26, v6
    vand.vv v26, v26, v10
    vnot.v v27, v7
    vand.vv v27, v27, v6
    vnot.v v28, v8
    vand.vv v28, v28, v7
    vxor.vv v7, v7, v26
    vnot.v v26, v9
    vand.vv v26, v26, v8
    vxor.vv v8, v8, v27
    vnot.v v27, v10
    vand.vv v27, v27, v9
    vxor.vv v9, v9, v28
    vxor.vv v10, v10, v26
    vxor.vv v6, v6, v27
    ld t0, 88(t6)
    vxor.vx v1, v1, t0
    /* round 12 */
    vxor.vv v26, v1, v21
    vxor.vv v27, v5, v25
    vxor.vv v28, v4, v24
    vxor.vv v29, v3, v23
    vxor.vv v30, v2, v22
    vxor.vv v26, v26, v16
    vxor.vv v27, v27, v20
    vxor.vv v28, v28, v19
    vxor.vv v29, v29, v18
    vxor.vv v30, v30, v17
    vxor.vv v26, v26, v11
    vxor.vv v27, v27, v15
    vxor.vv v28, v28, v14
    vxor.vv v29, v29, v13
    vxor.vv v30, v30, v12
    vxor.vv v26, v26, v6
    vxor.vv v27, v27, v10
    vxor.vv v28, v28, v9
    vxor.vv v29, v29, v8
    vxor.vv v30, v30, v7
    vxor.vv v1, v1, v30
    vxor.vv v21, v21, v30
    vxor.vv v16, v16, v30
    vxor.vv v11, v11, v30
    vxor.vv v6, v6, v30
    vxor.vv v5, v5, v26
    vxor.vv v25, v25, v26
    vxor.vv v20, v20, v26
    vxor.vv v15, v15, v26
    vxor.vv v10, v10, v26
    vxor.vv v4, v4, v27
    vxor.vv v24, v24, v27
    vxor.vv v19, v19, v27
    vxor.vv v14, v14, v27
    vxor.vv v9, v9, v27
    vxor.vv v3, v3, v28
    vxor.vv v23, v23, v28
    vxor.vv v18, v18, v28
    vxor.vv v13, v13, v28
    vxor.vv v8, v8, v28
    vxor.vv v2, v2, v29
    vxor.vv v22, v22, v29
    vxor.vv v17, v17, v29
    vxor.vv v12, v12, v29
    vxor.vv v7, v7, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v21, v21, v27
    vxor.vv v16, v16, v27
    vxor.vv v11, v11, v27
    vxor.vv v6, v6, v27
    vxor.vv v5, v5, v28
    vxor.vv v25, v25, v28
    vxor.vv v20, v20, v28
    vxor.vv v15, v15, v28
    vxor.vv v10, v10, v28
    vxor.vv v4, v4, v29
    vxor.vv v24, v24, v29
    vxor.vv v19, v19, v29
    vxor.vv v14, v14, v29
    vxor.vv v9, v9, v29
    vxor.vv v3, v3, v30
    vxor.vv v23, v23, v30
    vxor.vv v18, v18, v30
    vxor.vv v13, v13, v30
    vxor.vv v8, v8, v30
    vxor.vv v2, v2, v26
    vxor.vv v22, v22, v26
    vxor.vv v17, v17, v26
    vxor.vv v12, v12, v26
    vxor.vv v7, v7, v26
    vror.vi v5, v5, 63
    vror.vi v4, v4, 2
    vror.vi v3, v3, 36
    vror.vi v2, v2, 37
    vror.vi v21, v21, 28
    vror.vi v25, v25, 20
    vror.vi v24, v24, 58
    vror.vi v23, v23, 9
    vror.vi v22, v22, 44
    vror.vi v16, v16, 61
    vror.vi v20, v20, 54
    vror.vi v19, v19, 21
    vror.vi v18, v18, 39
    vror.vi v17, v17, 25
    vror.vi v11, v11, 23
    vror.vi v15, v15, 19
    vror.vi v14, v14, 49
    vror.vi v13, v13, 43
    vror.vi v12, v12, 56
    vror.vi v6, v6, 46
    vror.vi v10, v10, 62
    vror.vi v9, v9, 3
    vror.vi v8, v8, 8
    vror.vi v7, v7, 50
    vnot.v v26, v1
    vnot.v v29, v3
    vand.vv v26, v26, v25
    vand.vv v29, v29, v22
    vnot.v v27, v7
    vnot.v v30, v9
    vand.vv v27, v27, v1
    vand.vv v30, v30, v3
    vnot.v v28, v13
    vnot.v v31, v15
    vand.vv v28, v28, v7
    vand.vv v31, v31, v9
    vxor.vv v7, v7, v26
    vxor.vv v9, v9, v29
    vnot.v v26, v19
    vnot.v v29, v16
    vand.vv v26, v26, v13
    vand.vv v29, v29, v15
    vxor.vv v13, v13, v27
    vxor.vv v15, v15, v30
    vnot.v v27, v25
    vnot.v v30, v22
    vand.vv v27, v27, v19
    vand.vv v30, v30, v16
    vxor.vv v19, v19, v28
    vxor.vv v16, v16, v31
    vxor.vv v25, v25, v26
    vxor.vv v22, v22, v29
    vxor.vv v1, v1, v27
    vxor.vv v3, v3, v30
    vnot.v v26, v5
    vnot.v v29, v2
    vand.vv v26, v26, v24
    vand.vv v29, v29, v21
    vnot.v v27, v6
    vnot.v v30, v8
    vand.vv v27, v27, v5
    vand.vv v30, v30, v2
    vnot.v v28, v12
    vnot.v v31, v14
    vand.vv v28, v28, v6
    vand.vv v31, v31, v8
    vxor.vv v6, v6, v26
    vxor.vv v8, v8, v29
    vnot.v v26, v18
    vnot.v v29, v20
    vand.vv v26, v26, v12
    vand.vv v29, v29, v14
    vxor.vv v12, v12, v27
    vxor.vv v14, v14, v30
    vnot.v v27, v24
    vnot.v v30, v21
    vand.vv v27, v27, v18
    vand.vv v30, v30, v20
    vxor.vv v18, v18, v28
    vxor.vv v20, v20, v31
    vxor.vv v24, v24, v26
    vxor.vv v21, v21, v29
    vxor.vv v5, v5, v27
    vxor.vv v2, v2, v30
    vnot.v v26, v4
    vand.vv v26, v26, v23
    vnot.v v27, v10
    vand.vv v27, v27, v4
    vnot.v v28, v11
    vand.vv v28, v28, v10
    vxor.vv v10, v10, v26
    vnot.v v26, v17
    vand.vv v26, v26, v11
    vxor.vv v11, v11, v27
    vnot.v v27, v23
    vand.vv v27, v27, v17
    vxor.vv v17, v17, v28
    vxor.vv v23, v23, v26
    vxor.vv v4, v4, v27
    ld t0, 96(t6)
    vxor.vx v1, v1, t0
    /* round 13 */
    vxor.vv v26, v1, v3
    vxor.vv v27, v25, v22
    vxor.vv v28, v19, v16
    vxor.vv v29, v13, v15
    vxor.vv v30, v7, v9
    vxor.vv v26, v26, v5
    vxor.vv v27, v27, v24
    vxor.vv v28, v28, v18
    vxor.vv v29, v29, v12
    vxor.vv v30, v30, v6
    vxor.vv v26, v26, v2
    vxor.vv v27, v27, v21
    vxor.vv v28, v28, v20
    vxor.vv v29, v29, v14
    vxor.vv v30, v30, v8
    vxor.vv v26, v26, v4
    vxor.vv v27, v27, v23
    vxor.vv v28, v28, v17
    vxor.vv v29, v29, v11
    vxor.vv v30, v30, v10
    vxor.vv v1, v1, v30
    vxor.vv v3, v3, v30
    vxor.vv v5, v5, v30
    vxor.vv v2, v2, v30
    vxor.vv v4, v4, v30
    vxor.vv v25, v25, v26
    vxor.vv v22, v22, v26
    vxor.vv v24, v24, v26
    vxor.vv v21, v21, v26
    vxor.vv v23, v23, v26
    vxor.vv v19, v19, v27
    vxor.vv v16, v16, v27
    vxor.vv v18, v18, v27
    vxor.vv v20, v20, v27
    vxor.vv v17, v17, v27
    vxor.vv v13, v13, v28
    vxor.vv v15, v15, v28
    vxor.vv v12, v12, v28
    vxor.vv v14, v14, v28
    vxor.vv v11, v11, v28
    vxor.vv v7, v7, v29
    vxor.vv v9, v9, v29
    vxor.vv v6, v6, v29
    vxor.vv v8, v8, v29
    vxor.vv v10, v10, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v3, v3, v27
    vxor.vv v5, v5, v27
    vxor.vv v2, v2, v27
    vxor.vv v4, v4, v27
    vxor.vv v25, v25, v28
    vxor.vv v22, v22, v28
    vxor.vv v24, v24, v28
    vxor.vv v21, v21, v28
    vxor.vv v23, v23, v28
    vxor.vv v19, v19, v29
    vxor.vv v16, v16, v29
    vxor.vv v18, v18, v29
    vxor.vv v20, v20, v29
    vxor.vv v17, v17, v29
    vxor.vv v13, v13, v30
    vxor.vv v15, v15, v30
    vxor.vv v12, v12, v30
    vxor.vv v14, v14, v30
    vxor.vv v11, v11, v30
    vxor.vv v7, v7, v26
    vxor.vv v9, v9, v26
    vxor.vv v6, v6, v26
    vxor.vv v8, v8, v26
    vxor.vv v10, v10, v26
    vror.vi v25, v25, 63
    vror.vi v19, v19, 2
    vror.vi v13, v13, 36
    vror.vi v7, v7, 37
    vror.vi v3, v3, 28
    vror.vi v22, v22, 20
    vror.vi v16, v16, 58
    vror.vi v15, v15, 9
    vror.vi v9, v9, 44
    vror.vi v5, v5, 61
    vror.vi v24, v24, 54
    vror.vi v18, v18, 21
    vror.vi v12, v12, 39
    vror.vi v6, v6, 25
    vror.vi v2, v2, 23
    vror.vi v21, v21, 19
    vror.vi v20, v20, 49
    vror.vi v14, v14, 43
    vror.vi v8, v8, 56
    vror.vi v4, v4, 46
    vror.vi v23, v23, 62
    vror.vi v17, v17, 3
    vror.vi v11, v11, 8
    vror.vi v10, v10, 50
    vnot.v v26, v1
    vnot.v v29, v13
    vand.vv v26, v26, v22
    vand.vv v29, v29, v9
    vnot.v v27, v10
    vnot.v v30, v17
    vand.vv v27, v27, v1
    vand.vv v30, v30, v13
    vnot.v v28, v14
    vnot.v v31, v21
    vand.vv v28, v28, v10
    vand.vv v31, v31, v17
    vxor.vv v10, v10, v26
    vxor.vv v17, v17, v29
    vnot.v v26, v18
    vnot.v v29, v5
    vand.vv v26, v26, v14
    vand.vv v29, v29, v21
    vxor.vv v14, v14, v27
    vxor.vv v21, v21, v30
    vnot.v v27, v22
    vnot.v v30, v9
    vand.vv v27, v27, v18
    vand.vv v30, v30, v5
    vxor.vv v18, v18, v28
    vxor.vv v5, v5, v31
    vxor.vv v22, v22, v26
    vxor.vv v9, v9, v29
    vxor.vv v1, v1, v27
    vxor.vv v13, v13, v30
    vnot.v v26, v25
    vnot.v v29, v7
    vand.vv v26, v26, v16
    vand.vv v29, v29, v3
    vnot.v v27, v4
    vnot.v v30, v11
    vand.vv v27, v27, v25
    vand.vv v30, v30, v7
    vnot.v v28, v8
    vnot.v v31, v20
    vand.vv v28, v28, v4
    vand.vv v31, v31, v11
    vxor.vv v4, v4, v26
    vxor.vv v11, v11, v29
    vnot.v v26, v12
    vnot.v v29, v24
    vand.vv v26, v26, v8
    vand.vv v29, v29, v20
    vxor.vv v8, v8, v27
    vxor.vv v20, v20, v30
    vnot.v v27, v16
    vnot.v v30, v3
    vand.vv v27, v27, v12
    vand.vv v30, v30, v24
    vxor.vv v12, v12, v28
    vxor.vv v24, v24, v31
    vxor.vv v16, v16, v26
    vxor.vv v3, v3, v29
    vxor.vv v25, v25, v27
    vxor.vv v7, v7, v30
    vnot.v v26, v19
    vand.vv v26, v26, v15
    vnot.v v27, v23
    vand.vv v27, v27, v19
    vnot.v v28, v2
    vand.vv v28, v28, v23
    vxor.vv v23, v23, v26
    vnot.v v26, v6
    vand.vv v26, v26, v2
    vxor.vv v2, v2, v27
    vnot.v v27, v15
    vand.vv v27, v27, v6
    vxor.vv v6, v6, v28
    vxor.vv v15, v15, v26
    vxor.vv v19, v19, v27
    ld t0, 104(t6)
    vxor.vx v1, v1, t0
    /* round 14 */
    vxor.vv v26, v1, v13
    vxor.vv v27, v22, v9
    vxor.vv v28, v18, v5
    vxor.vv v29, v14, v21
    vxor.vv v30, v10, v17
    vxor.vv v26, v26, v25
    vxor.vv v27, v27, v16
    vxor.vv v28, v28, v12
    vxor.vv v29, v29, v8
    vxor.vv v30, v30, v4
    vxor.vv v26, v26, v7
    vxor.vv v27, v27, v3
    vxor.vv v28, v28, v24
    vxor.vv v29, v29, v20
    vxor.vv v30, v30, v11
    vxor.vv v26, v26, v19
    vxor.vv v27, v27, v15
    vxor.vv v28, v28, v6
    vxor.vv v29, v29, v2
    vxor.vv v30, v30, v23
    vxor.vv v1, v1, v30
    vxor.vv v13, v13, v30
    vxor.vv v25, v25, v30
    vxor.vv v7, v7, v30
    vxor.vv v19, v19, v30
    vxor.vv v22, v22, v26
    vxor.vv v9, v9, v26
    vxor.vv v16, v16, v26
    vxor.vv v3, v3, v26
    vxor.vv v15, v15, v26
    vxor.vv v18, v18, v27
    vxor.vv v5, v5, v27
    vxor.vv v12, v12, v27
    vxor.vv v24, v24, v27
    vxor.vv v6, v6, v27
    vxor.vv v14, v14, v28
    vxor.vv v21, v21, v28
    vxor.vv v8, v8, v28
    vxor.vv v20, v20, v28
    vxor.vv v2, v2, v28
    vxor.vv v10, v10, v29
    vxor.vv v17, v17, v29
    vxor.vv v4, v4, v29
    vxor.vv v11, v11, v29
    vxor.vv v23, v23, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v13, v13, v27
    vxor.vv v25, v25, v27
    vxor.vv v7, v7, v27
    vxor.vv v19, v19, v27
    vxor.vv v22, v22, v28
    vxor.vv v9, v9, v28
    vxor.vv v16, v16, v28
    vxor.vv v3, v3, v28
    vxor.vv v15, v15, v28
    vxor.vv v18, v18, v29
    vxor.vv v5, v5, v29
    vxor.vv v12, v12, v29
    vxor.vv v24, v24, v29
    vxor.vv v6, v6, v29
    vxor.vv v14, v14, v30
    vxor.vv v21, v21, v30
    vxor.vv v8, v8, v30
    vxor.vv v20, v20, v30
    vxor.vv v2, v2, v30
    vxor.vv v10, v10, v26
    vxor.vv v17, v17, v26
    vxor.vv v4, v4, v26
    vxor.vv v11, v11, v26
    vxor.vv v23, v23, v26
    vror.vi v22, v22, 63
    vror.vi v18, v18, 2
    vror.vi v14, v14, 36
    vror.vi v10, v10, 37
    vror.vi v13, v13, 28
    vror.vi v9, v9, 20
    vror.vi v5, v5, 58
    vror.vi v21, v21, 9
    vror.vi v17, v17, 44
    vror.vi v25, v25, 61
    vror.vi v16, v16, 54
    vror.vi v12, v12, 21
    vror.vi v8, v8, 39
    vror.vi v4, v4, 25
    vror.vi v7, v7, 23
    vror.vi v3, v3, 19
    vror.vi v24, v24, 49
    vror.vi v20, v20, 43
    vror.vi v11, v11, 56
    vror.vi v19, v19, 46
    vror.vi v15, v15, 62
    vror.vi v6, v6, 3
    vror.vi v2, v2, 8
    vror.vi v23, v23, 50
    vnot.v v26, v1
    vnot.v v29, v14
    vand.vv v26, v26, v9
    vand.vv v29, v29, v17
    vnot.v v27, v23
    vnot.v v30, v6
    vand.vv v27, v27, v1
    vand.vv v30, v30, v14
    vnot.v v28, v20
    vnot.v v31, v3
    vand.vv v28, v28, v23
    vand.vv v31, v31, v6
    vxor.vv v23, v23, v26
    vxor.vv v6, v6, v29
    vnot.v v26, v12
    vnot.v v29, v25
    vand.vv v26, v26, v20
    vand.vv v29, v29, v3
    vxor.vv v20, v20, v27
    vxor.vv v3, v3, v30
    vnot.v v27, v9
    vnot.v v30, v17
    vand.vv v27, v27, v12
    vand.vv v30, v30, v25
    vxor.vv v12, v12, v28
    vxor.vv v25, v25, v31
    vxor.vv v9, v9, v26
    vxor.vv v17, v17, v29
    vxor.vv v1, v1, v27
    vxor.vv v14, v14, v30
    vnot.v v26, v22
    vnot.v v29, v10
    vand.vv v26, v26, v5
    vand.vv v29, v29, v13
    vnot.v v27, v19
    vnot.v v30, v2
    vand.vv v27, v27, v22
    vand.vv v30, v30, v10
    vnot.v v28, v11
    vnot.v v31, v24
    vand.vv v28, v28, v19
    vand.vv v31, v31, v2
    vxor.vv v19, v19, v26
    vxor.vv v2, v2, v29
    vnot.v v26, v8
    vnot.v v29, v16
    vand.vv v26, v26, v11
    vand.vv v29, v29, v24
    vxor.vv v11, v11, v27
    vxor.vv v24, v24, v30
    vnot.v v27, v5
    vnot.v v30, v13
    vand.vv v27, v27, v8
    vand.vv v30, v30, v16
    vxor.vv v8, v8, v28
    vxor.vv v16, v16, v31
    vxor.vv v5, v5, v26
    vxor.vv v13, v13, v29
    vxor.vv v22, v22, v27
    vxor.vv v10, v10, v30
    vnot.v v26, v18
    vand.vv v26, v26, v21
    vnot.v v27, v15
    vand.vv v27, v27, v18
    vnot.v v28, v7
    vand.vv v28, v28, v15
    vxor.vv v15, v15, v26
    vnot.v v26, v4
    vand.vv v26, v26, v7
    vxor.vv v7, v7, v27
    vnot.v v27, v21
    vand.vv v27, v27, v4
    vxor.vv v4, v4, v28
    vxor.vv v21, v21, v26
    vxor.vv v18, v18, v27
    ld t0, 112(t6)
    vxor.vx v1, v1, t0
    /* round 15 */
    vxor.vv v26, v1, v14
    vxor.vv v27, v9, v17
    vxor.vv v28, v12, v25
    vxor.vv v29, v20, v3
    vxor.vv v30, v23, v6
    vxor.vv v26, v26, v22
    vxor.vv v27, v27, v5
    vxor.vv v28, v28, v8
    vxor.vv v29, v29, v11
    vxor.vv v30, v30, v19
    vxor.vv v26, v26, v10
    vxor.vv v27, v27, v13
    vxor.vv v28, v28, v16
    vxor.vv v29, v29, v24
    vxor.vv v30, v30, v2
    vxor.vv v26, v26, v18
    vxor.vv v27, v27, v21
    vxor.vv v28, v28, v4
    vxor.vv v29, v29, v7
    vxor.vv v30, v30, v15
    vxor.vv v1, v1, v30
    vxor.vv v14, v14, v30
    vxor.vv v22, v22, v30
    vxor.vv v10, v10, v30
    vxor.vv v18, v18, v30
    vxor.vv v9, v9, v26
    vxor.vv v17, v17, v26
    vxor.vv v5, v5, v26
    vxor.vv v13, v13, v26
    vxor.vv v21, v21, v26
    vxor.vv v12, v12, v27
    vxor.vv v25, v25, v27
    vxor.vv v8, v8, v27
    vxor.vv v16, v16, v27
    vxor.vv v4, v4, v27
    vxor.vv v20, v20, v28
    vxor.vv v3, v3, v28
    vxor.vv v11, v11, v28
    vxor.vv v24, v24, v28
    vxor.vv v7, v7, v28
    vxor.vv v23, v23, v29
    vxor.vv v6, v6, v29
    vxor.vv v19, v19, v29
    vxor.vv v2, v2, v29
    vxor.vv v15, v15, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v14, v14, v27
    vxor.vv v22, v22, v27
    vxor.vv v10, v10, v27
    vxor.vv v18, v18, v27
    vxor.vv v9, v9, v28
    vxor.vv v17, v17, v28
    vxor.vv v5, v5, v28
    vxor.vv v13, v13, v28
    vxor.vv v21, v21, v28
    vxor.vv v12, v12, v29
    vxor.vv v25, v25, v29
    vxor.vv v8, v8, v29
    vxor.vv v16, v16, v29
    vxor.vv v4, v4, v29
    vxor.vv v20, v20, v30
    vxor.vv v3, v3, v30
    vxor.vv v11, v11, v30
    vxor.vv v24, v24, v30
    vxor.vv v7, v7, v30
    vxor.vv v23, v23, v26
    vxor.vv v6, v6, v26
    vxor.vv v19, v19, v26
    vxor.vv v2, v2, v26
    vxor.vv v15, v15, v26
    vror.vi v9, v9, 63
    vror.vi v12, v12, 2
    vror.vi v20, v20, 36
    vror.vi v23, v23, 37
    vror.vi v14, v14, 28
    vror.vi v17, v17, 20
    vror.vi v25, v25, 58
    vror.vi v3, v3, 9
    vror.vi v6, v6, 44
    vror.vi v22, v22, 61
    vror.vi v5, v5, 54
    vror.vi v8, v8, 21
    vror.vi v11, v11, 39
    vror.vi v19, v19, 25
    vror.vi v10, v10, 23
    vror.vi v13, v13, 19
    vror.vi v16, v16, 49
    vror.vi v24, v24, 43
    vror.vi v2, v2, 56
    vror.vi v18, v18, 46
    vror.vi v21, v21, 62
    vror.vi v4, v4, 3
    vror.vi v7, v7, 8
    vror.vi v15, v15, 50
    vnot.v v26, v1
    vnot.v v29, v20
    vand.vv v26, v26, v17
    vand.vv v29, v29, v6
    vnot.v v27, v15
    vnot.v v30, v4
    vand.vv v27, v27, v1
    vand.vv v30, v30, v20
    vnot.v v28, v24
    vnot.v v31, v13
    vand.vv v28, v28, v15
    vand.vv v31, v31, v4
    vxor.vv v15, v15, v26
    vxor.vv v4, v4, v29
    vnot.v v26, v8
    vnot.v v29, v22
    vand.vv v26, v26, v24
    vand.vv v29, v29, v13
    vxor.vv v24, v24, v27
    vxor.vv v13, v13, v30
    vnot.v v27, v17
    vnot.v v30, v6
    vand.vv v27, v27, v8
    vand.vv v30, v30, v22
    vxor.vv v8, v8, v28
    vxor.vv v22, v22, v31
    vxor.vv v17, v17, v26
    vxor.vv v6, v6, v29
    vxor.vv v1, v1, v27
    vxor.vv v20, v20, v30
    vnot.v v26, v9
    vnot.v v29, v23
    vand.vv v26, v26, v25
    vand.vv v29, v29, v14
    vnot.v v27, v18
    vnot.v v30, v7
    vand.vv v27, v27, v9
    vand.vv v30, v30, v23
    vnot.v v28, v2
    vnot.v v31, v16
    vand.vv v28, v28, v18
    vand.vv v31, v31, v7
    vxor.vv v18, v18, v26
    vxor.vv v7, v7, v29
    vnot.v v26, v11
    vnot.v v29, v5
    vand.vv v26, v26, v2
    vand.vv v29, v29, v16
    vxor.vv v2, v2, v27
    vxor.vv v16, v16, v30
    vnot.v v27, v25
    vnot.v v30, v14
    vand.vv v27, v27, v11
    vand.vv v30, v30, v5
    vxor.vv v11, v11, v28
    vxor.vv v5, v5, v31
    vxor.vv v25, v25, v26
    vxor.vv v14, v14, v29
    vxor.vv v9, v9, v27
    vxor.vv v23, v23, v30
    vnot.v v26, v12
    vand.vv v26, v26, v3
    vnot.v v27, v21
    vand.vv v27, v27, v12
    vnot.v v28, v10
    vand.vv v28, v28, v21
    vxor.vv v21, v21, v26
    vnot.v v26, v19
    vand.vv v26, v26, v10
    vxor.vv v10, v10, v27
    vnot.v v27, v3
    vand.vv v27, v27, v19
    vxor.vv v19, v19, v28
    vxor.vv v3, v3, v26
    vxor.vv v12, v12, v27
    ld t0, 120(t6)
    vxor.vx v1, v1, t0
    /* round 16 */
    vxor.vv v26, v1, v20
    vxor.vv v27, v17, v6
    vxor.vv v28, v8, v22
    vxor.vv v29, v24, v13
    vxor.vv v30, v15, v4
    vxor.vv v26, v26, v9
    vxor.vv v27, v27, v25
    vxor.vv v28, v28, v11
    vxor.vv v29, v29, v2
    vxor.vv v30, v30, v18
    vxor.vv v26, v26, v23
    vxor.vv v27, v27, v14
    vxor.vv v28, v28, v5
    vxor.vv v29, v29, v16
    vxor.vv v30, v30, v7
    vxor.vv v26, v26, v12
    vxor.vv v27, v27, v3
    vxor.vv v28, v28, v19
    vxor.vv v29, v29, v10
    vxor.vv v30, v30, v21
    vxor.vv v1, v1, v30
    vxor.vv v20, v20, v30
    vxor.vv v9, v9, v30
    vxor.vv v23, v23, v30
    vxor.vv v12, v12, v30
    vxor.vv v17, v17, v26
    vxor.vv v6, v6, v26
    vxor.vv v25, v25, v26
    vxor.vv v14, v14, v26
    vxor.vv v3, v3, v26
    vxor.vv v8, v8, v27
    vxor.vv v22, v22, v27
    vxor.vv v11, v11, v27
    vxor.vv v5, v5, v27
    vxor.vv v19, v19, v27
    vxor.vv v24, v24, v28
    vxor.vv v13, v13, v28
    vxor.vv v2, v2, v28
    vxor.vv v16, v16, v28
    vxor.vv v10, v10, v28
    vxor.vv v15, v15, v29
    vxor.vv v4, v4, v29
    vxor.vv v18, v18, v29
    vxor.vv v7, v7, v29
    vxor.vv v21, v21, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v20, v20, v27
    vxor.vv v9, v9, v27
    vxor.vv v23, v23, v27
    vxor.vv v12, v12, v27
    vxor.vv v17, v17, v28
    vxor.vv v6, v6, v28
    vxor.vv v25, v25, v28
    vxor.vv v14, v14, v28
    vxor.vv v3, v3, v28
    vxor.vv v8, v8, v29
    vxor.vv v22, v22, v29
    vxor.vv v11, v11, v29
    vxor.vv v5, v5, v29
    vxor.vv v19, v19, v29
    vxor.vv v24, v24, v30
    vxor.vv v13, v13, v30
    vxor.vv v2, v2, v30
    vxor.vv v16, v16, v30
    vxor.vv v10, v10, v30
    vxor.vv v15, v15, v26
    vxor.vv v4, v4, v26
    vxor.vv v18, v18, v26
    vxor.vv v7, v7, v26
    vxor.vv v21, v21, v26
    vror.vi v17, v17, 63
    vror.vi v8, v8, 2
    vror.vi v24, v24, 36
    vror.vi v15, v15, 37
    vror.vi v20, v20, 28
    vror.vi v6, v6, 20
    vror.vi v22, v22, 58
    vror.vi v13, v13, 9
    vror.vi v4, v4, 44
    vror.vi v9, v9, 61
    vror.vi v25, v25, 54
    vror.vi v11, v11, 21
    vror.vi v2, v2, 39
    vror.vi v18, v18, 25
    vror.vi v23, v23, 23
    vror.vi v14, v14, 19
    vror.vi v5, v5, 49
    vror.vi v16, v16, 43
    vror.vi v7, v7, 56
    vror.vi v12, v12, 46
    vror.vi v3, v3, 62
    vror.vi v19, v19, 3
    vror.vi v10, v10, 8
    vror.vi v21, v21, 50
    vnot.v v26, v1
    vnot.v v29, v24
    vand.vv v26, v26, v6
    vand.vv v29, v29, v4
    vnot.v v27, v21
    vnot.v v30, v19
    vand.vv v27, v27, v1
    vand.vv v30, v30, v24
    vnot.v v28, v16
    vnot.v v31, v14
    vand.vv v28, v28, v21
    vand.vv v31, v31, v19
    vxor.vv v21, v21, v26
    vxor.vv v19, v19, v29
    vnot.v v26, v11
    vnot.v v29, v9
    vand.vv v26, v26, v16
    vand.vv v29, v29, v14
    vxor.vv v16, v16, v27
    vxor.vv v14, v14, v30
    vnot.v v27, v6
    vnot.v v30, v4
    vand.vv v27, v27, v11
    vand.vv v30, v30, v9
    vxor.vv v11, v11, v28
    vxor.vv v9, v9, v31
    vxor.vv v6, v6, v26
    vxor.vv v4, v4, v29
    vxor.vv v1, v1, v27
    vxor.vv v24, v24, v30
    vnot.v v26, v17
    vnot.v v29, v15
    vand.vv v26, v26, v22
    vand.vv v29, v29, v20
    vnot.v v27, v12
    vnot.v v30, v10
    vand.vv v27, v27, v17
    vand.vv v30, v30, v15
    vnot.v v28, v7
    vnot.v v31, v5
    vand.vv v28, v28, v12
    vand.vv v31, v31, v10
    vxor.vv v12, v12, v26
    vxor.vv v10, v10, v29
    vnot.v v26, v2
    vnot.v v29, v25
    vand.vv v26, v26, v7
    vand.vv v29, v29, v5
    vxor.vv v7, v7, v27
    vxor.vv v5, v5, v30
    vnot.v v27, v22
    vnot.v v30, v20
    vand.vv v27, v27, v2
    vand.vv v30, v30, v25
    vxor.vv v2, v2, v28
    vxor.vv v25, v25, v31
    vxor.vv v22, v22, v26
    vxor.vv v20, v20, v29
    vxor.vv v17, v17, v27
    vxor.vv v15, v15, v30
    vnot.v v26, v8
    vand.vv v26, v26, v13
    vnot.v v27, v3
    vand.vv v27, v27, v8
    vnot.v v28, v23
    vand.vv v28, v28, v3
    vxor.vv v3, v3, v26
    vnot.v v26, v18
    vand.vv v26, v26, v23
    vxor.vv v23, v23, v27
    vnot.v v27, v13
    vand.vv v27, v27, v18
    vxor.vv v18, v18, v28
    vxor.vv v13, v13, v26
    vxor.vv v8, v8, v27
    ld t0, 128(t6)
    vxor.vx v1, v1, t0
    /* round 17 */
    vxor.vv v26, v1, v24
    vxor.vv v27, v6, v4
    vxor.vv v28, v11, v9
    vxor.vv v29, v16, v14
    vxor.vv v30, v21, v19
    vxor.vv v26, v26, v17
    vxor.vv v27, v27, v22
    vxor.vv v28, v28, v2
    vxor.vv v29, v29, v7
    vxor.vv v30, v30, v12
    vxor.vv v26, v26, v15
    vxor.vv v27, v27, v20
    vxor.vv v28, v28, v25
    vxor.vv v29, v29, v5
    vxor.vv v30, v30, v10
    vxor.vv v26, v26, v8
    vxor.vv v27, v27, v13
    vxor.vv v28, v28, v18
    vxor.vv v29, v29, v23
    vxor.vv v30, v30, v3
    vxor.vv v1, v1, v30
    vxor.vv v24, v24, v30
    vxor.vv v17, v17, v30
    vxor.vv v15, v15, v30
    vxor.vv v8, v8, v30
    vxor.vv v6, v6, v26
    vxor.vv v4, v4, v26
    vxor.vv v22, v22, v26
    vxor.vv v20, v20, v26
    vxor.vv v13, v13, v26
    vxor.vv v11, v11, v27
    vxor.vv v9, v9, v27
    vxor.vv v2, v2, v27
    vxor.vv v25, v25, v27
    vxor.vv v18, v18, v27
    vxor.vv v16, v16, v28
    vxor.vv v14, v14, v28
    vxor.vv v7, v7, v28
    vxor.vv v5, v5, v28
    vxor.vv v23, v23, v28
    vxor.vv v21, v21, v29
    vxor.vv v19, v19, v29
    vxor.vv v12, v12, v29
    vxor.vv v10, v10, v29
    vxor.vv v3, v3, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v24, v24, v27
    vxor.vv v17, v17, v27
    vxor.vv v15, v15, v27
    vxor.vv v8, v8, v27
    vxor.vv v6, v6, v28
    vxor.vv v4, v4, v28
    vxor.vv v22, v22, v28
    vxor.vv v20, v20, v28
    vxor.vv v13, v13, v28
    vxor.vv v11, v11, v29
    vxor.vv v9, v9, v29
    vxor.vv v2, v2, v29
    vxor.vv v25, v25, v29
    vxor.vv v18, v18, v29
    vxor.vv v16, v16, v30
    vxor.vv v14, v14, v30
    vxor.vv v7, v7, v30
    vxor.vv v5, v5, v30
    vxor.vv v23, v23, v30
    vxor.vv v21, v21, v26
    vxor.vv v19, v19, v26
    vxor.vv v12, v12, v26
    vxor.vv v10, v10, v26
    vxor.vv v3, v3, v26
    vror.vi v6, v6, 63
    vror.vi v11, v11, 2
    vror.vi v16, v16, 36
    vror.vi v21, v21, 37
    vror.vi v24, v24, 28
    vror.vi v4, v4, 20
    vror.vi v9, v9, 58
    vror.vi v14, v14, 9
    vror.vi v19, v19, 44
    vror.vi v17, v17, 61
    vror.vi v22, v22, 54
    vror.vi v2, v2, 21
    vror.vi v7, v7, 39
    vror.vi v12, v12, 25
    vror.vi v15, v15, 23
    vror.vi v20, v20, 19
    vror.vi v25, v25, 49
    vror.vi v5, v5, 43
    vror.vi v10, v10, 56
    vror.vi v8, v8, 46
    vror.vi v13, v13, 62
    vror.vi v18, v18, 3
    vror.vi v23, v23, 8
    vror.vi v3, v3, 50
    vnot.v v26, v1
    vnot.v v29, v16
    vand.vv v26, v26, v4
    vand.vv v29, v29, v19
    vnot.v v27, v3
    vnot.v v30, v18
    vand.vv v27, v27, v1
    vand.vv v30, v30, v16
    vnot.v v28, v5
    vnot.v v31, v20
    vand.vv v28, v28, v3
    vand.vv v31, v31, v18
    vxor.vv v3, v3, v26
    vxor.vv v18, v18, v29
    vnot.v v26, v2
    vnot.v v29, v17
    vand.vv v26, v26, v5
    vand.vv v29, v29, v20
    vxor.vv v5, v5, v27
    vxor.vv v20, v20, v30
    vnot.v v27, v4
    vnot.v v30, v19
    vand.vv v27, v27, v2
    vand.vv v30, v30, v17
    vxor.vv v2, v2, v28
    vxor.vv v17, v17, v31
    vxor.vv v4, v4, v26
    vxor.vv v19, v19, v29
    vxor.vv v1, v1, v27
    vxor.vv v16, v16, v30
    vnot.v v26, v6
    vnot.v v29, v21
    vand.vv v26, v26, v9
    vand.vv v29, v29, v24
    vnot.v v27, v8
    vnot.v v30, v23
    vand.vv v27, v27, v6
    vand.vv v30, v30, v21
    vnot.v v28, v10
    vnot.v v31, v25
    vand.vv v28, v28, v8
    vand.vv v31, v31, v23
    vxor.vv v8, v8, v26
    vxor.vv v23, v23, v29
    vnot.v v26, v7
    vnot.v v29, v22
    vand.vv v26, v26, v10
    vand.vv v29, v29, v25
    vxor.vv v10, v10, v27
    vxor.vv v25, v25, v30
    vnot.v v27, v9
    vnot.v v30, v24
    vand.vv v27, v27, v7
    vand.vv v30, v30, v22
    vxor.vv v7, v7, v28
    vxor.vv v22, v22, v31
    vxor.vv v9, v9, v26
    vxor.vv v24, v24, v29
    vxor.vv v6, v6, v27
    vxor.vv v21, v21, v30
    vnot.v v26, v11
    vand.vv v26, v26, v14
    vnot.v v27, v13
    vand.vv v27, v27, v11
    vnot.v v28, v15
    vand.vv v28, v28, v13
    vxor.vv v13, v13, v26
    vnot.v v26, v12
    vand.vv v26, v26, v15
    vxor.vv v15, v15, v27
    vnot.v v27, v14
    vand.vv v27, v27, v12
    vxor.vv v12, v12, v28
    vxor.vv v14, v14, v26
    vxor.vv v11, v11, v27
    ld t0, 136(t6)
    vxor.vx v1, v1, t0
    /* round 18 */
    vxor.vv v26, v1, v16
    vxor.vv v27, v4, v19
    vxor.vv v28, v2, v17
    vxor.vv v29, v5, v20
    vxor.vv v30, v3, v18
    vxor.vv v26, v26, v6
    vxor.vv v27, v27, v9
    vxor.vv v28, v28, v7
    vxor.vv v29, v29, v10
    vxor.vv v30, v30, v8
    vxor.vv v26, v26, v21
    vxor.vv v27, v27, v24
    vxor.vv v28, v28, v22
    vxor.vv v29, v29, v25
    vxor.vv v30, v30, v23
    vxor.vv v26, v26, v11
    vxor.vv v27, v27, v14
    vxor.vv v28, v28, v12
    vxor.vv v29, v29, v15
    vxor.vv v30, v30, v13
    vxor.vv v1, v1, v30
    vxor.vv v16, v16, v30
    vxor.vv v6, v6, v30
    vxor.vv v21, v21, v30
    vxor.vv v11, v11, v30
    vxor.vv v4, v4, v26
    vxor.vv v19, v19, v26
    vxor.vv v9, v9, v26
    vxor.vv v24, v24, v26
    vxor.vv v14, v14, v26
    vxor.vv v2, v2, v27
    vxor.vv v17, v17, v27
    vxor.vv v7, v7, v27
    vxor.vv v22, v22, v27
    vxor.vv v12, v12, v27
    vxor.vv v5, v5, v28
    vxor.vv v20, v20, v28
    vxor.vv v10, v10, v28
    vxor.vv v25, v25, v28
    vxor.vv v15, v15, v28
    vxor.vv v3, v3, v29
    vxor.vv v18, v18, v29
    vxor.vv v8, v8, v29
    vxor.vv v23, v23, v29
    vxor.vv v13, v13, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v16, v16, v27
    vxor.vv v6, v6, v27
    vxor.vv v21, v21, v27
    vxor.vv v11, v11, v27
    vxor.vv v4, v4, v28
    vxor.vv v19, v19, v28
    vxor.vv v9, v9, v28
    vxor.vv v24, v24, v28
    vxor.vv v14, v14, v28
    vxor.vv v2, v2, v29
    vxor.vv v17, v17, v29
    vxor.vv v7, v7, v29
    vxor.vv v22, v22, v29
    vxor.vv v12, v12, v29
    vxor.vv v5, v5, v30
    vxor.vv v20, v20, v30
    vxor.vv v10, v10, v30
    vxor.vv v25, v25, v30
    vxor.vv v15, v15, v30
    vxor.vv v3, v3, v26
    vxor.vv v18, v18, v26
    vxor.vv v8, v8, v26
    vxor.vv v23, v23, v26
    vxor.vv v13, v13, v26
    vror.vi v4, v4, 63
    vror.vi v2, v2, 2
    vror.vi v5, v5, 36
    vror.vi v3, v3, 37
    vror.vi v16, v16, 28
    vror.vi v19, v19, 20
    vror.vi v17, v17, 58
    vror.vi v20, v20, 9
    vror.vi v18, v18, 44
    vror.vi v6, v6, 61
    vror.vi v9, v9, 54
    vror.vi v7, v7, 21
    vror.vi v10, v10, 39
    vror.vi v8, v8, 25
    vror.vi v21, v21, 23
    vror.vi v24, v24, 19
    vror.vi v22, v22, 49
    vror.vi v25, v25, 43
    vror.vi v23, v23, 56
    vror.vi v11, v11, 46
    vror.vi v14, v14, 62
    vror.vi v12, v12, 3
    vror.vi v15, v15, 8
    vror.vi v13, v13, 50
    vnot.v v26, v1
    vnot.v v29, v5
    vand.vv v26, v26, v19
    vand.vv v29, v29, v18
    vnot.v v27, v13
    vnot.v v30, v12
    vand.vv v27, v27, v1
    vand.vv v30, v30, v5
    vnot.v v28, v25
    vnot.v v31, v24
    vand.vv v28, v28, v13
    vand.vv v31, v31, v12
    vxor.vv v13, v13, v26
    vxor.vv v12, v12, v29
    vnot.v v26, v7
    vnot.v v29, v6
    vand.vv v26, v26, v25
    vand.vv v29, v29, v24
    vxor.vv v25, v25, v27
    vxor.vv v24, v24, v30
    vnot.v v27, v19
    vnot.v v30, v18
    vand.vv v27, v27, v7
    vand.vv v30, v30, v6
    vxor.vv v7, v7, v28
    vxor.vv v6, v6, v31
    vxor.vv v19, v19, v26
    vxor.vv v18, v18, v29
    vxor.vv v1, v1, v27
    vxor.vv v5, v5, v30
    vnot.v v26, v4
    vnot.v v29, v3
    vand.vv v26, v26, v17
    vand.vv v29, v29, v16
    vnot.v v27, v11
    vnot.v v30, v15
    vand.vv v27, v27, v4
    vand.vv v30, v30, v3
    vnot.v v28, v23
    vnot.v v31, v22
    vand.vv v28, v28, v11
    vand.vv v31, v31, v15
    vxor.vv v11, v11, v26
    vxor.vv v15, v15, v29
    vnot.v v26, v10
    vnot.v v29, v9
    vand.vv v26, v26, v23
    vand.vv v29, v29, v22
    vxor.vv v23, v23, v27
    vxor.vv v22, v22, v30
    vnot.v v27, v17
    vnot.v v30, v16
    vand.vv v27, v27, v10
    vand.vv v30, v30, v9
    vxor.vv v10, v10, v28
    vxor.vv v9, v9, v31
    vxor.vv v17, v17, v26
    vxor.vv v16, v16, v29
    vxor.vv v4, v4, v27
    vxor.vv v3, v3, v30
    vnot.v v26, v2
    vand.vv v26, v26, v20
    vnot.v v27, v14
    vand.vv v27, v27, v2
    vnot.v v28, v21
    vand.vv v28, v28, v14
    vxor.vv v14, v14, v26
    vnot.v v26, v8
    vand.vv v26, v26, v21
    vxor.vv v21, v21, v27
    vnot.v v27, v20
    vand.vv v27, v27, v8
    vxor.vv v8, v8, v28
    vxor.vv v20, v20, v26
    vxor.vv v2, v2, v27
    ld t0, 144(t6)
    vxor.vx v1, v1, t0
    /* round 19 */
    vxor.vv v26, v1, v5
    vxor.vv v27, v19, v18
    vxor.vv v28, v7, v6
    vxor.vv v29, v25, v24
    vxor.vv v30, v13, v12
    vxor.vv v26, v26, v4
    vxor.vv v27, v27, v17
    vxor.vv v28, v28, v10
    vxor.vv v29, v29, v23
    vxor.vv v30, v30, v11
    vxor.vv v26, v26, v3
    vxor.vv v27, v27, v16
    vxor.vv v28, v28, v9
    vxor.vv v29, v29, v22
    vxor.vv v30, v30, v15
    vxor.vv v26, v26, v2
    vxor.vv v27, v27, v20
    vxor.vv v28, v28, v8
    vxor.vv v29, v29, v21
    vxor.vv v30, v30, v14
    vxor.vv v1, v1, v30
    vxor.vv v5, v5, v30
    vxor.vv v4, v4, v30
    vxor.vv v3, v3, v30
    vxor.vv v2, v2, v30
    vxor.vv v19, v19, v26
    vxor.vv v18, v18, v26
    vxor.vv v17, v17, v26
    vxor.vv v16, v16, v26
    vxor.vv v20, v20, v26
    vxor.vv v7, v7, v27
    vxor.vv v6, v6, v27
    vxor.vv v10, v10, v27
    vxor.vv v9, v9, v27
    vxor.vv v8, v8, v27
    vxor.vv v25, v25, v28
    vxor.vv v24, v24, v28
    vxor.vv v23, v23, v28
    vxor.vv v22, v22, v28
    vxor.vv v21, v21, v28
    vxor.vv v13, v13, v29
    vxor.vv v12, v12, v29
    vxor.vv v11, v11, v29
    vxor.vv v15, v15, v29
    vxor.vv v14, v14, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v5, v5, v27
    vxor.vv v4, v4, v27
    vxor.vv v3, v3, v27
    vxor.vv v2, v2, v27
    vxor.vv v19, v19, v28
    vxor.vv v18, v18, v28
    vxor.vv v17, v17, v28
    vxor.vv v16, v16, v28
    vxor.vv v20, v20, v28
    vxor.vv v7, v7, v29
    vxor.vv v6, v6, v29
    vxor.vv v10, v10, v29
    vxor.vv v9, v9, v29
    vxor.vv v8, v8, v29
    vxor.vv v25, v25, v30
    vxor.vv v24, v24, v30
    vxor.vv v23, v23, v30
    vxor.vv v22, v22, v30
    vxor.vv v21, v21, v30
    vxor.vv v13, v13, v26
    vxor.vv v12, v12, v26
    vxor.vv v11, v11, v26
    vxor.vv v15, v15, v26
    vxor.vv v14, v14, v26
    vror.vi v19, v19, 63
    vror.vi v7, v7, 2
    vror.vi v25, v25, 36
    vror.vi v13, v13, 37
    vror.vi v5, v5, 28
    vror.vi v18, v18, 20
    vror.vi v6, v6, 58
    vror.vi v24, v24, 9
    vror.vi v12, v12, 44
    vror.vi v4, v4, 61
    vror.vi v17, v17, 54
    vror.vi v10, v10, 21
    vror.vi v23, v23, 39
    vror.vi v11, v11, 25
    vror.vi v3, v3, 23
    vror.vi v16, v16, 19
    vror.vi v9, v9, 49
    vror.vi v22, v22, 43
    vror.vi v15, v15, 56
    vror.vi v2, v2, 46
    vror.vi v20, v20, 62
    vror.vi v8, v8, 3
    vror.vi v21, v21, 8
    vror.vi v14, v14, 50
    vnot.v v26, v1
    vnot.v v29, v25
    vand.vv v26, v26, v18
    vand.vv v29, v29, v12
    vnot.v v27, v14
    vnot.v v30, v8
    vand.vv v27, v27, v1
    vand.vv v30, v30, v25
    vnot.v v28, v22
    vnot.v v31, v16
    vand.vv v28, v28, v14
    vand.vv v31, v31, v8
    vxor.vv v14, v14, v26
    vxor.vv v8, v8, v29
    vnot.v v26, v10
    vnot.v v29, v4
    vand.vv v26, v26, v22
    vand.vv v29, v29, v16
    vxor.vv v22, v22, v27
    vxor.vv v16, v16, v30
    vnot.v v27, v18
    vnot.v v30, v12
    vand.vv v27, v27, v10
    vand.vv v30, v30, v4
    vxor.vv v10, v10, v28
    vxor.vv v4, v4, v31
    vxor.vv v18, v18, v26
    vxor.vv v12, v12, v29
    vxor.vv v1, v1, v27
    vxor.vv v25, v25, v30
    vnot.v v26, v19
    vnot.v v29, v13
    vand.vv v26, v26, v6
    vand.vv v29, v29, v5
    vnot.v v27, v2
    vnot.v v30, v21
    vand.vv v27, v27, v19
    vand.vv v30, v30, v13
    vnot.v v28, v15
    vnot.v v31, v9
    vand.vv v28, v28, v2
    vand.vv v31, v31, v21
    vxor.vv v2, v2, v26
    vxor.vv v21, v21, v29
    vnot.v v26, v23
    vnot.v v29, v17
    vand.vv v26, v26, v15
    vand.vv v29, v29, v9
    vxor.vv v15, v15, v27
    vxor.vv v9, v9, v30
    vnot.v v27, v6
    vnot.v v30, v5
    vand.vv v27, v27, v23
    vand.vv v30, v30, v17
    vxor.vv v23, v23, v28
    vxor.vv v17, v17, v31
    vxor.vv v6, v6, v26
    vxor.vv v5, v5, v29
    vxor.vv v19, v19, v27
    vxor.vv v13, v13, v30
    vnot.v v26, v7
    vand.vv v26, v26, v24
    vnot.v v27, v20
    vand.vv v27, v27, v7
    vnot.v v28, v3
    vand.vv v28, v28, v20
    vxor.vv v20, v20, v26
    vnot.v v26, v11
    vand.vv v26, v26, v3
    vxor.vv v3, v3, v27
    vnot.v v27, v24
    vand.vv v27, v27, v11
    vxor.vv v11, v11, v28
    vxor.vv v24, v24, v26
    vxor.vv v7, v7, v27
    ld t0, 152(t6)
    vxor.vx v1, v1, t0
    /* round 20 */
    vxor.vv v26, v1, v25
    vxor.vv v27, v18, v12
    vxor.vv v28, v10, v4
    vxor.vv v29, v22, v16
    vxor.vv v30, v14, v8
    vxor.vv v26, v26, v19
    vxor.vv v27, v27, v6
    vxor.vv v28, v28, v23
    vxor.vv v29, v29, v15
    vxor.vv v30, v30, v2
    vxor.vv v26, v26, v13
    vxor.vv v27, v27, v5
    vxor.vv v28, v28, v17
    vxor.vv v29, v29, v9
    vxor.vv v30, v30, v21
    vxor.vv v26, v26, v7
    vxor.vv v27, v27, v24
    vxor.vv v28, v28, v11
    vxor.vv v29, v29, v3
    vxor.vv v30, v30, v20
    vxor.vv v1, v1, v30
    vxor.vv v25, v25, v30
    vxor.vv v19, v19, v30
    vxor.vv v13, v13, v30
    vxor.vv v7, v7, v30
    vxor.vv v18, v18, v26
    vxor.vv v12, v12, v26
    vxor.vv v6, v6, v26
    vxor.vv v5, v5, v26
    vxor.vv v24, v24, v26
    vxor.vv v10, v10, v27
    vxor.vv v4, v4, v27
    vxor.vv v23, v23, v27
    vxor.vv v17, v17, v27
    vxor.vv v11, v11, v27
    vxor.vv v22, v22, v28
    vxor.vv v16, v16, v28
    vxor.vv v15, v15, v28
    vxor.vv v9, v9, v28
    vxor.vv v3, v3, v28
    vxor.vv v14, v14, v29
    vxor.vv v8, v8, v29
    vxor.vv v2, v2, v29
    vxor.vv v21, v21, v29
    vxor.vv v20, v20, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v25, v25, v27
    vxor.vv v19, v19, v27
    vxor.vv v13, v13, v27
    vxor.vv v7, v7, v27
    vxor.vv v18, v18, v28
    vxor.vv v12, v12, v28
    vxor.vv v6, v6, v28
    vxor.vv v5, v5, v28
    vxor.vv v24, v24, v28
    vxor.vv v10, v10, v29
    vxor.vv v4, v4, v29
    vxor.vv v23, v23, v29
    vxor.vv v17, v17, v29
    vxor.vv v11, v11, v29
    vxor.vv v22, v22, v30
    vxor.vv v16, v16, v30
    vxor.vv v15, v15, v30
    vxor.vv v9, v9, v30
    vxor.vv v3, v3, v30
    vxor.vv v14, v14, v26
    vxor.vv v8, v8, v26
    vxor.vv v2, v2, v26
    vxor.vv v21, v21, v26
    vxor.vv v20, v20, v26
    vror.vi v18, v18, 63
    vror.vi v10, v10, 2
    vror.vi v22, v22, 36
    vror.vi v14, v14, 37
    vror.vi v25, v25, 28
    vror.vi v12, v12, 20
    vror.vi v4, v4, 58
    vror.vi v16, v16, 9
    vror.vi v8, v8, 44
    vror.vi v19, v19, 61
    vror.vi v6, v6, 54
    vror.vi v23, v23, 21
    vror.vi v15, v15, 39
    vror.vi v2, v2, 25
    vror.vi v13, v13, 23
    vror.vi v5, v5, 19
    vror.vi v17, v17, 49
    vror.vi v9, v9, 43
    vror.vi v21, v21, 56
    vror.vi v7, v7, 46
    vror.vi v24, v24, 62
    vror.vi v11, v11, 3
    vror.vi v3, v3, 8
    vror.vi v20, v20, 50
    vnot.v v26, v1
    vnot.v v29, v22
    vand.vv v26, v26, v12
    vand.vv v29, v29, v8
    vnot.v v27, v20
    vnot.v v30, v11
    vand.vv v27, v27, v1
    vand.vv v30, v30, v22
    vnot.v v28, v9
    vnot.v v31, v5
    vand.vv v28, v28, v20
    vand.vv v31, v31, v11
    vxor.vv v20, v20, v26
    vxor.vv v11, v11, v29
    vnot.v v26, v23
    vnot.v v29, v19
    vand.vv v26, v26, v9
    vand.vv v29, v29, v5
    vxor.vv v9, v9, v27
    vxor.vv v5, v5, v30
    vnot.v v27, v12
    vnot.v v30, v8
    vand.vv v27, v27, v23
    vand.vv v30, v30, v19
    vxor.vv v23, v23, v28
    vxor.vv v19, v19, v31
    vxor.vv v12, v12, v26
    vxor.vv v8, v8, v29
    vxor.vv v1, v1, v27
    vxor.vv v22, v22, v30
    vnot.v v26, v18
    vnot.v v29, v14
    vand.vv v26, v26, v4
    vand.vv v29, v29, v25
    vnot.v v27, v7
    vnot.v v30, v3
    vand.vv v27, v27, v18
    vand.vv v30, v30, v14
    vnot.v v28, v21
    vnot.v v31, v17
    vand.vv v28, v28, v7
    vand.vv v31, v31, v3
    vxor.vv v7, v7, v26
    vxor.vv v3, v3, v29
    vnot.v v26, v15
    vnot.v v29, v6
    vand.vv v26, v26, v21
    vand.vv v29, v29, v17
    vxor.vv v21, v21, v27
    vxor.vv v17, v17, v30
    vnot.v v27, v4
    vnot.v v30, v25
    vand.vv v27, v27, v15
    vand.vv v30, v30, v6
    vxor.vv v15, v15, v28
    vxor.vv v6, v6, v31
    vxor.vv v4, v4, v26
    vxor.vv v25, v25, v29
    vxor.vv v18, v18, v27
    vxor.vv v14, v14, v30
    vnot.v v26, v10
    vand.vv v26, v26, v16
    vnot.v v27, v24
    vand.vv v27, v27, v10
    vnot.v v28, v13
    vand.vv v28, v28, v24
    vxor.vv v24, v24, v26
    vnot.v v26, v2
    vand.vv v26, v26, v13
    vxor.vv v13, v13, v27
    vnot.v v27, v16
    vand.vv v27, v27, v2
    vxor.vv v2, v2, v28
    vxor.vv v16, v16, v26
    vxor.vv v10, v10, v27
    ld t0, 160(t6)
    vxor.vx v1, v1, t0
    /* round 21 */
    vxor.vv v26, v1, v22
    vxor.vv v27, v12, v8
    vxor.vv v28, v23, v19
    vxor.vv v29, v9, v5
    vxor.vv v30, v20, v11
    vxor.vv v26, v26, v18
    vxor.vv v27, v27, v4
    vxor.vv v28, v28, v15
    vxor.vv v29, v29, v21
    vxor.vv v30, v30, v7
    vxor.vv v26, v26, v14
    vxor.vv v27, v27, v25
    vxor.vv v28, v28, v6
    vxor.vv v29, v29, v17
    vxor.vv v30, v30, v3
    vxor.vv v26, v26, v10
    vxor.vv v27, v27, v16
    vxor.vv v28, v28, v2
    vxor.vv v29, v29, v13
    vxor.vv v30, v30, v24
    vxor.vv v1, v1, v30
    vxor.vv v22, v22, v30
    vxor.vv v18, v18, v30
    vxor.vv v14, v14, v30
    vxor.vv v10, v10, v30
    vxor.vv v12, v12, v26
    vxor.vv v8, v8, v26
    vxor.vv v4, v4, v26
    vxor.vv v25, v25, v26
    vxor.vv v16, v16, v26
    vxor.vv v23, v23, v27
    vxor.vv v19, v19, v27
    vxor.vv v15, v15, v27
    vxor.vv v6, v6, v27
    vxor.vv v2, v2, v27
    vxor.vv v9, v9, v28
    vxor.vv v5, v5, v28
    vxor.vv v21, v21, v28
    vxor.vv v17, v17, v28
    vxor.vv v13, v13, v28
    vxor.vv v20, v20, v29
    vxor.vv v11, v11, v29
    vxor.vv v7, v7, v29
    vxor.vv v3, v3, v29
    vxor.vv v24, v24, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v22, v22, v27
    vxor.vv v18, v18, v27
    vxor.vv v14, v14, v27
    vxor.vv v10, v10, v27
    vxor.vv v12, v12, v28
    vxor.vv v8, v8, v28
    vxor.vv v4, v4, v28
    vxor.vv v25, v25, v28
    vxor.vv v16, v16, v28
    vxor.vv v23, v23, v29
    vxor.vv v19, v19, v29
    vxor.vv v15, v15, v29
    vxor.vv v6, v6, v29
    vxor.vv v2, v2, v29
    vxor.vv v9, v9, v30
    vxor.vv v5, v5, v30
    vxor.vv v21, v21, v30
    vxor.vv v17, v17, v30
    vxor.vv v13, v13, v30
    vxor.vv v20, v20, v26
    vxor.vv v11, v11, v26
    vxor.vv v7, v7, v26
    vxor.vv v3, v3, v26
    vxor.vv v24, v24, v26
    vror.vi v12, v12, 63
    vror.vi v23, v23, 2
    vror.vi v9, v9, 36
    vror.vi v20, v20, 37
    vror.vi v22, v22, 28
    vror.vi v8, v8, 20
    vror.vi v19, v19, 58
    vror.vi v5, v5, 9
    vror.vi v11, v11, 44
    vror.vi v18, v18, 61
    vror.vi v4, v4, 54
    vror.vi v15, v15, 21
    vror.vi v21, v21, 39
    vror.vi v7, v7, 25
    vror.vi v14, v14, 23
    vror.vi v25, v25, 19
    vror.vi v6, v6, 49
    vror.vi v17, v17, 43
    vror.vi v3, v3, 56
    vror.vi v10, v10, 46
    vror.vi v16, v16, 62
    vror.vi v2, v2, 3
    vror.vi v13, v13, 8
    vror.vi v24, v24, 50
    vnot.v v26, v1
    vnot.v v29, v9
    vand.vv v26, v26, v8
    vand.vv v29, v29, v11
    vnot.v v27, v24
    vnot.v v30, v2
    vand.vv v27, v27, v1
    vand.vv v30, v30, v9
    vnot.v v28, v17
    vnot.v v31, v25
    vand.vv v28, v28, v24
    vand.vv v31, v31, v2
    vxor.vv v24, v24, v26
    vxor.vv v2, v2, v29
    vnot.v v26, v15
    vnot.v v29, v18
    vand.vv v26, v26, v17
    vand.vv v29, v29, v25
    vxor.vv v17, v17, v27
    vxor.vv v25, v25, v30
    vnot.v v27, v8
    vnot.v v30, v11
    vand.vv v27, v27, v15
    vand.vv v30, v30, v18
    vxor.vv v15, v15, v28
    vxor.vv v18, v18, v31
    vxor.vv v8, v8, v26
    vxor.vv v11, v11, v29
    vxor.vv v1, v1, v27
    vxor.vv v9, v9, v30
    vnot.v v26, v12
    vnot.v v29, v20
    vand.vv v26, v26, v19
    vand.vv v29, v29, v22
    vnot.v v27, v10
    vnot.v v30, v13
    vand.vv v27, v27, v12
    vand.vv v30, v30, v20
    vnot.v v28, v3
    vnot.v v31, v6
    vand.vv v28, v28, v10
    vand.vv v31, v31, v13
    vxor.vv v10, v10, v26
    vxor.vv v13, v13, v29
    vnot.v v26, v21
    vnot.v v29, v4
    vand.vv v26, v26, v3
    vand.vv v29, v29, v6
    vxor.vv v3, v3, v27
    vxor.vv v6, v6, v30
    vnot.v v27, v19
    vnot.v v30, v22
    vand.vv v27, v27, v21
    vand.vv v30, v30, v4
    vxor.vv v21, v21, v28
    vxor.vv v4, v4, v31
    vxor.vv v19, v19, v26
    vxor.vv v22, v22, v29
    vxor.vv v12, v12, v27
    vxor.vv v20, v20, v30
    vnot.v v26, v23
    vand.vv v26, v26, v5
    vnot.v v27, v16
    vand.vv v27, v27, v23
    vnot.v v28, v14
    vand.vv v28, v28, v16
    vxor.vv v16, v16, v26
    vnot.v v26, v7
    vand.vv v26, v26, v14
    vxor.vv v14, v14, v27
    vnot.v v27, v5
    vand.vv v27, v27, v7
    vxor.vv v7, v7, v28
    vxor.vv v5, v5, v26
    vxor.vv v23, v23, v27
    ld t0, 168(t6)
    vxor.vx v1, v1, t0
    /* round 22 */
    vxor.vv v26, v1, v9
    vxor.vv v27, v8, v11
    vxor.vv v28, v15, v18
    vxor.vv v29, v17, v25
    vxor.vv v30, v24, v2
    vxor.vv v26, v26, v12
    vxor.vv v27, v27, v19
    vxor.vv v28, v28, v21
    vxor.vv v29, v29, v3
    vxor.vv v30, v30, v10
    vxor.vv v26, v26, v20
    vxor.vv v27, v27, v22
    vxor.vv v28, v28, v4
    vxor.vv v29, v29, v6
    vxor.vv v30, v30, v13
    vxor.vv v26, v26, v23
    vxor.vv v27, v27, v5
    vxor.vv v28, v28, v7
    vxor.vv v29, v29, v14
    vxor.vv v30, v30, v16
    vxor.vv v1, v1, v30
    vxor.vv v9, v9, v30
    vxor.vv v12, v12, v30
    vxor.vv v20, v20, v30
    vxor.vv v23, v23, v30
    vxor.vv v8, v8, v26
    vxor.vv v11, v11, v26
    vxor.vv v19, v19, v26
    vxor.vv v22, v22, v26
    vxor.vv v5, v5, v26
    vxor.vv v15, v15, v27
    vxor.vv v18, v18, v27
    vxor.vv v21, v21, v27
    vxor.vv v4, v4, v27
    vxor.vv v7, v7, v27
    vxor.vv v17, v17, v28
    vxor.vv v25, v25, v28
    vxor.vv v3, v3, v28
    vxor.vv v6, v6, v28
    vxor.vv v14, v14, v28
    vxor.vv v24, v24, v29
    vxor.vv v2, v2, v29
    vxor.vv v10, v10, v29
    vxor.vv v13, v13, v29
    vxor.vv v16, v16, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v9, v9, v27
    vxor.vv v12, v12, v27
    vxor.vv v20, v20, v27
    vxor.vv v23, v23, v27
    vxor.vv v8, v8, v28
    vxor.vv v11, v11, v28
    vxor.vv v19, v19, v28
    vxor.vv v22, v22, v28
    vxor.vv v5, v5, v28
    vxor.vv v15, v15, v29
    vxor.vv v18, v18, v29
    vxor.vv v21, v21, v29
    vxor.vv v4, v4, v29
    vxor.vv v7, v7, v29
    vxor.vv v17, v17, v30
    vxor.vv v25, v25, v30
    vxor.vv v3, v3, v30
    vxor.vv v6, v6, v30
    vxor.vv v14, v14, v30
    vxor.vv v24, v24, v26
    vxor.vv v2, v2, v26
    vxor.vv v10, v10, v26
    vxor.vv v13, v13, v26
    vxor.vv v16, v16, v26
    vror.vi v8, v8, 63
    vror.vi v15, v15, 2
    vror.vi v17, v17, 36
    vror.vi v24, v24, 37
    vror.vi v9, v9, 28
    vror.vi v11, v11, 20
    vror.vi v18, v18, 58
    vror.vi v25, v25, 9
    vror.vi v2, v2, 44
    vror.vi v12, v12, 61
    vror.vi v19, v19, 54
    vror.vi v21, v21, 21
    vror.vi v3, v3, 39
    vror.vi v10, v10, 25
    vror.vi v20, v20, 23
    vror.vi v22, v22, 19
    vror.vi v4, v4, 49
    vror.vi v6, v6, 43
    vror.vi v13, v13, 56
    vror.vi v23, v23, 46
    vror.vi v5, v5, 62
    vror.vi v7, v7, 3
    vror.vi v14, v14, 8
    vror.vi v16, v16, 50
    vnot.v v26, v1
    vnot.v v29, v17
    vand.vv v26, v26, v11
    vand.vv v29, v29, v2
    vnot.v v27, v16
    vnot.v v30, v7
    vand.vv v27, v27, v1
    vand.vv v30, v30, v17
    vnot.v v28, v6
    vnot.v v31, v22
    vand.vv v28, v28, v16
    vand.vv v31, v31, v7
    vxor.vv v16, v16, v26
    vxor.vv v7, v7, v29
    vnot.v v26, v21
    vnot.v v29, v12
    vand.vv v26, v26, v6
    vand.vv v29, v29, v22
    vxor.vv v6, v6, v27
    vxor.vv v22, v22, v30
    vnot.v v27, v11
    vnot.v v30, v2
    vand.vv v27, v27, v21
    vand.vv v30, v30, v12
    vxor.vv v21, v21, v28
    vxor.vv v12, v12, v31
    vxor.vv v11, v11, v26
    vxor.vv v2, v2, v29
    vxor.vv v1, v1, v27
    vxor.vv v17, v17, v30
    vnot.v v26, v8
    vnot.v v29, v24
    vand.vv v26, v26, v18
    vand.vv v29, v29, v9
    vnot.v v27, v23
    vnot.v v30, v14
    vand.vv v27, v27, v8
    vand.vv v30, v30, v24
    vnot.v v28, v13
    vnot.v v31, v4
    vand.vv v28, v28, v23
    vand.vv v31, v31, v14
    vxor.vv v23, v23, v26
    vxor.vv v14, v14, v29
    vnot.v v26, v3
    vnot.v v29, v19
    vand.vv v26, v26, v13
    vand.vv v29, v29, v4
    vxor.vv v13, v13, v27
    vxor.vv v4, v4, v30
    vnot.v v27, v18
    vnot.v v30, v9
    vand.vv v27, v27, v3
    vand.vv v30, v30, v19
    vxor.vv v3, v3, v28
    vxor.vv v19, v19, v31
    vxor.vv v18, v18, v26
    vxor.vv v9, v9, v29
    vxor.vv v8, v8, v27
    vxor.vv v24, v24, v30
    vnot.v v26, v15
    vand.vv v26, v26, v25
    vnot.v v27, v5
    vand.vv v27, v27, v15
    vnot.v v28, v20
    vand.vv v28, v28, v5
    vxor.vv v5, v5, v26
    vnot.v v26, v10
    vand.vv v26, v26, v20
    vxor.vv v20, v20, v27
    vnot.v v27, v25
    vand.vv v27, v27, v10
    vxor.vv v10, v10, v28
    vxor.vv v25, v25, v26
    vxor.vv v15, v15, v27
    ld t0, 176(t6)
    vxor.vx v1, v1, t0
    /* round 23 */
    vxor.vv v26, v1, v17
    vxor.vv v27, v11, v2
    vxor.vv v28, v21, v12
    vxor.vv v29, v6, v22
    vxor.vv v30, v16, v7
    vxor.vv v26, v26, v8
    vxor.vv v27, v27, v18
    vxor.vv v28, v28, v3
    vxor.vv v29, v29, v13
    vxor.vv v30, v30, v23
    vxor.vv v26, v26, v24
    vxor.vv v27, v27, v9
    vxor.vv v28, v28, v19
    vxor.vv v29, v29, v4
    vxor.vv v30, v30, v14
    vxor.vv v26, v26, v15
    vxor.vv v27, v27, v25
    vxor.vv v28, v28, v10
    vxor.vv v29, v29, v20
    vxor.vv v30, v30, v5
    vxor.vv v1, v1, v30
    vxor.vv v17, v17, v30
    vxor.vv v8, v8, v30
    vxor.vv v24, v24, v30
    vxor.vv v15, v15, v30
    vxor.vv v11, v11, v26
    vxor.vv v2, v2, v26
    vxor.vv v18, v18, v26
    vxor.vv v9, v9, v26
    vxor.vv v25, v25, v26
    vxor.vv v21, v21, v27
    vxor.vv v12, v12, v27
    vxor.vv v3, v3, v27
    vxor.vv v19, v19, v27
    vxor.vv v10, v10, v27
    vxor.vv v6, v6, v28
    vxor.vv v22, v22, v28
    vxor.vv v13, v13, v28
    vxor.vv v4, v4, v28
    vxor.vv v20, v20, v28
    vxor.vv v16, v16, v29
    vxor.vv v7, v7, v29
    vxor.vv v23, v23, v29
    vxor.vv v14, v14, v29
    vxor.vv v5, v5, v29
    vror.vi v26, v26, 63
    vror.vi v27, v27, 63
    vror.vi v28, v28, 63
    vror.vi v29, v29, 63
    vror.vi v30, v30, 63
    vxor.vv v1, v1, v27
    vxor.vv v17, v17, v27
    vxor.vv v8, v8, v27
    vxor.vv v24, v24, v27
    vxor.vv v15, v15, v27
    vxor.vv v11, v11, v28
    vxor.vv v2, v2, v28
    vxor.vv v18, v18, v28
    vxor.vv v9, v9, v28
    vxor.vv v25, v25, v28
    vxor.vv v21, v21, v29
    vxor.vv v12, v12, v29
    vxor.vv v3, v3, v29
    vxor.vv v19, v19, v29
    vxor.vv v10, v10, v29
    vxor.vv v6, v6, v30
    vxor.vv v22, v22, v30
    vxor.vv v13, v13, v30
    vxor.vv v4, v4, v30
    vxor.vv v20, v20, v30
    vxor.vv v16, v16, v26
    vxor.vv v7, v7, v26
    vxor.vv v23, v23, v26
    vxor.vv v14, v14, v26
    vxor.vv v5, v5, v26
    vror.vi v11, v11, 63
    vror.vi v21, v21, 2
    vror.vi v6, v6, 36
    vror.vi v16, v16, 37
    vror.vi v17, v17, 28
    vror.vi v2, v2, 20
    vror.vi v12, v12, 58
    vror.vi v22, v22, 9
    vror.vi v7, v7, 44
    vror.vi v8, v8, 61
    vror.vi v18, v18, 54
    vror.vi v3, v3, 21
    vror.vi v13, v13, 39
    vror.vi v23, v23, 25
    vror.vi v24, v24, 23
    vror.vi v9, v9, 19
    vror.vi v19, v19, 49
    vror.vi v4, v4, 43
    vror.vi v14, v14, 56
    vror.vi v15, v15, 46
    vror.vi v25, v25, 62
    vror.vi v10, v10, 3
    vror.vi v20, v20, 8
    vror.vi v5, v5, 50
    vnot.v v26, v1
    vnot.v v29, v6
    vand.vv v26, v26, v2
    vand.vv v29, v29, v7
    vnot.v v27, v5
    vnot.v v30, v10
    vand.vv v27, v27, v1
    vand.vv v30, v30, v6
    vnot.v v28, v4
    vnot.v v31, v9
    vand.vv v28, v28, v5
    vand.vv v31, v31, v10
    vxor.vv v5, v5, v26
    vxor.vv v10, v10, v29
    vnot.v v26, v3
    vnot.v v29, v8
    vand.vv v26, v26, v4
    vand.vv v29, v29, v9
    vxor.vv v4, v4, v27
    vxor.vv v9, v9, v30
    vnot.v v27, v2
    vnot.v v30, v7
    vand.vv v27, v27, v3
    vand.vv v30, v30, v8
    vxor.vv v3, v3, v28
    vxor.vv v8, v8, v31
    vxor.vv v2, v2, v26
    vxor.vv v7, v7, v29
    vxor.vv v1, v1, v27
    vxor.vv v6, v6, v30
    vnot.v v26, v11
    vnot.v v29, v16
    vand.vv v26, v26, v12
    vand.vv v29, v29, v17
    vnot.v v27, v15
    vnot.v v30, v20
    vand.vv v27, v27, v11
    vand.vv v30, v30, v16
    vnot.v v28, v14
    vnot.v v31, v19
    vand.vv v28, v28, v15
    vand.vv v31, v31, v20
    vxor.vv v15, v15, v26
    vxor.vv v20, v20, v29
    vnot.v v26, v13
    vnot.v v29, v18
    vand.vv v26, v26, v14
    vand.vv v29, v29, v19
    vxor.vv v14, v14, v27
    vxor.vv v19, v19, v30
    vnot.v v27, v12
    vnot.v v30, v17
    vand.vv v27, v27, v13
    vand.vv v30, v30, v18
    vxor.vv v13, v13, v28
    vxor.vv v18, v18, v31
    vxor.vv v12, v12, v26
    vxor.vv v17, v17, v29
    vxor.vv v11, v11, v27
    vxor.vv v16, v16, v30
    vnot.v v26, v21
    vand.vv v26, v26, v22
    vnot.v v27, v25
    vand.vv v27, v27, v21
    vnot.v v28, v24
    vand.vv v28, v28, v25
    vxor.vv v25, v25, v26
    vnot.v v26, v23
    vand.vv v26, v26, v24
    vxor.vv v24, v24, v27
    vnot.v v27, v22
    vand.vv v27, v27, v23
    vxor.vv v23, v23, v28
    vxor.vv v22, v22, v26
    vxor.vv v21, v21, v27
    ld t0, 184(t6)
    vxor.vx v1, v1, t0
    mv t5, a0
    vse64.v v1, (t5)
    addi t5, t5, 32
    vse64.v v2, (t5)
    addi t5, t5, 32
    vse64.v v3, (t5)
    addi t5, t5, 32
    vse64.v v4, (t5)
    addi t5, t5, 32
    vse64.v v5, (t5)
    addi t5, t5, 32
    vse64.v v6, (t5)
    addi t5, t5, 32
    vse64.v v7, (t5)
    addi t5, t5, 32
    vse64.v v8, (t5)
    addi t5, t5, 32
    vse64.v v9, (t5)
    addi t5, t5, 32
    vse64.v v10, (t5)
    addi t5, t5, 32
    vse64.v v11, (t5)
    addi t5, t5, 32
    vse64.v v12, (t5)
    addi t5, t5, 32
    vse64.v v13, (t5)
    addi t5, t5, 32
    vse64.v v14, (t5)
    addi t5, t5, 32
    vse64.v v15, (t5)
    addi t5, t5, 32
    vse64.v v16, (t5)
    addi t5, t5, 32
    vse64.v v17, (t5)
    addi t5, t5, 32
    vse64.v v18, (t5)
    addi t5, t5, 32
    vse64.v v19, (t5)
    addi t5, t5, 32
    vse64.v v20, (t5)
    addi t5, t5, 32
    vse64.v v21, (t5)
    addi t5, t5, 32
    vse64.v v22, (t5)
    addi t5, t5, 32
    vse64.v v23, (t5)
    addi t5, t5, 32
    vse64.v v24, (t5)
    addi t5, t5, 32
    vse64.v v25, (t5)
    ret
    .size pqf_keccak4_permute, .-pqf_keccak4_permute
    .section .rodata
    .balign 8
    .Lrc:
    .dword 0x0000000000000001
    .dword 0x0000000000008082
    .dword 0x800000000000808a
    .dword 0x8000000080008000
    .dword 0x000000000000808b
    .dword 0x0000000080000001
    .dword 0x8000000080008081
    .dword 0x8000000000008009
    .dword 0x000000000000008a
    .dword 0x0000000000000088
    .dword 0x0000000080008009
    .dword 0x000000008000000a
    .dword 0x000000008000808b
    .dword 0x800000000000008b
    .dword 0x8000000000008089
    .dword 0x8000000000008003
    .dword 0x8000000000008002
    .dword 0x8000000000000080
    .dword 0x000000000000800a
    .dword 0x800000008000000a
    .dword 0x8000000080008081
    .dword 0x8000000000008080
    .dword 0x0000000080000001
    .dword 0x8000000080008008
    .section .note.GNU-stack,"",@progbits
