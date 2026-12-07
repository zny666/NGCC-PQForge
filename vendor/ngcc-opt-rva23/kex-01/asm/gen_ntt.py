#!/usr/bin/env python3
"""Generate ntt.S for DKEM/ADKEX (Ding/Kyber-style NTT), RVV SEW=16.
Forward CT: t=fqmul(zeta,r[j+len]); r[j+len]=r[j]-t; r[j]=r[j]+t (int16 wrap),
zeta ascending from index 1. InvNTT GS: r[j]=barrett(t+r[j+len]);
r[j+len]=fqmul(zeta, r[j+len]-t); zeta descending from LEN-1; final scale f.
Montgomery: vmul/vmulh + QINV + unsigned borrow mask (mu). Barrett: vwmul v,
+2^25, >>26, narrow16, *q, subtract. Run: python3 gen_ntt.py > ntt.S"""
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

def barrett(vx, vconst):
    # vconst = scalar reg holding round(2^26/q); result back in vx (e16)
    e("mv t0, a6")
    e(f"vwmul.vx v18, v{vx}, {vconst}")
    e("vsetvli t3, t0, e32, m2, ta, mu")
    e("li t3, 33554432")
    e("vadd.vx v18, v18, t3")
    e("vsra.vi v18, v18, 26")
    e("vsetvli t3, t0, e16, m1, ta, mu")
    e("vnclip.wx v20, v18, x0")
    e("vmul.vx v20, v20, t2")
    e(f"vsub.vv v{vx}, v{vx}, v20")

def ct_layer(step, tag):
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
    if 4*step>2047:
        e(f"li t6, {4*step}"); e("add a2, a2, t6")
    else:
        e(f"addi a2, a2, {4*step}")
    e("addi t4, t4, 1"); e("addi t5, t5, -1")
    e(f"bnez t5, .Lf{step}{tag}_b")

def ct_small(step, nblocks, tag):
    nchunks=nblocks//8
    e(f"li t5, {nchunks}")
    label(f".Lfs{step}{tag}_c:")
    e("vsetivli a6, 8, e16, m1, ta, mu")
    e("slli t6, t4, 1"); e("add t6, a1, t6"); e("vle16.v v17, (t6)")
    e(f"li a3, {nchunks}"); e("sub a3, a3, t5")
    e(f"li t6, {32*step}"); e("mul a3, a3, t6"); e("add a3, a2, a3")
    e(f"li a4, {step}")
    label(f".Lfs{step}{tag}_j:")
    e(f"li t6, {4*step}"); e(f"addi a5, a3, {2*step}")
    e("vlse16.v v8, (a3), t6"); e("vlse16.v v9, (a5), t6")
    mont("v17", 9, 12, scalar=False)
    e("vadd.vv v15, v8, v12"); e("vsub.vv v16, v8, v12")
    e("vsse16.v v15, (a3), t6"); e("vsse16.v v16, (a5), t6")
    e("addi a3, a3, 2"); e("addi a4, a4, -1")
    e(f"bnez a4, .Lfs{step}{tag}_j")
    e("addi t4, t4, 8"); e("addi t5, t5, -1")
    e(f"bnez t5, .Lfs{step}{tag}_c")

def gs_layer(step, tag, vconst):
    label(f".Li{step}{tag}_b:")
    e("slli t6, t4, 1"); e("add t6, a1, t6"); e("lh t6, 0(t6)")
    e(f"li a3, {step}"); e("mv a4, a2"); e(f"addi a5, a2, {step*2}")
    label(f".Li{step}{tag}_j:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v8, (a4)"); e("vle16.v v9, (a5)")
    e("vadd.vv v15, v8, v9")
    barrett(15, vconst)
    e("vsub.vv v16, v9, v8")
    mont("t6", 16, 16)
    e("vse16.v v15, (a4)"); e("vse16.v v16, (a5)")
    e("slli a6, a6, 1"); e("add a4, a4, a6"); e("add a5, a5, a6")
    e(f"bnez a3, .Li{step}{tag}_j")
    if 4*step>2047:
        e(f"li t6, {4*step}"); e("add a2, a2, t6")
    else:
        e(f"addi a2, a2, {4*step}")
    e("addi t4, t4, -1"); e("addi t5, t5, -1")
    e(f"bnez t5, .Li{step}{tag}_b")

def gs_small(step, nblocks, tag, vconst):
    nchunks=nblocks//8
    e(f"li t5, {nchunks}")
    label(f".Lis{step}{tag}_c:")
    e("vsetivli a6, 8, e16, m1, ta, mu")
    e("slli t6, t4, 1"); e("add t6, a1, t6")
    e("li t3, -2"); e("vlse16.v v17, (t6), t3")
    e(f"li a3, {nchunks}"); e("sub a3, a3, t5")
    e(f"li t6, {32*step}"); e("mul a3, a3, t6"); e("add a3, a2, a3")
    e(f"li a4, {step}")
    label(f".Lis{step}{tag}_j:")
    e(f"li t6, {4*step}"); e(f"addi a5, a3, {2*step}")
    e("vlse16.v v8, (a3), t6"); e("vlse16.v v9, (a5), t6")
    e("vadd.vv v15, v8, v9")
    barrett(15, vconst)
    e("vsub.vv v16, v9, v8")
    mont("v17", 16, 16, scalar=False)
    e("vsse16.v v15, (a3), t6"); e("vsse16.v v16, (a5), t6")
    e("addi a3, a3, 2"); e("addi a4, a4, -1")
    e(f"bnez a4, .Lis{step}{tag}_j")
    e("addi t4, t4, -8"); e("addi t5, t5, -1")
    e(f"bnez t5, .Lis{step}{tag}_c")


def barrett_all(N, tag, vconst, step):
    e(f"li a3, {N}"); e("mv a4, a0")
    label(f".Lbr{step}{tag}:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v15, (a4)")
    barrett(15, vconst)
    e("vse16.v v15, (a4)")
    e("slli a6, a6, 1"); e("add a4, a4, a6")
    e(f"bnez a3, .Lbr{step}{tag}")

def gen(N, q, qinv, zlen, f, fwd_br=False, emit_inv=True):
    tag=f"_{N}_{q}"
    ftag=tag+("_br" if fwd_br else "")
    v=( (1<<26) + q//2 )//q
    L.append(f".globl pqf_dke_ntt{ftag}\n.type pqf_dke_ntt{ftag}, @function\npqf_dke_ntt{ftag}:")
    e(f"li t1, {qinv}"); e(f"li t2, {q}"); e("mv a2, a0")
    e("li t4, 1")
    if fwd_br:
        e(f"li t6, {v}"); e("mv a7, t6")
    step=N//2
    while step>=2:
        nb=N//(2*step)
        e("mv a2, a0")
        e(f"li t5, {nb}")
        if step<=8:
            ct_small(step, nb, ftag)
        else:
            ct_layer(step, ftag)
        if fwd_br and step in (64,8):
            barrett_all(N, ftag, "a7", step)
        step>>=1
    e("ret")
    L.append(f".size pqf_dke_ntt{ftag}, .-pqf_dke_ntt{ftag}")
    if not emit_inv:
        return
    L.append(f".globl pqf_dke_invntt{tag}\n.type pqf_dke_invntt{tag}, @function\npqf_dke_invntt{tag}:")
    e(f"li t1, {qinv}"); e(f"li t2, {q}")
    e(f"li t6, {v}"); e("mv a7, t6")   # a7 = barrett v const
    e(f"li t4, {zlen-1}")
    e("mv a2, a0")
    step=2
    while step<=N//2:
        nb=N//(2*step)
        e("mv a2, a0")
        e(f"li t5, {nb}")
        if step<=8:
            gs_small(step, nb, tag, "a7")
        else:
            gs_layer(step, tag, "a7")
        step<<=1
    # final scale: r[j]=fqmul(r[j], f); a2 holds f
    e(f"li t6, {f}")
    e(f"li a3, {N}"); e("mv a4, a0")
    label(f".Lsc{tag}:")
    e("vsetvli a6, a3, e16, m1, ta, mu"); e("sub a3, a3, a6")
    e("vle16.v v8, (a4)")
    mont("t6", 8, 8)
    e("vse16.v v8, (a4)")
    e("slli a6, a6, 1"); e("add a4, a4, a6")
    e(f"bnez a3, .Lsc{tag}")
    e("ret")
    L.append(f".size pqf_dke_invntt{tag}, .-pqf_dke_invntt{tag}")

L.append("/* DKEM/ADKEX Ding NTT, RVV SEW=16 (generated). Montgomery borrow trick;")
L.append(" * invNTT Barrett (vwmul v, +2^25, >>26, narrow, *q, sub); descending inv zetas. */")
L.append(".text\n.balign 4")
gen(256,3329,-3327,128,1441)
gen(512,7681,-7679,256,1912,fwd_br=False)
gen(512,7681,-7679,256,1912,fwd_br=True,emit_inv=False)
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))
