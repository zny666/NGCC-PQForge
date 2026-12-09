#!/usr/bin/env python3
"""Emit the scalar register-resident ZuD leaf shared by hash-30/31/32.

All lanes live in GPRs for the whole permutation.  rho's permutation is folded
into register renaming over its cycles, chi/theta become andn/xor networks, and
iota uses 12-bit immediates so no round-constant pointer is needed.  Rounds are
fully unrolled and entered by round count, matching Nrounds' last-nr semantics.

K3 m8 vrgather measured ~38 cycles/op here, so the vector formulation lost to
the reference; scalar register residency is the aarch64-proven route.
"""
import pathlib

RC = [0x58, 0x38, 0x3C0, 0xD0, 0x120, 0x14, 0x60, 0x2C, 0x380, 0xF0, 0x1A0, 0x12]

VARIANTS = {
    1280: dict(n=20, c=4, r=5, theta=(5, 14),
               rho_src=[0, 1, 2, 3, 7, 4, 5, 6, 9, 10, 11, 8, 12, 13, 14, 15, 18, 19, 16, 17],
               rho_rot=[0, 0, 0, 0, 5, 5, 5, 5, 24, 24, 24, 24, 1, 1, 1, 1, 3, 3, 3, 3],
               state=["s%d" % i for i in range(12)] + ["a%d" % i for i in range(8)],
               scratch=["t0", "t1", "t2", "t3", "t4", "t5", "t6"],
               save=["s%d" % i for i in range(12)]),
    1536: dict(n=24, c=8, r=3, theta=(20, 56), chi_sequential=True,
               rho_src=list(range(8)) + [13, 14, 15, 8, 9, 10, 11, 12] + [19, 20, 21, 22, 23, 16, 17, 18],
               rho_rot=[0] * 8 + [3] * 8 + [0] * 8,
               state=["s%d" % i for i in range(12)] + ["a%d" % i for i in range(8)] + ["t0", "t1", "t2", "t3"],
               scratch=["t4", "t5", "t6", "ra"],
               save=["s%d" % i for i in range(12)] + ["ra"]),
}


def cycles(src):
    seen, out = set(), []
    for i in range(len(src)):
        if i in seen or src[i] == i:
            continue
        cyc, j = [], i
        while j not in seen:
            seen.add(j)
            cyc.append(j)
            j = src[j]
        out.append(cyc)
    return out


def kernel(bits, v, e):
    n, c, r = v["n"], v["c"], v["r"]
    S, T = v["state"], v["scratch"]
    ta, tb = v["theta"]
    ra, rb = (64 - ta) % 64, (64 - tb) % 64
    p = "z%d" % bits
    ptr_slot = len(v["save"]) * 8
    par_off = ptr_slot + 8
    in_regs = c + 2 <= len(T)
    need = par_off + (0 if in_regs else c * 8)
    frame = 16 * ((need + 15) // 16)

    e(".p2align 4")
    e(".globl pqf_zud%d" % bits)
    e(".type pqf_zud%d,@function" % bits)
    e("pqf_zud%d:" % bits)
    e("    li t0, 12")
    e("    bleu a1, t0, .L%sok" % p)
    e("    mv a1, t0")
    e(".L%sok:" % p)
    e("    beqz a1, .L%sret" % p)
    e("    addi sp, sp, -%d" % frame)
    for k, reg in enumerate(v["save"]):
        e("    sd %s, %d(sp)" % (reg, k * 8))
    e("    sd a0, %d(sp)" % ptr_slot)
    ptr, d0, d1, nr = T[0], T[1], T[2], T[3]
    e("    mv %s, a1" % nr)
    e("    mv %s, a0" % ptr)
    for i in range(n):
        e("    ld %s, %d(%s)" % (S[i], i * 8, ptr))
    e("    li %s, 12" % d0)
    e("    sub %s, %s, %s" % (d0, d0, nr))
    e("    slli %s, %s, 3" % (d0, d0))
    e("    la %s, .L%sjt" % (d1, p))
    e("    add %s, %s, %s" % (d0, d0, d1))
    e("    ld %s, 0(%s)" % (d0, d0))
    e("    jr %s" % d0)

    def rho():
        for cyc in cycles(v["rho_src"]):
            m = len(cyc)
            rot = [(64 - v["rho_rot"][i]) % 64 for i in cyc]
            if m == 1:
                if rot[0]:
                    e("    rori %s, %s, %d" % (S[cyc[0]], S[cyc[0]], rot[0]))
                continue
            # new[cyc[k]] = ROR(old[cyc[k+1]], rot[cyc[k]]); park cyc[0] first
            if rot[m - 1]:
                e("    rori %s, %s, %d" % (T[0], S[cyc[0]], rot[m - 1]))
            else:
                e("    mv %s, %s" % (T[0], S[cyc[0]]))
            for k in range(m - 1):
                d, s = S[cyc[k]], S[cyc[k + 1]]
                if rot[k]:
                    e("    rori %s, %s, %d" % (d, s, rot[k]))
                else:
                    e("    mv %s, %s" % (d, s))
            e("    mv %s, %s" % (S[cyc[m - 1]], T[0]))
        for i in range(n):
            if v["rho_src"][i] == i and v["rho_rot"][i]:
                e("    rori %s, %s, %d" % (S[i], S[i], (64 - v["rho_rot"][i]) % 64))

    for rnd in range(12):
        e(".L%sr%d:" % (p, rnd))
        e("    xori %s, %s, %d" % (S[0], S[0], RC[rnd]))
        # chi: 1280 updates all r lanes from a snapshot; 1536 is a sequential
        # in-place chain where each step reads the already-updated predecessor.
        for x in range(c):
            g = [S[(x + k * c) % n] for k in range(r)]
            if v.get("chi_sequential"):
                for k in range(r):
                    e("    andn %s, %s, %s" % (T[0], g[(k + 2) % r], g[(k + 1) % r]))
                    e("    xor %s, %s, %s" % (g[k], g[k], T[0]))
            else:
                for k in range(r):
                    e("    andn %s, %s, %s" % (T[k], g[(k + 2) % r], g[(k + 1) % r]))
                for k in range(r):
                    e("    xor %s, %s, %s" % (g[k], g[k], T[k]))
        rho()
        # theta: every column parity must be read before any e is applied.
        in_regs = c + 2 <= len(T)
        if in_regs:
            for g in range(c):
                prev = [(g - 1 + c) % c + k * c for k in range(r)]
                e("    xor %s, %s, %s" % (T[g], S[prev[0]], S[prev[1]]))
                for k in range(2, r):
                    e("    xor %s, %s, %s" % (T[g], T[g], S[prev[k]]))
            for g in range(c):
                e("    rori %s, %s, %d" % (T[c], T[g], ra))
                e("    rori %s, %s, %d" % (T[c + 1], T[g], rb))
                e("    xor %s, %s, %s" % (T[c], T[c], T[c + 1]))
                for k in range(r):
                    lane = S[g + k * c]
                    e("    xor %s, %s, %s" % (lane, lane, T[c]))
        else:
            for g in range(c):
                prev = [(g - 1 + c) % c + k * c for k in range(r)]
                e("    xor %s, %s, %s" % (T[0], S[prev[0]], S[prev[1]]))
                for k in range(2, r):
                    e("    xor %s, %s, %s" % (T[0], T[0], S[prev[k]]))
                e("    sd %s, %d(sp)" % (T[0], par_off + g * 8))
            for g in range(c):
                # slot g already holds the parity of column (g-1) mod c
                e("    ld %s, %d(sp)" % (T[0], par_off + g * 8))
                e("    rori %s, %s, %d" % (T[1], T[0], ra))
                e("    rori %s, %s, %d" % (T[2], T[0], rb))
                e("    xor %s, %s, %s" % (T[1], T[1], T[2]))
                for k in range(r):
                    lane = S[g + k * c]
                    e("    xor %s, %s, %s" % (lane, lane, T[1]))
        rho()
    e("    ld %s, %d(sp)" % (ptr, ptr_slot))
    for i in range(n):
        e("    sd %s, %d(%s)" % (S[i], i * 8, ptr))
    for k, reg in enumerate(v["save"]):
        e("    ld %s, %d(sp)" % (reg, k * 8))
    e("    addi sp, sp, %d" % frame)
    e(".L%sret:" % p)
    e("    ret")
    e(".size pqf_zud%d, .-pqf_zud%d" % (bits, bits))
    e(".section .rodata")
    e(".p2align 3")
    e(".L%sjt:" % p)
    for k in range(12):
        e("    .quad .L%sr%d" % (p, k))
    e(".text")
    e("")


def build():
    L = ["/* Generated by asm/gen_zud.py - do not edit by hand. */", ".text"]
    for bits in (1280, 1536):
        kernel(bits, VARIANTS[bits], L.append)
    L += ['.section .note.GNU-stack,"",@progbits']
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    out = pathlib.Path(__file__).with_name("zud.S")
    text = build()
    out.write_text(text)
    print("wrote", out, len(text.splitlines()), "lines")
