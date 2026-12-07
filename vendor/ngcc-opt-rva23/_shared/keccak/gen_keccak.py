#!/usr/bin/env python3
"""Generate perm4.S: 4-way parallel Keccak-f1600, RVV e64 m1 (VLEN>=256).
State layout: uint64_t s[25][4] lane-major, s[lane][state].
rho+pi via register renaming (24 in-place vror.vi with complemented amounts,
zero moves); theta stage-major interleaved; chi 3-temp 15-op row schedule in
two-row waves; iota from a .dword table. Left-rotate n == vror (64-n).
Run: python3 gen_keccak.py > perm4.S"""

RC = [
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
]
RHO = [
    [0, 36, 3, 41, 18],
    [1, 44, 10, 45, 2],
    [62, 6, 43, 15, 61],
    [28, 55, 25, 21, 56],
    [27, 20, 39, 8, 14],
]  # RHO[x][y]: left-rotation of lane x+5y

L = []
def e(s): L.append("    " + s)

def lane(x, y): return x + 5 * y
def pi(x, y): return lane(y, (2 * x + 3 * y) % 5)

# physical registers: state v1..v25, temps v26..v31
m = {l: l + 1 for l in range(25)}

e(".text")
e(".balign 4")
e(".globl pqf_keccak4_permute")
e(".type pqf_keccak4_permute, @function")
e("/* a0 = uint64_t s[25][4] lane-major; 4 independent Keccak-f1600 states */")
e("pqf_keccak4_permute:")
e("vsetivli zero, 4, e64, m1, ta, ma")
e("mv t5, a0")
for l in range(25):
    e(f"vle64.v v{m[l]}, (t5)")
    if l != 24:
        e("addi t5, t5, 32")
e("la t6, .Lrc")

import sys
NR = int(sys.argv[1]) if len(sys.argv) > 1 else 24
for rnd in range(NR):
    e(f"/* round {rnd} */")
    # theta: C[x] in v26+x, stage-major so 5 independent chains interleave
    for x in range(5):
        e(f"vxor.vv v{26 + x}, v{m[lane(x, 0)]}, v{m[lane(x, 1)]}")
    for y in range(2, 5):
        for x in range(5):
            e(f"vxor.vv v{26 + x}, v{26 + x}, v{m[lane(x, y)]}")
    # A[x,y] ^= C[x-1] (25 independent), rotate C in place, A[x,y] ^= rotC[x+1]
    for x in range(5):
        for y in range(5):
            e(f"vxor.vv v{m[lane(x, y)]}, v{m[lane(x, y)]}, v{26 + (x + 4) % 5}")
    for x in range(5):
        e(f"vror.vi v{26 + x}, v{26 + x}, 63")
    for x in range(5):
        for y in range(5):
            e(f"vxor.vv v{m[lane(x, y)]}, v{m[lane(x, y)]}, v{26 + (x + 1) % 5}")
    # rho + pi: rotate in place, rename logical->physical
    nm = {}
    for l in range(25):
        x, y = l % 5, l // 5
        if l != 0:
            e(f"vror.vi v{m[l]}, v{m[l]}, {(64 - RHO[x][y]) % 64}")
        nm[pi(x, y)] = m[l]
    m = nm
    # chi: 3-temp 15-op row schedule, two rows interleaved per wave.
    # t_x = ~in[x+1] & in[x+2]; out[x] = in[x] ^ t_x.
    # order: t4,t3,t2 -> out4, t1 -> out3, t0 -> out2, out1, out0
    def row_ops(y, tA, tB, tC):
        r = [m[lane(x, y)] for x in range(5)]
        ops = []
        def term(dst, x):
            ops.append(f"vnot.v v{dst}, v{r[(x + 1) % 5]}")
            ops.append(f"vand.vv v{dst}, v{dst}, v{r[(x + 2) % 5]}")
        term(tA, 4); term(tB, 3); term(tC, 2)
        ops.append(f"vxor.vv v{r[4]}, v{r[4]}, v{tA}")
        term(tA, 1)
        ops.append(f"vxor.vv v{r[3]}, v{r[3]}, v{tB}")
        term(tB, 0)
        ops.append(f"vxor.vv v{r[2]}, v{r[2]}, v{tC}")
        ops.append(f"vxor.vv v{r[1]}, v{r[1]}, v{tA}")
        ops.append(f"vxor.vv v{r[0]}, v{r[0]}, v{tB}")
        return ops
    for wave in ([0, 1], [2, 3], [4]):
        rows = [row_ops(y, 26 + 3 * i, 27 + 3 * i, 28 + 3 * i)
                for i, y in enumerate(wave)]
        for step in range(15):
            for ops in rows:
                e(ops[step])
    # iota
    e(f"ld t0, {rnd * 8}(t6)")
    e(f"vxor.vx v{m[0]}, v{m[0]}, t0")

e("mv t5, a0")
for l in range(25):
    e(f"vse64.v v{m[l]}, (t5)")
    if l != 24:
        e("addi t5, t5, 32")
e("ret")
e(".size pqf_keccak4_permute, .-pqf_keccak4_permute")
e(".section .rodata")
e(".balign 8")
e(".Lrc:")
for c in RC:
    e(f".dword 0x{c:016x}")
e('.section .note.GNU-stack,"",@progbits')

print("\n".join(L))