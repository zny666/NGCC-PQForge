#!/usr/bin/env python3
"""Generate ntt.S for PolarLAC (kem-30): NTT/invNTT/pointwise/adjoint, RVV SEW=16.
q=257 (QINV=-255) and q=769 (QINV=-767); N=256/512/1024.
Reference semantics: pure int16 wraparound add/sub (no Barrett), Montgomery
fqmul via vmul/vmulh + QINV + unsigned borrow mask (8 instr, exact for all
int16 inputs). Cross-block strided vectorization for len<=8 layers.
Pointwise: vlseg2/vsseg2 pair split, 5 Montgomery mults per pair chunk.
Adjoint: output pair index = N/2-1-p (exact reversal), same interleaved
zeta table, vrgather lane reversal (vd != vs2, K3 overlap rule).
Run: python3 gen_ntt.py > ntt.S"""
import sys

L = []
def e(s): L.append("    " + s)
def label(s): L.append(s)

def mont(zeta, vb, out, scalar=True):
    op = ".vx" if scalar else ".vv"
    e(f"vmul{op} v10, v{vb}, {zeta}")
    e(f"vmulh{op} v11, v{vb}, {zeta}")
    e("vmul.vx v12, v10, t1")
    e("vmul.vx v13, v12, t2")
    e("vmulh.vx v14, v12, t2")
    e("vmsltu.vv v0, v10, v13")
    e(f"vsub.vv v{out}, v11, v14")
    e("li t3, 1")
    e(f"vsub.vx v{out}, v{out}, t3, v0.t")

def init_layer(kbase, nblocks):
    e("mv a2, a0")
    e(f"li t4, {kbase}"); e(f"li t5, {nblocks}")

def ct_layer(step, nblocks, tag):
    label(f".Lf{step}{tag}_b:")
    e("slli t6, t4, 1"); e("add t6, a1, t6"); e("lh t6, 0(t6)")
    e(f"li a3, {step}"); e("mv a4, a2"); e(f"addi a5, a2, {step*2}")
    label(f".Lf{step}{tag}_j:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v8, (a4)"); e("vle16.v v9, (a5)")
    mont("t6", 9, 12)
    e("vadd.vv v15, v8, v12"); e("vsub.vv v16, v8, v12")
    e("vse16.v v15, (a4)"); e("vse16.v v16, (a5)")
    e("slli a6, a6, 1"); e("add a4, a4, a6"); e("add a5, a5, a6")
    e(f"bnez a3, .Lf{step}{tag}_j")
    if 4 * step > 2047:
        e(f"li t6, {4*step}"); e("add a2, a2, t6")
    else:
        e(f"addi a2, a2, {4*step}")
    e("addi t4, t4, 1"); e("addi t5, t5, -1")
    e(f"bnez t5, .Lf{step}{tag}_b")

def gs_layer(step, nblocks, tag):
    label(f".Li{step}{tag}_b:")
    e("slli t6, t4, 1"); e("add t6, a1, t6"); e("lh t6, 0(t6)")
    e(f"li a3, {step}"); e("mv a4, a2"); e(f"addi a5, a2, {step*2}")
    label(f".Li{step}{tag}_j:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v8, (a4)"); e("vle16.v v9, (a5)")
    e("vsub.vv v16, v8, v9")
    e("vadd.vv v15, v8, v9")
    mont("t6", 16, 16)
    e("vse16.v v15, (a4)"); e("vse16.v v16, (a5)")
    e("slli a6, a6, 1"); e("add a4, a4, a6"); e("add a5, a5, a6")
    e(f"bnez a3, .Li{step}{tag}_j")
    if 4 * step > 2047:
        e(f"li t6, {4*step}"); e("add a2, a2, t6")
    else:
        e(f"addi a2, a2, {4*step}")
    e("addi t4, t4, 1"); e("addi t5, t5, -1")
    e(f"bnez t5, .Li{step}{tag}_b")

def ct_small(step, kbase, nblocks, tag):
    nchunks = nblocks // 8
    e(f"li t4, {kbase}"); e(f"li t5, {nchunks}")
    label(f".Lfs{step}{tag}_c:")
    e("vsetivli a6, 8, e16, m1, ta, mu")
    e("slli t6, t4, 1"); e("add t6, a1, t6")
    e("vle16.v v17, (t6)")
    e(f"li a3, {nchunks}"); e("sub a3, a3, t5")
    e(f"li t6, {32*step}"); e("mul a3, a3, t6"); e("add a3, a2, a3")
    e(f"li a4, {step}")
    label(f".Lfs{step}{tag}_j:")
    e(f"li t6, {4*step}")
    e(f"addi a5, a3, {2*step}")
    e("vlse16.v v8, (a3), t6")
    e("vlse16.v v9, (a5), t6")
    mont("v17", 9, 12, scalar=False)
    e("vadd.vv v15, v8, v12"); e("vsub.vv v16, v8, v12")
    e("vsse16.v v15, (a3), t6")
    e("vsse16.v v16, (a5), t6")
    e("addi a3, a3, 2"); e("addi a4, a4, -1")
    e(f"bnez a4, .Lfs{step}{tag}_j")
    e("addi t4, t4, 8"); e("addi t5, t5, -1")
    e(f"bnez t5, .Lfs{step}{tag}_c")

def gs_small(step, kbase, nblocks, tag):
    nchunks = nblocks // 8
    e(f"li t4, {kbase}"); e(f"li t5, {nchunks}")
    label(f".Lis{step}{tag}_c:")
    e("vsetivli a6, 8, e16, m1, ta, mu")
    e("slli t6, t4, 1"); e("add t6, a1, t6")
    e("vle16.v v17, (t6)")
    e(f"li a3, {nchunks}"); e("sub a3, a3, t5")
    e(f"li t6, {32*step}"); e("mul a3, a3, t6"); e("add a3, a2, a3")
    e(f"li a4, {step}")
    label(f".Lis{step}{tag}_j:")
    e(f"li t6, {4*step}")
    e(f"addi a5, a3, {2*step}")
    e("vlse16.v v8, (a3), t6")
    e("vlse16.v v9, (a5), t6")
    e("vsub.vv v16, v8, v9"); e("vadd.vv v15, v8, v9")
    mont("v17", 16, 16, scalar=False)
    e("vsse16.v v15, (a3), t6")
    e("vsse16.v v16, (a5), t6")
    e("addi a3, a3, 2"); e("addi a4, a4, -1")
    e(f"bnez a4, .Lis{step}{tag}_j")
    e("addi t4, t4, 8"); e("addi t5, t5, -1")
    e(f"bnez t5, .Lis{step}{tag}_c")

def gen_ntt(N, q, qinv, minlen):
    tag = f"_{N}_{q}"
    sym = f"{N}_{q}"
    L.append(f".globl pqf_pl_ntt_{sym}\n.type pqf_pl_ntt_{sym}, @function\npqf_pl_ntt_{sym}:")
    e(f"li t1, {qinv}"); e(f"li t2, {q}"); e("mv a2, a0")
    kb = 1
    step = N // 2
    while step >= minlen:
        nb = N // (2 * step)
        init_layer(kb, nb)
        if step <= 8:
            ct_small(step, kb, nb, tag)
        else:
            ct_layer(step, nb, tag)
        kb += nb
        step >>= 1
    e("ret")
    L.append(f".size pqf_pl_ntt_{sym}, .-pqf_pl_ntt_{sym}")

    L.append(f".globl pqf_pl_intt_{sym}\n.type pqf_pl_intt_{sym}, @function\npqf_pl_intt_{sym}:")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e("mv a2, a0")
    kb = 0
    step = minlen
    while step <= N // 2:
        nb = N // (2 * step)
        init_layer(kb, nb)
        if step <= 8:
            gs_small(step, kb, nb, tag)
        else:
            gs_layer(step, nb, tag)
        kb += nb
        step <<= 1
    # final scaling: a[j] = fqmul(a[j], fn[N/2-1])
    e("lh t6, 254(a1)")
    e(f"li a3, {N}"); e("mv a4, a0")
    label(f".Lsc{sym}:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v8, (a4)")
    mont("t6", 8, 8)
    e("vse16.v v8, (a4)")
    e("slli a6, a6, 1"); e("add a4, a4, a6")
    e(f"bnez a3, .Lsc{sym}")
    e("ret")
    L.append(f".size pqf_pl_intt_{sym}, .-pqf_pl_intt_{sym}")

def gen_pw(N, q, qinv):
    tag = f"{N}_{q}"
    L.append(f".globl pqf_pl_pw_{tag}\n.type pqf_pl_pw_{tag}, @function\npqf_pl_pw_{tag}:")
    e(f"/* r=a0, a=a1, b=a2, zpairs=a3 (interleaved +z,-z per block) */")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e(f"li t0, {N//2}")
    label(f".Lpw{tag}:")
    e("vsetivli a6, 16, e16, m1, ta, mu")
    e("vlseg2e16.v v8, (a1)")
    e("vlseg2e16.v v18, (a2)")
    e("vle16.v v17, (a3)")
    mont("v18", 8, 20, scalar=False)    # c0 = a0*b0
    mont("v19", 9, 21, scalar=False)    # c1 = a1*b1
    mont("v17", 21, 22, scalar=False)   # c1*z
    e("vadd.vv v22, v22, v20")          # r0
    mont("v18", 9, 23, scalar=False)    # a1*b0
    mont("v19", 8, 24, scalar=False)    # a0*b1
    e("vadd.vv v23, v23, v24")          # r1
    e("vsseg2e16.v v22, (a0)")
    e("addi a0, a0, 64"); e("addi a1, a1, 64"); e("addi a2, a2, 64")
    e("addi a3, a3, 32"); e("addi t0, t0, -16")
    e(f"bnez t0, .Lpw{tag}")
    e("ret")
    L.append(f".size pqf_pl_pw_{tag}, .-pqf_pl_pw_{tag}")

def gen_adj(N, q, qinv):
    tag = f"{N}_{q}"
    L.append(f".globl pqf_pl_adj_{tag}\n.type pqf_pl_adj_{tag}, @function\npqf_pl_adj_{tag}:")
    e("/* r=a0, a=a1, zpairs=a2; out pair = N/2-1-in pair, x passthrough */")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e("vsetivli a6, 16, e16, m1, ta, mu")
    e("vid.v v25"); e("vrsub.vi v25, v25, 15")
    e(f"li t0, {N//2}")
    e(f"li t6, {2*N-64}"); e("add a4, a0, t6")
    label(f".Ladj{tag}:")
    e("vlseg2e16.v v8, (a1)")
    e("vle16.v v17, (a2)")
    mont("v17", 9, 22, scalar=False)    # y' = fqmul(y, z)
    e("vrgather.vv v26, v8, v25")
    e("vrgather.vv v27, v22, v25")
    e("vsseg2e16.v v26, (a4)")
    e("addi a1, a1, 64"); e("addi a2, a2, 32"); e("addi a4, a4, -64")
    e("addi t0, t0, -16")
    e(f"bnez t0, .Ladj{tag}")
    e("ret")
    L.append(f".size pqf_pl_adj_{tag}, .-pqf_pl_adj_{tag}")


def gen_pw4(N, q, qinv):
    """4x4 Karatsuba base_mul, 16 blocks (64 coeffs) per iteration, stride 8B."""
    sym = f"{N}_{q}"
    L.append(f".globl pqf_pl_pw4_{sym}\n.type pqf_pl_pw4_{sym}, @function\npqf_pl_pw4_{sym}:")
    e("/* r=a0, a=a1, b=a2, ztable4=a3 (+z,-z per 4-coef block) */")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e(f"li t0, {N//4}"); e("li t6, 8")
    label(f".Lpw4{sym}:")
    e("vsetivli a6, 16, e16, m1, ta, mu")
    for k in range(4):
        e(f"addi t4, a1, {2*k}"); e(f"vlse16.v v{1+k}, (t4), t6")
    for k in range(4):
        e(f"addi t4, a2, {2*k}"); e(f"vlse16.v v{5+k}, (t4), t6")
    e("vle16.v v9, (a3)")
    mont("v5", 1, 16, scalar=False); mont("v6", 2, 17, scalar=False)
    mont("v7", 3, 18, scalar=False); mont("v8", 4, 19, scalar=False)
    for (i, j, out) in ((1,3,20),(2,3,21),(0,1,22),(0,2,23),(0,3,24),(1,2,25)):
        e(f"vadd.vv v30, v{1+i}, v{1+j}")
        e(f"vadd.vv v31, v{5+i}, v{5+j}")
        mont("v31", 30, out, scalar=False)
    # r0 = fqmul(s13 - c1 - c3 + c2, z) + c0
    e("vsub.vv v26, v20, v17"); e("vsub.vv v26, v26, v19"); e("vadd.vv v26, v26, v18")
    mont("v9", 26, 26, scalar=False); e("vadd.vv v26, v26, v16")
    # r1 = fqmul(s23 - c2 - c3, z) + s01 - c0 - c1
    e("vsub.vv v27, v21, v18"); e("vsub.vv v27, v27, v19")
    mont("v9", 27, 27, scalar=False)
    e("vadd.vv v27, v27, v22"); e("vsub.vv v27, v27, v16"); e("vsub.vv v27, v27, v17")
    # r2 = fqmul(c3, z) + c1 + s02 - c0 - c2
    mont("v9", 19, 28, scalar=False)
    e("vadd.vv v28, v28, v17"); e("vadd.vv v28, v28, v23")
    e("vsub.vv v28, v28, v16"); e("vsub.vv v28, v28, v18")
    # r3 = s03 - c0 - c3 + s12 - c1 - c2
    e("vsub.vv v29, v24, v16"); e("vsub.vv v29, v29, v19"); e("vadd.vv v29, v29, v25")
    e("vsub.vv v29, v29, v17"); e("vsub.vv v29, v29, v18")
    for k in range(4):
        e(f"addi t4, a0, {2*k}"); e(f"vsse16.v v{26+k}, (t4), t6")
    e("addi a0, a0, 128"); e("addi a1, a1, 128"); e("addi a2, a2, 128")
    e("addi a3, a3, 32"); e("addi t0, t0, -16")
    e(f"bnez t0, .Lpw4{sym}")
    e("ret")
    L.append(f".size pqf_pl_pw4_{sym}, .-pqf_pl_pw4_{sym}")

def gen_adj4(N, q, qinv):
    """4-wide adjoint: out block q=N/4-1-p = (a0, fqmul(a3,z), fqmul(a2,z), fqmul(a1,z))."""
    sym = f"{N}_{q}"
    L.append(f".globl pqf_pl_adj4_{sym}\n.type pqf_pl_adj4_{sym}, @function\npqf_pl_adj4_{sym}:")
    e("/* r=a0, a=a1, ztable4=a2 */")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e("vsetivli a6, 16, e16, m1, ta, mu")
    e("vid.v v9"); e("vrsub.vi v9, v9, 15")
    e(f"li t0, {N//4}"); e("li t6, 8")
    e(f"li t4, {2*N-128}"); e("add a4, a0, t4")
    label(f".Ladj4{sym}:")
    for k in range(4):
        e(f"addi t4, a1, {2*k}"); e(f"vlse16.v v{1+k}, (t4), t6")
    e("vle16.v v5, (a2)")
    mont("v5", 4, 6, scalar=False)
    mont("v5", 3, 7, scalar=False)
    mont("v5", 2, 8, scalar=False)
    e("vrgather.vv v16, v1, v9")
    e("vrgather.vv v17, v6, v9")
    e("vrgather.vv v18, v7, v9")
    e("vrgather.vv v19, v8, v9")
    for k in range(4):
        e(f"addi t4, a4, {2*k}"); e(f"vsse16.v v{16+k}, (t4), t6")
    e("addi a1, a1, 128"); e("addi a2, a2, 32"); e("addi a4, a4, -128")
    e("addi t0, t0, -16")
    e(f"bnez t0, .Ladj4{sym}")
    e("ret")
    L.append(f".size pqf_pl_adj4_{sym}, .-pqf_pl_adj4_{sym}")


def gen_pw8(N, q, qinv):
    """8x8 Karatsuba base_mul, 16 blocks (128 coeffs)/iter, stride 16B.
    b and c transposed/spilled to stack; a0-a4 registers recycled as k0-k4
    accumulators once their last pair is done (ascending-j pair order)."""
    sym = f"{N}_{q}"
    L.append(f".globl pqf_pl_pw8_{sym}\n.type pqf_pl_pw8_{sym}, @function\npqf_pl_pw8_{sym}:")
    e("/* r=a0, a=a1, b=a2, ztable8=a3 */")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e("addi sp, sp, -512"); e("mv t5, sp")
    e(f"li t0, {N//8}"); e("li t6, 16")
    label(f".Lpw8{sym}:")
    e("vsetivli a6, 16, e16, m1, ta, mu")
    for k in range(8):
        e(f"addi t4, a1, {2*k}"); e(f"vlse16.v v{1+k}, (t4), t6")
    for k in range(8):
        e(f"addi t4, a2, {2*k}"); e(f"vlse16.v v16, (t4), t6")
        e(f"addi t4, t5, {32*k}"); e("vse16.v v16, (t4)")
        mont("v16", 1 + k, 20, scalar=False)
        e(f"addi t4, t5, {256+32*k}"); e("vse16.v v20, (t4)")
    e("vle16.v v9, (a3)")
    for k in range(8):
        e(f"vmv.v.i v{23+k}, 0")
    e("addi t4, t5, 256"); e("vle16.v v23, (t4)")          # r0 = c0
    for (c, r) in ((1, 25), (2, 27), (3, 29)):              # r2+=c1, r4+=c2, r6+=c3
        e(f"addi t4, t5, {256+32*c}"); e("vle16.v v16, (t4)")
        e(f"vadd.vv v{r}, v{r}, v16")
    targets = {(0,1):24,(0,2):25,(0,3):26,(0,4):27,(0,5):28,(0,6):29,(0,7):30,
               (1,2):26,(1,3):27,(1,4):28,(1,5):29,(1,6):30,(1,7):1,
               (2,3):28,(2,4):29,(2,5):30,(2,6):1,(2,7):2,
               (3,4):30,(3,5):1,(3,6):2,(3,7):3,
               (4,5):2,(4,6):3,(4,7):4,(5,6):4,(5,7):5,(6,7):28}
    # group-by-i order: a_i dies at (i,7), before k_i=v{1+i} is first
    # used in group i+1 (ascending-j order would clobber live a regs).
    for i in range(7):
        for j in range(i + 1, 8):
            e(f"addi t4, t5, {32*i}"); e("vle16.v v16, (t4)")
            e(f"addi t4, t5, {32*j}"); e("vle16.v v17, (t4)")
            e("vadd.vv v15, v16, v17")
            e(f"vadd.vv v31, v{1+i}, v{1+j}")
            mont("v15", 31, 31, scalar=False)
            e(f"addi t4, t5, {256+32*i}"); e("vle16.v v18, (t4)")
            e(f"addi t4, t5, {256+32*j}"); e("vle16.v v19, (t4)")
            e("vsub.vv v31, v31, v18"); e("vsub.vv v31, v31, v19")
            tgt = targets[(i, j)]
            if (i, j) == (6, 7):
                mont("v9", 31, 31, scalar=False)
            e(f"vadd.vv v{tgt}, v{tgt}, v31")
            if (i, j) == (0, 7):
                e("addi t4, t5, 384"); e("vle16.v v1, (t4)")   # k0 = c4
            if j == 7 and 1 <= i <= 4:
                e(f"vmv.v.i v{1+i}, 0")   # a_i dead; slot becomes zeroed k_i
            if (i, j) == (4, 6):
                e("addi t4, t5, 416"); e("vle16.v v16, (t4)")  # k2 += c5
                e("vadd.vv v3, v3, v16")
            if (i, j) == (5, 7):
                e("addi t4, t5, 448"); e("vle16.v v16, (t4)")  # k4 += c6
                e("vadd.vv v5, v5, v16")
    for t, kreg in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5)):
        mont("v9", kreg, 20, scalar=False)
        e(f"vadd.vv v{23+t}, v{23+t}, v20")
    e("addi t4, t5, 480"); e("vle16.v v16, (t4)")             # c7
    mont("v9", 16, 20, scalar=False)
    e("vadd.vv v29, v29, v20")
    for k in range(8):
        e(f"addi t4, a0, {2*k}"); e(f"vsse16.v v{23+k}, (t4), t6")
    e("addi a0, a0, 256"); e("addi a1, a1, 256"); e("addi a2, a2, 256")
    e("addi a3, a3, 32"); e("addi t0, t0, -16")
    e(f"bnez t0, .Lpw8{sym}")
    e("addi sp, sp, 512")
    e("ret")
    L.append(f".size pqf_pl_pw8_{sym}, .-pqf_pl_pw8_{sym}")

def gen_adj8(N, q, qinv):
    """8-wide adjoint: out block q=N/8-1-p = (a0, fqmul(a7,z), ..., fqmul(a1,z))."""
    sym = f"{N}_{q}"
    L.append(f".globl pqf_pl_adj8_{sym}\n.type pqf_pl_adj8_{sym}, @function\npqf_pl_adj8_{sym}:")
    e("/* r=a0, a=a1, ztable8=a2 */")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e("vsetivli a6, 16, e16, m1, ta, mu")
    e("vid.v v24"); e("vrsub.vi v24, v24, 15")
    e(f"li t0, {N//8}"); e("li t6, 16")
    e(f"li t4, {2*N-256}"); e("add a4, a0, t4")
    label(f".Ladj8{sym}:")
    for k in range(8):
        e(f"addi t4, a1, {2*k}"); e(f"vlse16.v v{1+k}, (t4), t6")
    e("vle16.v v9, (a2)")
    # y_k = fqmul(a_{8-k}, z) must land in slot v{1+k}; k -> 8-k is
    # 2-cycles (1,7)(2,6)(3,5) + fixed 4, so use v31 as cycle temp.
    for (hi, lo) in ((1, 7), (2, 6), (3, 5)):
        mont("v9", 1 + hi, 31, scalar=False)   # tmp = y_lo = fqmul(a_hi); slot v{1+hi} gets y_hi = fqmul(a_lo)
        mont("v9", 1 + lo, 1 + hi, scalar=False)
        e(f"vmv.v.v v{1+lo}, v31")
    mont("v9", 5, 5, scalar=False)
    for k in range(8):
        e(f"vrgather.vv v{16+k}, v{1+k}, v24")
    for k in range(8):
        e(f"addi t4, a4, {2*k}"); e(f"vsse16.v v{16+k}, (t4), t6")
    e("addi a1, a1, 256"); e("addi a2, a2, 32"); e("addi a4, a4, -256")
    e("addi t0, t0, -16")
    e(f"bnez t0, .Ladj8{sym}")
    e("ret")
    L.append(f".size pqf_pl_adj8_{sym}, .-pqf_pl_adj8_{sym}")

L.append("/* PolarLAC NTT/invNTT/pointwise/adjoint, RVV SEW=16 (generated by gen_ntt.py).")
L.append(" * q=257/QINV=-255 and q=769/QINV=-767; N=256/512/1024.")
L.append(" * Montgomery: vmul/vmulh + unsigned borrow mask, exact reference semantics.")
L.append(" * int16 wraparound add/sub identical to reference (no Barrett in PolarLAC).")
L.append(" * Do not edit by hand; regenerate. */")
L.append(".text\n.balign 4")
for N, minlen in ((256, 2), (512, 4), (1024, 8)):
    for q, qinv in ((257, -255), (769, -767)):
        gen_ntt(N, q, qinv, minlen)
        if N == 256:
            gen_pw(N, q, qinv)
            gen_adj(N, q, qinv)
        if N == 512:
            gen_pw4(N, q, qinv)
            gen_adj4(N, q, qinv)
        if N == 1024:
            gen_pw8(N, q, qinv)
            gen_adj8(N, q, qinv)
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))