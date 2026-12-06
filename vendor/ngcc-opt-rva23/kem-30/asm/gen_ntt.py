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
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))