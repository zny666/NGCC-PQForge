#!/usr/bin/env python3
"""Generate chash.S: C Hash BigU-1536 round, RVV e8. 384-nibble state.
SBOX (vrgather, 16-entry), 9 row XOR mixes, COL_CONST, 2nd SBOX,
6 rows x 4 L/R sub-rounds (T1=L^R rotl P1; L^=T1; R=rotr1(R^T1)), RC inject.
Run: python3 gen_chash.py > chash.S"""
L=[]
def e(s): L.append("    "+s)
P1=[15,7,23,16]
ROWS_XOR=[(3,2),(4,0),(5,1),(0,3),(1,4),(2,5),(3,1),(4,2),(5,0)]
COL=[0xC,0x9,0x0,0x8,0xB,0x2]

L.append("/* C Hash BigU-1536 round, RVV e8 (generated). a0=s[384], a1=round r. */")
L.append(".text\n.balign 4")
L.append(".globl pqf_chash_round\n.type pqf_chash_round, @function\npqf_chash_round:")
# load SBOX into v1 (m4, 16 lanes)
e("vsetivli zero, 16, e8, m4, ta, ma")
e("la t0, .Lsbox")
e("vle8.v v4, (t0)")
# SBOX pass macro: 3 chunks of 128
def sbox_pass():
    e("li t3, 384")
    e("mv t4, a0")
    e(".Lsb_loop:")
    e("vsetvli t5, t3, e8, m4, ta, ma")
    e("sub t3, t3, t5")
    e("vle8.v v8, (t4)")
    e("vrgather.vv v16, v4, v8")   # vd=v16 != vs2=v1
    e("vse8.v v16, (t4)")
    e("add t4, t4, t5")
    e("bnez t3, .Lsb_loop")
# need unique labels per pass; use a counter
sb_count=[0]
def sbox_pass_u():
    sb_count[0]+=1
    n=sb_count[0]
    e("li t3, 384"); e("mv t4, a0")
    e(f".Lsb{n}:")
    e("vsetvli t5, t3, e8, m4, ta, ma"); e("sub t3, t3, t5")
    e("vle8.v v8, (t4)")
    e("vrgather.vv v16, v4, v8")
    e("vse8.v v16, (t4)")
    e("add t4, t4, t5"); e(f"bnez t3, .Lsb{n}")
sbox_pass_u()
# row mixes (64 nibbles, e8 m2)
e("li t0, 64"); e("vsetvli zero, t0, e8, m2, ta, ma")
for d,s in ROWS_XOR:
    e(f"addi t0, a0, {d*64}")
    e(f"addi t1, a0, {s*64}")
    e("vle8.v v8, (t0)")
    e("vle8.v v10, (t1)")
    e("vxor.vv v8, v8, v10")
    e("vse8.v v8, (t0)")
# COL_CONST
for row,c in enumerate(COL):
    e(f"addi t0, a0, {row*64}")
    e("vle8.v v8, (t0)")
    e(f"li t1, {c}")
    e("vxor.vx v8, v8, t1")
    e("vse8.v v8, (t0)")
# SBOX pass 2
sbox_pass_u()
# L/R sub-rounds: e8 m1 (32 lanes)
e("li t0, 32"); e("vsetvli zero, t0, e8, m1, ta, ma")
for row in range(6):
    for sub in range(4):
        e(f"addi t0, a0, {row*64}")       # L
        e(f"addi t1, t0, 32")            # R
        e("vle8.v v8, (t0)")             # L
        e("vle8.v v10, (t1)")            # R
        e("vxor.vv v12, v8, v10")        # T1=L^R
        e(f"la t2, .Lrot{P1[sub]}")
        e("vle8.v v13, (t2)")            # idx
        e("vrgather.vv v14, v12, v13")   # T1 rotl
        e("vxor.vv v8, v8, v14")         # L^=T1
        e("vse8.v v8, (t0)")
        e("vxor.vv v10, v10, v14")       # R^=T1
        e("la t2, .Lrot31")
        e("vle8.v v13, (t2)")
        e("vrgather.vv v16, v10, v13")   # rotr1 R
        e("vse8.v v16, (t1)")
# RC injection: x0[0..7] ^= nibbles of RC[r] (scalar)
e("la t0, .Lrc")
e("slli t1, a1, 2")
e("add t0, t0, t1")
e("lw t2, 0(t0)")           # rc
e("li t3, 0")
e(".Lrc_loop:")
e("li t4, 28")
e("slli t5, t3, 2")
e("sub t4, t4, t5")
e("srl t5, t2, t4")
e("andi t5, t5, 15")
e("add t6, a0, t3")
e("lbu t1, 0(t6)")
e("xor t1, t1, t5")
e("sb t1, 0(t6)")
e("addi t3, t3, 1")
e("li t4, 8")
e("blt t3, t4, .Lrc_loop")
e("ret")
L.append(".size pqf_chash_round, .-pqf_chash_round")
L.append(".section .rodata\n.balign 8")
L.append(".Lsbox: .byte 1,4,0,12,3,2,5,11,10,8,6,15,7,9,13,14")
for amt in [15,7,23,16,31]:
    L.append(f".Lrot{amt}: .byte "+",".join(str((i+amt)%32) for i in range(32)))
L.append(".Lrc: .word 0x243F6A88,0x85A308D3,0x13198A2E,0x03707344,0xA4093822,0x299F31D0,0x082EFA98,0xEC4E6C89,0x452821E6,0x38D01377,0xBE5466CF,0x34E90C6C,0xC0AC29B7,0xC97C50DD,0x3F84D5B5,0xB5470917,0x9216D5D9,0x8979FB1B,0xD1310BA6,0x98DFB5AC,0x2FFD72DB,0xD01ADFB7,0xB8E1AFED,0x6A267E96,0xBA7C9045,0xF12C7F99,0x24A19947,0xB3916CF7")
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))
