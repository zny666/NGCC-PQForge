#!/usr/bin/env python3
"""Generate vedak.S: Vedak 40-word SPN permutation layers, RVV.
  pqf_vedak_sbox(state)   : nibble-wise byte S-box (P4v) over 320 bytes, e8.
  pqf_vedak_linear(state) : apply_L 10x10 XOR matrix per column; rows are
                            contiguous 4-word e64 m1 vectors.
  pqf_vedak_perm(state)   : apply_P word perm (PI) + swap32 (ALPHA) + rotr32
                            halves (RHO*4), e64 gather + e32 vror (zvbb).
State: u64[40] little-endian, row i = state[i*4 .. i*4+3].
Run: python3 gen_vedak.py > vedak.S"""
L = []
def e(s): L.append("    " + s)

P4v = [1,0,5,6,12,9,2,8,10,7,3,15,14,11,4,13]
PI = [[2,3,0,1],[1,0,3,2],[3,2,1,0],[3,2,1,0],[1,0,3,2],
      [0,1,2,3],[0,1,2,3],[2,3,0,1],[2,3,0,1],[0,1,2,3]]
ALPHA = [[1,1,1,1],[0,0,0,0],[0,0,0,0],[1,1,1,1],[1,1,1,1],
         [0,0,0,0],[0,1,0,1],[0,1,0,1],[1,0,1,0],[1,0,1,0]]
RHO = [4,1,3,0,7,0,5,3,5,1]
LMAP = [[0,2,6,7,8],[2,4,5,8,9],[0,3,5,6,9],[1,4,5,6,7],[1,3,7,8,9],
        [0,1,2,5,7,9],[0,3,4,5,7,8],[2,3,4,6,7,9],[1,2,3,5,6,8],[0,1,4,6,8,9]]

def table(label, vals, fmt=".byte"):
    L.append(f"{label}:")
    for i in range(0, len(vals), 16):
        L.append("    " + fmt + " " + ",".join(str(v) for v in vals[i:i+16]))

L.append("/* Vedak SPN layers, RVV (gen_vedak.py). e8 nibble S-box, e64 row XOR")
L.append(" * matrix, e64 gather + e32 vror perm. VLEN>=256. Do not edit; regenerate. */")
L.append('.section .rodata')
L.append('.balign 4')
table("pqf_vk_p4", P4v)
# PI as u64 indices (10 rows x 4)
L.append("pqf_vk_pi:")
for row in PI:
    L.append("    .quad " + ",".join(str(v) for v in row))
# ALPHA as 4-bit masks per row (bit j = ALPHA[i][j])
L.append("pqf_vk_alpha:")
L.append("    .byte " + ",".join(str(sum(ALPHA[i][j] << j for j in range(4))) for i in range(10)))
# RHO*4 shift per row
L.append("pqf_vk_shift:")
L.append("    .byte " + ",".join(str(RHO[i]*4) for i in range(10)))

L.append(".text\n.balign 4")
# ================= S-box =================
L.append(".globl pqf_vedak_sbox\n.type pqf_vedak_sbox, @function\npqf_vedak_sbox:")
e("la t1, pqf_vk_p4")
e("vsetivli zero, 16, e8, m1, ta, ma")
e("vle8.v v11, (t1)")            # P4v table (16 lanes)
e("li t0, 320")                  # remaining bytes
e("mv t2, a0")
e(".Lvk_s:")
e("vsetvli t1, t0, e8, m1, ta, ma")
e("sub t0, t0, t1")
e("vle8.v v1, (t2)")
e("vsrl.vi v2, v1, 4")           # hi nibbles
e("vand.vi v3, v1, 15")          # lo nibbles
e("vrgather.vv v4, v11, v2")     # P4v[hi]
e("vrgather.vv v5, v11, v3")     # P4v[lo]
e("vsll.vi v4, v4, 4")
e("vor.vv v1, v4, v5")
e("vse8.v v1, (t2)")
e("add t2, t2, t1")
e("bnez t0, .Lvk_s")
e("ret")
L.append(".size pqf_vedak_sbox, .-pqf_vedak_sbox")

# ================= Linear =================
L.append(".globl pqf_vedak_linear\n.type pqf_vedak_linear, @function\npqf_vedak_linear:")
e("vsetivli zero, 4, e64, m1, ta, ma")
for i in range(10):
    e(f"addi t1, a0, {i*32}")
    e(f"vle64.v v{i+1}, (t1)")    # v1..v10 = rows 0..9
for k in range(10):
    src = LMAP[k]
    e(f"vmv.v.v v{k+11}, v{src[0]+1}")
    for i in src[1:]:
        e(f"vxor.vv v{k+11}, v{k+11}, v{i+1}")
for k in range(10):
    e(f"addi t1, a0, {k*32}")
    e(f"vse64.v v{k+11}, (t1)")
e("ret")
L.append(".size pqf_vedak_linear, .-pqf_vedak_linear")

# ================= Perm =================
L.append(".globl pqf_vedak_perm\n.type pqf_vedak_perm, @function\npqf_vedak_perm:")
e("la t3, pqf_vk_pi")
e("la t4, pqf_vk_alpha")
e("la t5, pqf_vk_shift")
e("li t6, 0")                    # row index
e(".Lvk_p:")
e("vsetivli zero, 4, e64, m1, ta, ma")
e(f"slli t1, t6, 5")
e("add t1, a0, t1")
e("vle64.v v1, (t1)")            # row
# PI gather
e("slli t2, t6, 5")
e("add t2, t3, t2")
e("vle64.v v2, (t2)")            # PI indices (4 u64)
e("vrgather.vv v3, v1, v2")      # permuted row
# swap32 where ALPHA (ror64 by 32), mask-undisturbed
e("vmv.v.v v4, v3")              # v4 = permuted row
e("lbu t2, (t4)")
e("vmv.s.x v0, t2")              # mask bit j = ALPHA[i][j]
e("li t2, 32")
e("vsetivli zero, 4, e64, m1, tu, mu")
e("vror.vx v4, v3, t2, v0.t")    # active: swap32; inactive: keep v4 (=v3)
e("vsetivli zero, 4, e64, m1, ta, ma")
# rotr32 on each 32-bit half: e32 view (8 lanes)
e("lbu t2, (t5)")                # shift = RHO[i]*4
e("vsetivli zero, 8, e32, m1, ta, ma")
e("vror.vx v4, v4, t2")
e("vsetivli zero, 4, e64, m1, ta, ma")
e("slli t1, t6, 5")
e("add t1, a0, t1")
e("vse64.v v4, (t1)")
e("addi t4, t4, 1")
e("addi t5, t5, 1")
e("addi t6, t6, 1")
e("li t2, 10")
e("blt t6, t2, .Lvk_p")
e("ret")
L.append(".size pqf_vedak_perm, .-pqf_vedak_perm")
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))