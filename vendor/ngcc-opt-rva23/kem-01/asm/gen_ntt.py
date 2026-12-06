#!/usr/bin/env python3
"""Generate ntt.S: Aigis-Enc+ 128-point NTT/invNTT, RVV SEW=16, q=3329.
Montgomery: 8 instr (vmul/vmulh + QINV + borrow mask), exact reference semantics.
Barrett: widening (vwmul 9, +2^14, >>15, *q, subtract).
Run: python3 gen_ntt.py > ntt.S"""
L=[]
def e(s): L.append("    "+s)
def label(s): L.append(s)

def mont(zeta, vb, out, scalar=True):
    op=".vx" if scalar else ".vv"
    e(f"vmul{op} v10, v{vb}, {zeta}")
    e(f"vmulh{op} v11, v{vb}, {zeta}")
    e("vmul.vx v12, v10, t1")
    e("vmul.vx v13, v12, t2")
    e("vmulh.vx v14, v12, t2")
    e("vmsltu.vv v0, v10, v13")
    e(f"vsub.vv v{out}, v11, v14")
    e("li t3, 1")
    e(f"vsub.vx v{out}, v{out}, t3, v0.t")

def barrett(vx):
    e("mv t0, a6")
    e("li t3, 9")
    e(f"vwmul.vx v18, v{vx}, t3")
    e("vsetvli t3, t0, e32, m2, ta, mu")
    e("li t3, 16384")
    e("vadd.vx v18, v18, t3")
    e("vsra.vi v18, v18, 15")
    e("vsetvli t3, t0, e16, m1, ta, mu")
    e("vnclip.wx v20, v18, x0")
    e("vmul.vx v20, v20, t2")
    e(f"vsub.vv v{vx}, v{vx}, v20")

def ct_layer(step, kbase, nblocks):
    label(f".Lf{step}_b:")
    e("slli t6, t4, 1"); e("add t6, a1, t6"); e("lh t6, 0(t6)")
    e(f"li a3, {step}"); e("mv a4, a2"); e(f"addi a5, a2, {step*2}")
    label(f".Lf{step}_j:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v8, (a4)"); e("vle16.v v9, (a5)")
    mont("t6", 9, 12)
    e("vadd.vv v15, v8, v12"); e("vsub.vv v16, v8, v12")
    e("vse16.v v15, (a4)"); e("vse16.v v16, (a5)")
    e("slli a6, a6, 1"); e("add a4, a4, a6"); e("add a5, a5, a6")
    e(f"bnez a3, .Lf{step}_j")
    e(f"addi a2, a2, {4*step}"); e("addi t4, t4, 1"); e("addi t5, t5, -1")
    e(f"bnez t5, .Lf{step}_b")

def gs_layer(step, kbase, nblocks, barrett_sum=False, mont512=False):
    label(f".Li{step}_b:")
    e("slli t6, t4, 1"); e("add t6, a1, t6"); e("lh t6, 0(t6)")
    e(f"li a3, {step}"); e("mv a4, a2"); e(f"addi a5, a2, {step*2}")
    label(f".Li{step}_j:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v8, (a4)"); e("vle16.v v9, (a5)")
    e("vsub.vv v16, v8, v9")
    e("vadd.vv v15, v8, v9")
    if mont512:
        e("vsll.vi v10, v15, 9"); e("vsra.vi v11, v15, 7")
        e("vmul.vx v12, v10, t1"); e("vmul.vx v13, v12, t2"); e("vmulh.vx v14, v12, t2")
        e("vmsltu.vv v0, v10, v13"); e("vsub.vv v15, v11, v14"); e("li t3, 1")
        e("vsub.vx v15, v15, t3, v0.t")
    elif barrett_sum:
        barrett(15)
    mont("t6", 16, 16)
    e("vse16.v v15, (a4)"); e("vse16.v v16, (a5)")
    e("slli a6, a6, 1"); e("add a4, a4, a6"); e("add a5, a5, a6")
    e(f"bnez a3, .Li{step}_j")
    e(f"addi a2, a2, {4*step}"); e("addi t4, t4, 1"); e("addi t5, t5, -1")
    e(f"bnez t5, .Li{step}_b")

def pair_layer(tag, zoff, npairs, gs, barrett_both=False):
    label(f".L{tag}:")
    e("vsetvli a6, a4, e16, m1, ta, mu"); e("sub a4, a4, a6")
    e("vlseg2e16.v v21, (a5)")
    e("vle16.v v17, (a3)")
    if gs:
        e("vsub.vv v16, v21, v22")
        e("vadd.vv v15, v21, v22")
        mont("v17", 16, 16, scalar=False)
    else:
        mont("v17", 22, 12, scalar=False)
        e("vadd.vv v15, v21, v12"); e("vsub.vv v16, v21, v12")
        barrett(15); barrett(16)
    e("vmv.v.v v21, v15"); e("vmv.v.v v22, v16")
    e("vsseg2e16.v v21, (a5)")
    e("slli t6, a6, 1"); e("add a3, a3, t6")
    e("slli t6, a6, 2"); e("add a5, a5, t6")
    e(f"bnez a4, .L{tag}")

def init_layer(kbase, nblocks):
    e("mv a2, a0")
    e(f"li t4, {kbase}"); e(f"li t5, {nblocks}")


def ct_small(step, kbase, nblocks):
    """Cross-block vectorization for step<=8: vl=8 blocks, strided va/vb,
    vector zetas. 8 butterflies per mont sequence instead of `step`."""
    nchunks = nblocks // 8
    e(f"# fwd small step={step} kbase={kbase} blocks={nblocks}")
    e(f"li t4, {kbase}")
    e(f"li t5, {nchunks}")
    e(f".Lfs{step}_c:")
    e("vsetivli a6, 8, e16, m1, ta, mu")
    e("slli t6, t4, 1")
    e("add t6, a1, t6")
    e("vle16.v v17, (t6)")          # 8 zetas
    # chunk base = a2 + chunk_index*8*2*step; track chunk idx in a3
    e(f"li a3, {nchunks}")
    e("sub a3, a3, t5")
    e(f"li t6, {32*step}")
    e("mul a3, a3, t6")
    e("add a3, a2, a3")             # chunk base ptr
    e(f"li a4, {step}")             # j counter
    e(f".Lfs{step}_j:")
    e(f"li t6, {4*step}")           # byte stride between blocks
    e(f"addi a5, a3, {2*step}")
    e("vlse16.v v8, (a3), t6")
    e("vlse16.v v9, (a5), t6")
    mont("v17", 9, 12, scalar=False)
    e("vadd.vv v15, v8, v12")
    e("vsub.vv v16, v8, v12")
    e("vsse16.v v15, (a3), t6")
    e("vsse16.v v16, (a5), t6")
    e("addi a3, a3, 2")
    e("addi a4, a4, -1")
    e(f"bnez a4, .Lfs{step}_j")
    e("addi t4, t4, 8")
    e("addi t5, t5, -1")
    e(f"bnez t5, .Lfs{step}_c")

def gs_small(step, kbase, nblocks, barrett_sum=False):
    nchunks = nblocks // 8
    e(f"# inv small step={step} kbase={kbase} blocks={nblocks}")
    e(f"li t4, {kbase}")
    e(f"li t5, {nchunks}")
    e(f".Lis{step}_c:")
    e("vsetivli a6, 8, e16, m1, ta, mu")
    e("slli t6, t4, 1")
    e("add t6, a1, t6")
    e("vle16.v v17, (t6)")
    e(f"li a3, {nchunks}")
    e("sub a3, a3, t5")
    e(f"li t6, {32*step}")
    e("mul a3, a3, t6")
    e("add a3, a2, a3")
    e(f"li a4, {step}")
    e(f".Lis{step}_j:")
    e(f"li t6, {4*step}")
    e(f"addi a5, a3, {2*step}")
    e("vlse16.v v8, (a3), t6")
    e("vlse16.v v9, (a5), t6")
    e("vsub.vv v16, v8, v9")
    e("vadd.vv v15, v8, v9")
    if barrett_sum:
        barrett(15)
    mont("v17", 16, 16, scalar=False)
    e("vsse16.v v15, (a3), t6")
    e("vsse16.v v16, (a5), t6")
    e("addi a3, a3, 2")
    e("addi a4, a4, -1")
    e(f"bnez a4, .Lis{step}_j")
    e("addi t4, t4, 8")
    e("addi t5, t5, -1")
    e(f"bnez t5, .Lis{step}_c")

L.append("/* Aigis-Enc+ 128-point NTT/invNTT, RVV SEW=16, q=3329 (generated by gen_ntt.py).")
L.append(" * Montgomery: vmul/vmulh + QINV(-3327) + unsigned borrow mask, exact reference semantics.")
L.append(" * Barrett: vwmul 9, +2^14, >>15, *q, subtract. Pair layers: vlseg2/vsseg2.")
L.append(" * VLEN-agnostic vsetvli loops. Do not edit by hand; regenerate. */")
L.append(".text\n.balign 4")
L.append(".globl pqf_aigis_rvv_fwd128\n.type pqf_aigis_rvv_fwd128, @function\npqf_aigis_rvv_fwd128:")
e("li t1, -3327"); e("li t2, 3329"); e("mv a2, a0")
kb=1
for step,nb in ((64,1),(32,2),(16,4),(8,8),(4,16),(2,32)):
    init_layer(kb,nb)
    if step<=8: ct_small(step,kb,nb)
    else: ct_layer(step,kb,nb)
    kb+=nb
e("addi a3, a1, 128"); e("li a4, 64"); e("mv a5, a0")
pair_layer("fp", 64, 64, gs=False, barrett_both=True)
e("ret")
L.append(".size pqf_aigis_rvv_fwd128, .-pqf_aigis_rvv_fwd128")
L.append(".globl pqf_aigis_rvv_inv128\n.type pqf_aigis_rvv_inv128, @function\npqf_aigis_rvv_inv128:")
e("li t1, -3327"); e("li t2, 3329")
e("mv a3, a1"); e("li a4, 64"); e("mv a5, a0")
pair_layer("ip", 0, 64, gs=True)
e("mv a2, a0")
init_layer(64,32); gs_small(2,64,32)
init_layer(96,16); gs_small(4,96,16,barrett_sum=True)
init_layer(112,8); gs_small(8,112,8)
init_layer(120,4); gs_layer(16,120,4)
init_layer(124,2); gs_layer(32,124,2,barrett_sum=True)
init_layer(126,1); gs_layer(64,126,1,mont512=True)
e("ret")
L.append(".size pqf_aigis_rvv_inv128, .-pqf_aigis_rvv_inv128")
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))
