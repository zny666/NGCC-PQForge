# Shared AArch64 SM3 Overlay

[中文](README.md)

Owned candidates: COMPASS (`kem-11`, four parameters), Rudraksh2 (`kem-34`,
three parameters), PolarKEM (`kem-29`, three parameters).

Each candidate compiles `asm/sm3.S`, which includes the actual shared assembly
in `kernel.inc` and `ring.inc`. There is no C forwarding kernel. The four-lane
kernel expands all 68 SM3 schedule words in a sixteen-vector register ring
and executes all 64 rounds with independent
32-bit lanes. Rounds are unrolled with rotating register roles. SHA3 `eor3`
reduces three-input XORs; no SM3 hardware instructions are used. The scalar
assembly kernel handles single-stream hashes, common prefixes, and singleton
batches. Both kernels preserve the AArch64 callee-saved registers they use.

`aux_helpers.inc` retains the ICCS notice and original HMAC/pseudohash logic.
Only the compressor body and pseudoXOF body were mechanically replaced.
`drng_helpers.inc` likewise retains original derivation and state updates;
its compressor and local hash-generation loop are replaced. The 55-byte DRNG
sequence is still `V, V+1, ...`, including big-endian carry and wraparound.
Unused SIMD lanes never consume randomness or update DRNG state.

XOF hashes full prefix blocks once, then batches independent big-endian
32-bit counters. It preserves all seven partial-byte input offsets, padding
boundaries, output normalization, input/output overlap, allocation sizes,
allocation failure return codes, and invalid digest-length diagnostics. It
also preserves ICCS's existing two-word length encoding expressions, rather
than changing their behavior for exceptionally large messages. Allocation
failure diagnostics retain their text, with overlay file/line locations.

Build each candidate with the generic builder, without modifying reference
sources:

```sh
python3 tools/arm_optimization.py build --id kem-11 \
  --work /Users/bytedance/Library/Caches/pqforge-arm-optimization/sm3/work11 \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/sm3/out --jobs 14
```

Repeat for `kem-34` and `kem-29`, using `work34` and `work29` respectively.
Run differential and 100-record baseline KAT
checks:

```sh
python3 -B vendor/ngcc-opt-aarch64/_shared/sm3/test_sm3.py --kat
```

The test verifies outputs, guards against output overruns, checks full DRNG
state, exercises arbitrary independent SIMD states, and crosses counter
boundaries at 255 and 65535. Generated proof and KAT files stay in the cache.
The default test cache is `sm3/out`, matching the build output above.
`test_native.c` adds ASan/UBSan coverage and optional assembly-entry counters
with `-DPQF_SM3_TRACE`. This define is absent from production builds.
`test_alloc.c` injects first/second allocation failures and checks that output
is unchanged.

Performance acceptance is owned by the parent paired runner. Correctness and
assembly execution do not constitute a 2.5x end-to-end qualification.
Use `tools/benchmark_arm_optimization.py` with the three build receipts to
collect full author KATs, alternating pairs, per-operation timings, and
whole-KEM sums. Leave `--qualify` to the coordinated quiet run.
