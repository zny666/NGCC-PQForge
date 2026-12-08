# DTRU Arithmetic Overlay

[中文](ASSEMBLY.md)

Status: source-ready, uncompiled, unverified and unmeasured. No correctness or
performance qualification is claimed. All 12 parameter overrides retain their
candidate-local SM3 bridge.

`asm/butterfly16.S` contains the inherited forward Montgomery butterflies.
`asm/arithmetic.S` adds inverse radix-2, forward/inverse radix-3 and diagonal
Montgomery subproducts for nonprime families, plus Prime auxiliary-modulus
radix-2/radix-3 and cubic diagonal subproducts. Vector blocks use eight int16
or four int32 lanes; bounded single-lane tails handle odd extents without
overread. New routines are leaf functions using caller-saved registers.

Nonprime reduction narrows to signed int16 before floor Barrett reduction.
The Q=3457 shift is 26; Q=769 uses 24. Inverse flags retain the original
unreduced, sum-reduced and sum/difference-reduced stages. Literal twiddle
tables, final coupled split, Karatsuba expressions and recursive degree9
layout are retained. Diagonal subproducts are not a replacement for complete
polynomial basemul; further batching remains open.

Prime uses Q=16776961, QINV=65793, signed low32 Montgomery correction and
the literal inverse scale 5548800. The pseudo-Mersenne fold remains at
inverse len192. Scheme-modulus Q=2017 extraction and `inverse.c` remain
unchanged. No lazy-stage or ring-fold changes are introduced.

PACK_PK variants keep their original Makefile definitions and author KAT
mapping. Each override explicitly carries `auxfunc.c` and `drng.c`, because
overrides replace defaults rather than merging with them.

Deferred drivers and receipts live outside the workspace:
`/Users/bytedance/Library/Caches/pqforge-arm-optimization/dtru/`.
The parent must explicitly issue RELEASE TESTS before any driver runs.
The acceptance requirement remains >=2.5x for every API on all 12 profiles,
with a 3.5x target and full author KAT/evidence archive. None is measured yet.
