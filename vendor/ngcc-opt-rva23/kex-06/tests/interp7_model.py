#!/usr/bin/env python3
"""Executable specification of asm/nike.S: eval7 + mod-2^16 point products +
interp7, checked against an exact integer schoolbook convolution folded into
Z_8192[x]/(x^n+1).  Run: python3 tests/interp7_model.py

This is the model the assembly was derived from; it pins the evaluation-point
order, the interpolation identities and the bit budget (each /2 costs one known
bit, and 13 bits survive -- exactly what the final & (q-1) needs).
"""
import random
M = 1 << 16
MASK13 = 8191
INV3 = 43691; INV9 = 36409; INV15 = 61167
assert (3*INV3) % M == 1 and (9*INV9) % M == 1 and (15*INV15) % M == 1

def eval7(src, k):
    # order: inf,2,1,-1,1/2,-1/2,0 ; each mod 2^16
    out = []
    for m in range(7):
        out.append([0]*k)
    for i in range(k):
        a0,a1,a2,a3 = src[i], src[i+k], src[i+2*k], src[i+3*k]
        out[0][i] = a3 % M
        out[1][i] = (8*a3+4*a2+2*a1+a0) % M
        out[2][i] = (a0+a1+a2+a3) % M
        out[3][i] = (a0-a1+a2-a3) % M
        out[4][i] = (8*a0+4*a1+2*a2+a3) % M
        out[5][i] = (8*a0-4*a1+2*a2-a3) % M
        out[6][i] = a0 % M
    return out

def convmod(a, b, k):
    r = [0]*(2*k)
    for i in range(k):
        for j in range(k):
            r[i+j] = (r[i+j] + a[i]*b[j]) % M
    return r

def interp7(pe, k):
    out = [0]*(8*k)
    for i in range(2*k):
        p0,p1,p2,p3,p4,p5,p6 = (pe[m][i] for m in range(7))
        C6 = p0; C0 = p6
        E1 = ((p2+p3) % M) >> 1
        O1 = ((p2-p3) % M) >> 1
        E2 = ((p4+p5) % M) >> 1
        O2 = ((p4-p5) % M) >> 1
        g1 = (E1 - C0 - C6) % M
        g2 = (E2 - ((C0<<6) % M) - C6) % M
        u  = ((g2 - ((g1<<2) % M)) % M) >> 2
        C2 = (u*INV3) % M
        C4 = (g1 - C2) % M
        h1 = O1
        h2 = O2 >> 1
        fh = (p1 - C0 - ((C2<<2)%M) - ((C4<<4)%M) - ((C6<<6)%M)) % M
        rd = (h2 - h1) % M
        re = (fh - ((h1<<1)%M)) % M
        u  = (((h1<<4)%M) - h2) % M
        tt = (((u<<1)%M) - re) % M
        w  = tt >> 1
        C3 = (w*INV9) % M
        v  = (rd - 3*C3) % M
        C1 = (v*INV15) % M
        C5 = (h1 - C1 - C3) % M
        for j,c in enumerate((C0,C1,C2,C3,C4,C5,C6)):
            out[i+j*k] = (out[i+j*k] + c) % M
    return out

def overlay(a, b, n):
    k = n>>2
    ea = eval7(a,k); eb = eval7(b,k)
    pe = [convmod(ea[m],eb[m],k) for m in range(7)]
    prod = interp7(pe,k)
    return [((prod[i]-prod[i+n]) % M) & MASK13 for i in range(n)]

def exact(a,b,n):
    r=[0]*(2*n)
    for i in range(n):
        for j in range(n):
            r[i+j]+=a[i]*b[j]
    return [((r[i]-r[i+n]) % 8192) for i in range(n)]

random.seed(7)
for n in (256, 512, 1024):
    for trial in range(6):
        hi = 8191 if trial<4 else 65535
        a=[random.randrange(hi+1) for _ in range(n)]
        b=[random.randrange(hi+1) for _ in range(n)]
        got=overlay(a,b,n); want=exact(a,b,n)
        bad=[i for i in range(n) if got[i]!=want[i]]
        print("n=%d trial=%d hi=%d mismatches=%d"%(n,trial,hi,len(bad)), bad[:5])
        assert not bad
print("ALL OK")
