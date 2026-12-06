#!/usr/bin/env python3
"""Generate champ.S: fused CHAMP mulmod (schoolbook + pseudo-Mersenne reduction),
all in registers, no intermediate memory traffic.
  pqf_champ_mulmod256(r,a,b): r = a*b mod (2^256-36113), 4x4 limbs.
  pqf_champ_mulmod128(r,a,b): r = a*b mod (2^128-15449), 2x2 limbs.
Run: python3 gen_champ.py > champ.S"""
L = []
def e(s): L.append("    " + s)

def schoolbook(n, areg, breg, preg):
    """Operand-scanning schoolbook, fully unrolled, product in preg[0..2n-1].
    areg[i], breg[j] hold limbs; carry in t2; temps t0(lo) t1(hi) t3 t4 t5 t6."""
    for k in range(2 * n):
        e(f"mv {preg[k]}, zero")
    for i in range(n):
        e("li t2, 0")
        for j in range(n):
            k = i + j
            e(f"mul t0, {areg[i]}, {breg[j]}")
            e(f"mulhu t1, {areg[i]}, {breg[j]}")
            e(f"add t3, {preg[k]}, t2")
            e(f"sltu t4, t3, t2")
            e(f"add t5, t3, t0")
            e(f"sltu t6, t5, t3")
            e(f"mv {preg[k]}, t5")
            e("add t2, t1, t4")
            e("add t2, t2, t6")
        e(f"add {preg[i+n]}, {preg[i+n]}, t2")

def reduce(n, c, loreg, hireg, hcreg, tag):
    """r = lo + hi*c folded mod (2^(64n) - c). loreg/hireg n limbs each.
    hcreg[0..n] scratch (n+1). Result left in loreg[0..n-1]. c in a7."""
    e(f"li a7, {c}")
    # Step 1: hc = hi * c  (n limbs + tiny top)
    e("li t2, 0")
    for i in range(n):
        e(f"mul t0, {hireg[i]}, a7")
        e(f"mulhu t1, {hireg[i]}, a7")
        e(f"add {hcreg[i]}, t0, t2")
        e(f"sltu t3, {hcreg[i]}, t2")
        e("add t2, t1, t3")
    e(f"mv {hcreg[n]}, t2")
    # Step 2: t = lo + hc
    e("li t2, 0")
    for i in range(n):
        e(f"add t0, {loreg[i]}, {hcreg[i]}")
        e(f"sltu t1, t0, {loreg[i]}")
        e("add t0, t0, t2")
        e("sltu t3, t0, t2")
        e("add t2, t1, t3")
        e(f"mv {loreg[i]}, t0")
    e(f"add {hcreg[n]}, {hcreg[n]}, t2")
    # Step 3: extra = t_top * c (< 2^32), add into lo with carry chain
    e(f"mul t0, {hcreg[n]}, a7")
    e(f"add t1, {loreg[0]}, t0")
    e(f"sltu t2, t1, {loreg[0]}")
    e(f"mv {loreg[0]}, t1")
    for i in range(1, n):
        e(f"add t1, {loreg[i]}, t2")
        e(f"sltu t2, t1, {loreg[i]}")
        e(f"mv {loreg[i]}, t1")
    e(f"beqz t2, .Lnc{tag}")
    # overflow 2^(64n) folds to +c
    e(f"add {loreg[0]}, {loreg[0]}, a7")
    if n == 2:
        e(f"sltu t3, {loreg[0]}, a7")
        e(f"add {loreg[1]}, {loreg[1]}, t3")
    e(f".Lnc{tag}:")
    # Step 4: if r >= p subtract p. p = 2^(64n) - c, top n-1 limbs all -1,
    # limb0 = 2^64 - c. r >= p iff top limbs == -1 and limb0 >= 2^64-c.
    low64 = (1 << 64) - c
    e("li t0, -1")
    for i in range(n - 1, 0, -1):
        e(f"bne {loreg[i]}, t0, .Ldone{tag}")
    e(f"li t0, {low64}")
    e(f"bltu {loreg[0]}, t0, .Ldone{tag}")
    # r -= p  ==  r += c (mod 2^(64n))
    e(f"add t1, {loreg[0]}, a7")
    e(f"sltu t2, t1, {loreg[0]}")
    e(f"mv {loreg[0]}, t1")
    for i in range(1, n):
        e(f"add t1, {loreg[i]}, t2")
        e(f"sltu t2, t1, {loreg[i]}")
        e(f"mv {loreg[i]}, t1")
    e(f".Ldone{tag}:")

L.append("/* CHAMP fused mulmod, RISC-V mul/mulhu, register-only (gen_champ.py).")
L.append(" * pqf_champ_mulmod256: mod 2^256-36113; pqf_champ_mulmod128: mod 2^128-15449.")
L.append(" * Operand-scanning schoolbook + pseudo-Mersenne fold, no intermediate stores.")
L.append(" * Do not edit by hand; regenerate. */")
L.append(".text\n.balign 4")

# ---- 256-bit: callee-saved s0-s11 ----
L.append(".globl pqf_champ_mulmod256\n.type pqf_champ_mulmod256, @function\npqf_champ_mulmod256:")
e("addi sp, sp, -96")
for i in range(12):
    e(f"sd s{i}, {i*8}(sp)")
a = ["s0", "s1", "s2", "s3"]
b = ["s4", "s5", "s6", "s7"]
p = ["s8", "s9", "s10", "s11", "a3", "a4", "a5", "a6"]
for i in range(4):
    e(f"ld {a[i]}, {i*8}(a1)")
    e(f"ld {b[i]}, {i*8}(a2)")
schoolbook(4, a, b, p)
# reduction: lo = p0..p3 (s8..s11), hi = p4..p7 (a3..a6), hc scratch = s0..s4
reduce(4, 36113, ["s8", "s9", "s10", "s11"], ["a3", "a4", "a5", "a6"],
       ["s0", "s1", "s2", "s3", "s4"], "256")
for i in range(4):
    e(f"sd {p[i]}, {i*8}(a0)")
for i in range(12):
    e(f"ld s{i}, {i*8}(sp)")
e("addi sp, sp, 96")
e("ret")
L.append(".size pqf_champ_mulmod256, .-pqf_champ_mulmod256")

# ---- 128-bit: caller-saved only, limbs loaded from memory (no s-reg frame) ----
L.append(".globl pqf_champ_mulmod128\n.type pqf_champ_mulmod128, @function\npqf_champ_mulmod128:")
p = ["a3", "a4", "a5", "a6"]
for k in range(4):
    e(f"mv {p[k]}, zero")
# t0=ai, t1=bj, t2=carry, t3=lo then c2, t4=hi, t5=s then s2, t6=c1
for i in range(2):
    e(f"ld t0, {8*i}(a1)")
    e("li t2, 0")
    for j in range(2):
        k = i + j
        e(f"ld t1, {8*j}(a2)")
        e("mul t3, t0, t1")
        e("mulhu t4, t0, t1")
        e(f"add t5, {p[k]}, t2")
        e("sltu t6, t5, t2")
        e("add t5, t5, t3")
        e("sltu t3, t5, t3")
        e(f"mv {p[k]}, t5")
        e("add t2, t4, t6")
        e("add t2, t2, t3")
    e(f"add {p[i+2]}, {p[i+2]}, t2")
# reduction: lo = p0,p1 (a3,a4), hi = p2,p3 (a5,a6), hc scratch = t4,t5,t6
reduce(2, 15449, ["a3", "a4"], ["a5", "a6"], ["t4", "t5", "t6"], "128")
e("sd a3, 0(a0)")
e("sd a4, 8(a0)")
e("ret")
L.append(".size pqf_champ_mulmod128, .-pqf_champ_mulmod128")
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))