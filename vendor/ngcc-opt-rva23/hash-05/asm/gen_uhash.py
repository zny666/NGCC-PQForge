#!/usr/bin/env python3
"""Generate uhash.S: uHash RoundFunction + NibblePermuitation, RVV e8 m1 (VLEN>=256).
The 32-byte state fits one m1 vector at VLEN=256. S-box is nibble-wise (P4 on each
nibble); ROL32_4/8/20 are byte gathers + nibble shifts; NibblePermuitation is two
composite-index gathers over a hi||lo expansion.
  pqf_uhash_round(P, C, RK)      : a0=P[32], a1=C[32], a2=RK[32]
  pqf_uhash_nibperm_f(x, y)      : a0=x[16], a1=y[16], perm F
  pqf_uhash_nibperm_g(x, y)      : perm G
Run: python3 gen_uhash.py > uhash.S"""
L = []
def e(s): L.append("    " + s)

P4 = [3,0,6,2,5,4,15,14,10,8,7,9,1,12,13,11]
PL = [28,18,16,26,30,22,29,23,27,17,24,31,25,19,21,20,3,10,4,15,14,5,7,13,12,0,11,1,9,2,6,8]
PR = [0,2,1,12,11,8,13,7,10,4,6,5,3,14,9,15,22,18,27,23,24,31,20,28,29,17,16,19,25,30,26,21]
F  = [11,3,14,2,9,10,12,0,4,13,7,8,15,6,5,1,16,19,27,22,31,26,20,30,23,29,25,18,24,21,28,17]
G  = [23,3,31,2,0,20,21,15,13,29,14,30,12,28,22,1,17,24,8,5,27,16,6,11,25,18,19,10,7,9,26,4]

def idx_aa(j): return j//2 if j % 2 == 0 else 16 + j//2
def composite(P):
    ie = [idx_aa(P[2*i]) for i in range(16)]
    io = [idx_aa(P[2*i+1]) for i in range(16)]
    return ie, io
def rotidx(k): return [(j//4)*4 + (j%4+k)%4 for j in range(16)]
IDX8, IDX16, IDX3 = rotidx(1), rotidx(2), rotidx(3)
IE_PL, IO_PL = composite(PL)
IE_PR, IO_PR = composite(PR)
IE_F, IO_F = composite(F)
IE_G, IO_G = composite(G)

def setvl(n):
    if n <= 31:
        e(f"vsetivli zero, {n}, e8, m1, ta, ma")
    else:
        e(f"li t0, {n}")
        e("vsetvli zero, t0, e8, m1, ta, ma")

def table(label, vals):
    L.append(f"{label}:")
    for i in range(0, len(vals), 16):
        L.append("    .byte " + ",".join(str(v) for v in vals[i:i+16]))

# ---- nibble permute body: src vreg (16 lanes) -> dst vreg, using ie/io tables ----
def nibperm(src, dst, ie_label, io_label):
    e(f"vsrl.vi v3, {src}, 4")        # hi
    e(f"vand.vi v4, {src}, 15")       # lo
    setvl(32)
    e("vmv.v.v v16, v3")              # v_hl low16 = hi
    e("vslideup.vi v16, v4, 16")      # v_hl high16 = lo
    setvl(16)
    e(f"la t1, {ie_label}")
    e("vle8.v v19, (t1)")
    e(f"la t1, {io_label}")
    e("vle8.v v20, (t1)")
    e("vrgather.vv v17, v16, v19")    # even nibbles
    e("vrgather.vv v18, v16, v20")    # odd nibbles
    e("vsll.vi v17, v17, 4")
    e(f"vor.vv {dst}, v17, v18")

L.append("/* uHash RoundFunction + NibblePermuitation, RVV e8 m1 (gen_uhash.py).")
L.append(" * Nibble-wise S-box (P4), byte-gather ROL32_4/8/20, composite-index nibble perm.")
L.append(" * VLEN-agnostic for VLEN>=256 (32-byte state in m1). Do not edit; regenerate. */")
L.append('.section .rodata')
L.append('.balign 4')
table("pqf_uh_p4", P4)
table("pqf_uh_idx8", IDX8)
table("pqf_uh_idx16", IDX16)
table("pqf_uh_idx3", IDX3)
table("pqf_uh_ie_pl", IE_PL); table("pqf_uh_io_pl", IO_PL)
table("pqf_uh_ie_pr", IE_PR); table("pqf_uh_io_pr", IO_PR)
table("pqf_uh_ie_f", IE_F);   table("pqf_uh_io_f", IO_F)
table("pqf_uh_ie_g", IE_G);   table("pqf_uh_io_g", IO_G)

L.append(".text\n.balign 4")
# ================= RoundFunction =================
L.append(".globl pqf_uhash_round\n.type pqf_uhash_round, @function\npqf_uhash_round:")
# load 16-byte tables
setvl(16)
e("la t1, pqf_uh_p4");    e("vle8.v v7, (t1)")
e("la t1, pqf_uh_idx8");  e("vle8.v v13, (t1)")
e("la t1, pqf_uh_idx16"); e("vle8.v v14, (t1)")
e("la t1, pqf_uh_idx3");  e("vle8.v v15, (t1)")
# PK = P ^ RK  (32 bytes)
setvl(32)
e("vle8.v v1, (a0)")
e("vle8.v v2, (a2)")
e("vxor.vv v1, v1, v2")
# nibble-wise S-box on all 32 bytes
e("vsrl.vi v3, v1, 4")
e("vand.vi v4, v1, 15")
e("vrgather.vv v5, v7, v3")
e("vrgather.vv v6, v7, v4")
e("vsll.vi v5, v5, 4")
e("vor.vv v1, v5, v6")          # v1 = SPK
# split X = SPK[0:16], Y = SPK[16:32]
setvl(16)
e("vmv.v.v v8, v1")             # X
e("vslidedown.vi v9, v1, 16")   # Y
# linear layer
e("vxor.vv v9, v8, v9")         # Y ^= X
# X ^= ROL32_4(Y)
e("vrgather.vv v10, v9, v13")
e("vsll.vi v11, v9, 4")
e("vsrl.vi v10, v10, 4")
e("vor.vv v10, v11, v10")
e("vxor.vv v8, v8, v10")
# Y ^= ROL32_8(X)
e("vrgather.vv v10, v8, v13")
e("vxor.vv v9, v9, v10")
# X ^= ROL32_8(Y)
e("vrgather.vv v10, v9, v13")
e("vxor.vv v8, v8, v10")
# Y ^= ROL32_20(X)
e("vrgather.vv v11, v8, v14")
e("vrgather.vv v12, v8, v15")
e("vsll.vi v11, v11, 4")
e("vsrl.vi v12, v12, 4")
e("vor.vv v10, v11, v12")
e("vxor.vv v9, v9, v10")
# X ^= Y
e("vxor.vv v8, v8, v9")
# CL = NibblePerm(X, PL); CR = NibblePerm(Y, PR)
nibperm("v8", "v21", "pqf_uh_ie_pl", "pqf_uh_io_pl")
nibperm("v9", "v22", "pqf_uh_ie_pr", "pqf_uh_io_pr")
# C = CL || CR
setvl(16)
e("vse8.v v21, (a1)")
e("addi t1, a1, 16")
e("vse8.v v22, (t1)")
e("ret")
L.append(".size pqf_uhash_round, .-pqf_uhash_round")

# ================= NibblePermuitation F / G =================
for tag, ie, io in (("f", "pqf_uh_ie_f", "pqf_uh_io_f"),
                    ("g", "pqf_uh_ie_g", "pqf_uh_io_g")):
    L.append(f".globl pqf_uhash_nibperm_{tag}\n.type pqf_uhash_nibperm_{tag}, @function\npqf_uhash_nibperm_{tag}:")
    setvl(16)
    e("vle8.v v8, (a0)")
    nibperm("v8", "v17", ie, io)
    e("vse8.v v17, (a1)")
    e("ret")
    L.append(f".size pqf_uhash_nibperm_{tag}, .-pqf_uhash_nibperm_{tag}")
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))