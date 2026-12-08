# MEGASCON validation

[中文](README.md)

The SHA3 kernel has a table-only constant path for 1–16 rounds and retains
the SplitMix64 path above 16. Bulk absorption keeps all 256 state bytes in
registers across ordinary sponge/XOF blocks at rates 128 and 160, with
15 rounds per block. Odd-round blocks alternate banks. F-sponge retains
its capacity feedforward and uses exact-width XOR loads.

MIX combines rotated XOR pairs with XAR:
`R_d(u) XOR R_b(v) = R_d(u XOR R_(b-d)(v))`.
This reduces each two-vector row from 14 to 12 instructions without
changing the rotation constants or the full-state permutation.
The required features remain AdvSIMD and FEAT_SHA3.

`model.py` expresses the original 64-bit row permutation independently
of assembly. `bulk.py` compares all three full-state entry points over
0/1/2/3/14/15/16/17/18/31/32/63/64/65 rounds and all 16 alignments.
It separately models bulk absorption at both rates and counts
0/1/2/3/4/5/8/17, including bank parity transitions.
Each of the ten production modules passed 704 mathematical comparisons,
705 ABI probes and 116 protected-page placements. Zero-block null-pointer
calls return without accessing state or source.

Example with fresh output paths outside the repository:

```bash
python3 tools/arm_optimization.py build --id hash-18 \
  --work "$CACHE/work" --output "$CACHE/build" --jobs 14
clang -dynamiclib -O2 -fPIC "$ABI_SOURCE" -o "$CACHE/abi.so"
python3 vendor/ngcc-opt-aarch64/hash-18/tests/bulk.py \
  --build "$CACHE/build" --abi "$CACHE/abi.so" --output "$CACHE/bulk"
python3 vendor/ngcc-opt-aarch64/hash-18/test_assembly.py \
  --baseline "$BASELINE" --optimized "$CACHE/build/modules" \
  --output "$CACHE/differential.json"
python3 "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-18.build.json" \
  --output "$CACHE/full-kat"
```

The ABI source is the campaign's eight-argument `round2-resume/abi8.S`.
The retained public driver checks partial-bit padding, XOF output and
aliasing against immutable reference modules. The parent additionally
passed an independent hash/padding/feedforward/XOF oracle, invalid and
fractional output sizes, negative/zero XOF output, exact/partial overlap,
source immutability, read/write page boundaries for the public API, and
every frozen KAT family for all ten parameters.

Both candidates and their source/build/test/raw timing evidence remain
in the external campaign cache at `round2-resume/hash-18`. The first
candidate's source is preserved under `candidate01/source`; the fused
MIX candidate uses `build-parent-02`.

Two exclusive paired 56-byte runs used 30 samples × 3 batches and
256 calls per sample, normalized to a single call. Reference ratios
were 3.749–4.130× initially and 3.835–4.095× on confirmation.
Direct paired predecessor gains were 1.073–1.112×.
At 4096 bytes with 32 calls per sample, reference ratios were
4.132–4.396× and predecessor gains were 1.099–1.138×.
The single published table uses the short-message confirmation data.
The earlier table/absorption-only candidate showed small short-message
gains and was retained as evidence rather than used for publication.
