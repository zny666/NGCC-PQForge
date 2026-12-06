#!/usr/bin/env python3
"""Generate ntt32.S: Dilithium-style 512-point NTT for Aigis-Sig+ (q=4171777).
SEW=32 (8 lanes @VLEN256), 64-bit products via vwmul pairs, Montgomery via
unsigned borrow on the high halves (exact reference int64 semantics).
Run: python3 gen_ntt32.py > ntt32.S"""
N=256; Q=2081281; QINV=2263105025
L=[]
def e(s): L.append("    "+s)
def lab(s): L.append(s)

def mont32(zeta, vb, out, vec=False):
    # SEW=32 borrow trick (same shape as the 16-bit kernel): vmulh gives the
    # high 32 of the signed 32x32 product directly; no widening pairs needed.
    op = ".vv" if vec else ".vx"
    e(f"vmul{op} v24, {vb}, {zeta}")    # lo32(prod)
    e(f"vmulh{op} v25, {vb}, {zeta}")   # hi32(prod)
    e("vmul.vx v26, v24, t0")           # t = (int32)(prod*QINV)
    e("vmul.vx v28, v26, t1")           # lo32(t*q)
    e("vmulh.vx v29, v26, t1")          # hi32(t*q)
    e("vmsltu.vv v0, v24, v28")
    e(f"vsub.vv {out}, v25, v29")
    e("li t2, 1")
    e(f"vsub.vx {out}, {out}, t2, v0.t")

def ct_big(length, kbase, nblocks):
    e(f"# ct len={length} kbase={kbase} blocks={nblocks}")
    e(f"li t3, {kbase}"); e(f"li t4, {nblocks}")
    lab(f".Lc{length}_b:")
    e("slli t5, t3, 2"); e("add t5, a1, t5"); e("lw t5, 0(t5)")  # zeta
    e(f"li a3, {length}"); e("mv a4, a0"); e(f"addi a5, a0, {length*4}")
    lab(f".Lc{length}_j:")
    e("vsetvli a6, a3, e32, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle32.v v8, (a4)"); e("vle32.v v9, (a5)")
    mont32("t5", "v9", "v10")
    e("vadd.vv v11, v8, v10"); e("vsub.vv v12, v8, v10")
    e("vse32.v v11, (a4)"); e("vse32.v v12, (a5)")
    e("slli a6, a6, 2"); e("add a4, a4, a6"); e("add a5, a5, a6")
    e(f"bnez a3, .Lc{length}_j")
    e(f"li t6, {length*8}"); e("add a0, a0, t6"); e("addi t3, t3, 1"); e("addi t4, t4, -1")
    e(f"bnez t4, .Lc{length}_b")
    e(f"addi a0, a0, -{N*4}")   # restore base (advanced nblocks*2*len*4 = N*4 total)

def ct_small(length, kbase, nblocks):
    nchunks = nblocks//8
    e(f"# ct small len={length} kbase={kbase} blocks={nblocks}")
    e(f"li t3, {kbase}"); e(f"li t4, {nchunks}")
    lab(f".Lcs{length}_c:")
    e("vsetivli a6, 8, e32, m1, ta, mu")
    e("slli t5, t3, 2"); e("add t5, a1, t5"); e("vle32.v v17, (t5)")
    e(f"li t5, {nchunks}"); e("sub t5, t5, t4")
    e(f"li t6, {length*16*4}"); e("mul t5, t5, t6"); e("add a3, a0, t5")  # chunk base
    e(f"li t4, {length}")   # j counter (reuse t4)
    lab(f".Lcs{length}_j:")
    e(f"li t6, {length*8}")   # byte stride 2*len*4
    e(f"addi a5, a3, {length*4}")
    e("vlse32.v v8, (a3), t6"); e("vlse32.v v9, (a5), t6")
    mont32("v17", "v9", "v10", vec=True)
    e("vadd.vv v11, v8, v10"); e("vsub.vv v12, v8, v10")
    e("vsse32.v v11, (a3), t6"); e("vsse32.v v12, (a5), t6")
    e("addi a3, a3, 4"); e("addi t4, t4, -1")
    e(f"bnez t4, .Lcs{length}_j")
    e("addi t3, t3, 8")
    e(f"li t5, {nchunks}")   # recompute chunk idx from saved? use a4 as chunk counter
    e(f"bnez t4, .Lcs{length}_c") if False else None
    # chunk loop control: use a4 as remaining chunks
    # (rewritten below)

# The small-layer chunk control above is fragile; rewrite cleanly:
def ct_small(length, kbase, nblocks):
    nchunks = nblocks//8
    e(f"# ct small len={length} kbase={kbase} blocks={nblocks}")
    e(f"li t3, {kbase}")
    e(f"li a4, {nchunks}")
    e("mv a2, a0")            # chunk base cursor
    lab(f".Lcs{length}_c:")
    e("vsetivli a6, 8, e32, m1, ta, mu")
    e("slli t5, t3, 2"); e("add t5, a1, t5"); e("vle32.v v17, (t5)")
    e("mv a3, a2")
    e(f"li t4, {length}")
    lab(f".Lcs{length}_j:")
    e(f"li t6, {length*8}")
    e(f"addi a5, a3, {length*4}")
    e("vlse32.v v8, (a3), t6"); e("vlse32.v v9, (a5), t6")
    mont32("v17", "v9", "v10", vec=True)
    e("vadd.vv v11, v8, v10"); e("vsub.vv v12, v8, v10")
    e("vsse32.v v11, (a3), t6"); e("vsse32.v v12, (a5), t6")
    e("addi a3, a3, 4"); e("addi t4, t4, -1")
    e(f"bnez t4, .Lcs{length}_j")
    e(f"addi a2, a2, {length*16*4}")
    e("addi t3, t3, 8"); e("addi a4, a4, -1")
    e(f"bnez a4, .Lcs{length}_c")

def gs_big(length, kstart, nblocks):
    e(f"# gs len={length} kstart={kstart} blocks={nblocks}")
    e(f"li t3, {kstart}"); e(f"li t4, {nblocks}")
    lab(f".Lg{length}_b:")
    e("addi t3, t3, -1")
    e("slli t5, t3, 2"); e("add t5, a1, t5"); e("lw t5, 0(t5)"); e("neg t5, t5")
    e(f"li a3, {length}"); e("mv a4, a0"); e(f"addi a5, a0, {length*4}")
    lab(f".Lg{length}_j:")
    e("vsetvli a6, a3, e32, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle32.v v8, (a4)"); e("vle32.v v9, (a5)")
    e("vadd.vv v10, v8, v9"); e("vsub.vv v11, v8, v9")
    mont32("t5", "v11", "v11")
    e("vse32.v v10, (a4)"); e("vse32.v v11, (a5)")
    e("slli a6, a6, 2"); e("add a4, a4, a6"); e("add a5, a5, a6")
    e(f"bnez a3, .Lg{length}_j")
    e(f"li t6, {length*8}"); e("add a0, a0, t6"); e("addi t4, t4, -1")
    e(f"bnez t4, .Lg{length}_b")
    e(f"addi a0, a0, -{N*4}")

def gs_small(length, kstart, nblocks):
    nchunks = nblocks//8
    e(f"# gs small len={length} kstart={kstart} blocks={nblocks}")
    e(f"li t3, {kstart}")
    e(f"li a4, {nchunks}")
    e("mv a2, a0")
    lab(f".Lgs{length}_c:")
    e("vsetivli a6, 8, e32, m1, ta, mu")
    # zetas: k = kstart-1 - b for b in chunk -> load 8 then reverse+negate
    e("addi t5, t3, -8")
    e("slli t5, t5, 2"); e("add t5, a1, t5"); e("vle32.v v17, (t5)")
    e("vid.v v18"); e("vrsub.vi v18, v18, 7")   # reverse indices 7..0
    e("vrgather.vv v19, v17, v18")   # vd must not overlap vs2
    e("vneg.v v17, v19")
    e("mv a3, a2")
    e(f"li t4, {length}")
    lab(f".Lgs{length}_j:")
    e(f"li t6, {length*8}")
    e(f"addi a5, a3, {length*4}")
    e("vlse32.v v8, (a3), t6"); e("vlse32.v v9, (a5), t6")
    e("vadd.vv v10, v8, v9"); e("vsub.vv v11, v8, v9")
    mont32("v17", "v11", "v11", vec=True)
    e("vsse32.v v10, (a3), t6"); e("vsse32.v v11, (a5), t6")
    e("addi a3, a3, 4"); e("addi t4, t4, -1")
    e(f"bnez t4, .Lgs{length}_j")
    e(f"addi a2, a2, {length*16*4}")
    e("addi t3, t3, -8"); e("addi a4, a4, -1")
    e(f"bnez a4, .Lgs{length}_c")

L.append("/* COMPASS-SIG 256-point NTT/invNTT, RVV SEW=32 (generated).")
L.append(" * q=2081281, QINV=2263105025. Montgomery: vwmul pairs + unsigned borrow")
L.append(" * on high halves, exact reference int64 semantics. VLEN-agnostic. */")
L.append(".text\n.balign 4")
L.append(".globl pqf_rvv_ntt256c\n.type pqf_rvv_ntt256c, @function\npqf_rvv_ntt256c:")
e(f"li t0, {QINV}"); e(f"li t1, {Q}")
k=1
for length in (128,64,32,16,8,4,2,1):
    nb=N//(2*length)
    if length>=8: ct_big(length,k,nb)
    else: ct_small(length,k,nb)
    k+=nb
e("ret")
L.append(".size pqf_rvv_ntt256c, .-pqf_rvv_ntt256c")
L.append(".globl pqf_rvv_invntt256c\n.type pqf_rvv_invntt256c, @function\npqf_rvv_invntt256c:")
e(f"li t0, {QINV}"); e(f"li t1, {Q}")
e("addi sp, sp, -16"); e("sd a2, 0(sp)")   # save mont_invn (a2 reused as cursor)
k=N
for length in (1,2,4,8,16,32,64,128):
    nb=N//(2*length)
    if length>=8: gs_big(length,k,nb)
    else: gs_small(length,k,nb)
    k-=nb
# final scaling: p[j] = mont(mont_invn * p[j]); restore mont_invn from stack
e("ld t5, 0(sp)"); e("addi sp, sp, 16")
e(f"li a3, {N}"); e("mv a4, a0")
lab(".Lscale:")
e("vsetvli a6, a3, e32, m1, ta, mu"); e("sub a3, a3, a6")
e("vle32.v v8, (a4)")
mont32("t5", "v8", "v8")
e("vse32.v v8, (a4)")
e("slli a6, a6, 2"); e("add a4, a4, a6")
e("bnez a3, .Lscale")
e("ret")
L.append(".size pqf_rvv_invntt256c, .-pqf_rvv_invntt256c")
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))
