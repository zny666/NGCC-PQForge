# Duet validation

[中文](README.md)

The 960-bit and 1920-bit permutations keep state in registers across rounds.
The 1920-bit linear layer folds paired cyclic XOR terms through lane swaps.
EOR3 combines Boolean terms; XAR fuses the 64-bit linear rotations. With
`R_k` denoting a left rotation, the latter computes
`R_i(X ^ R_21(X ^ R_22(X)))`, equal to
`R_i(X) ^ R_(i+21)(X) ^ R_(i+43)(X)`.
The manifest requires AdvSIMD and FEAT_SHA3.

Both entry points accept caller-supplied constants and unsigned round counts.
Zero rounds return before any memory access. Constants overlapping state select
per-round writeback, preserving the next round's observation of updated memory.
Normal calls store state only after the last round. The 64-byte frame preserves
d8–d15; x18 and callee-saved GPRs remain untouched. Loads and stores cover
exactly 120 or 240 state bytes.

`oracle.py` independently constructs the five-bit Boolean truth table from
monomials, substitutes each bit, and applies cyclic XOR taps and integer
rotations. It checks all normal round counts, extra counts through 37,
all 16 state and constant alignments, every normal round split, byte overlaps,
zero-round inaccessible pointers, immutable constants and protected pages.
Public API comparisons cover partial input/output bits, rate boundaries,
multi-block messages, arbitrary output lengths and input/output overlaps
against the frozen reference modules.

`public_pages.py` checks the complete public entry point with the reusable
four-argument ABI probe, read-only inputs, output canaries and protected
boundaries. Full frozen KAT covers all four vector families for each of the
three registered parameters.

Example from the repository root, using fresh cache paths:

```bash
python3 -B tools/arm_optimization.py build --id hash-08 --jobs 14 \
  --work "$CACHE/work" --output "$CACHE/build"
clang -O2 -fPIC -march=armv8.4-a+crypto+sha3 -dynamiclib \
  vendor/ngcc-opt-aarch64/hash-08/asm/duet.S \
  vendor/ngcc-opt-aarch64/hash-08/tests/abi.S -o "$CACHE/kernel-abi.dylib"
python3 -B vendor/ngcc-opt-aarch64/hash-08/tests/oracle.py --release-tests \
  --kernel-library "$CACHE/kernel-abi.dylib" --baseline "$BASELINE" \
  --optimized "$CACHE/build/modules" --output "$CACHE/oracle.json"
clang -O2 -fPIC -dynamiclib \
  vendor/ngcc-opt-aarch64/hash-09/tests/abi.S -o "$CACHE/public-abi.dylib"
python3 -B vendor/ngcc-opt-aarch64/hash-08/tests/public_pages.py \
  --modules "$CACHE/build/modules" --abi "$CACHE/public-abi.dylib" \
  --output "$CACHE/public-pages.json"
python3 -B "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-08.build.json" \
  --output "$CACHE/full-kat"
```

The native release passed 10,240 independent primitive comparisons,
7,040 constant/state overlap cases, 71,424 split-round cases,
17,280 primitive ABI probes, 1,024 primitive protected-page placements,
84,480 public API comparisons and 2,880 public ABI/page checks per parameter.
All twelve frozen KAT families passed. Source hashes, build receipts,
disassembly, preserved predecessor modules and raw timing samples reside
in the external campaign cache under `round2-resume/hash-08`.

Two exclusive paired measurements used 56 message bytes, 256 calls per sample
and 30 samples × 3 alternating batches, normalized to one call.
Duet-512 measured 1.765/1.736× against the frozen reference; Duet-768 measured
3.628/3.651×; Duet-1024 measured 3.636/3.646×.
The larger parameters exceeded 3.5× in both measurements; Duet-512 remains
below 2.5×. Direct paired gains over the preserved published predecessor were
1.491/1.786/1.800×.
At 4096 message bytes and 32 calls per sample, reference ratios were
1.764/3.897/3.894×, with predecessor gains of 1.527/1.826/1.834×.
The single published comparison table uses the short-message confirmation.
