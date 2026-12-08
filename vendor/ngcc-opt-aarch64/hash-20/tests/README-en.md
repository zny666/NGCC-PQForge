# Mozi validation

[中文](README.md)

The register-routed AdvSIMD kernel preserves all 256 state bytes. Its
S-box chains are interleaved, MDS plane rotations use operand routing,
and ShiftRow rotates complete 128-bit words with EXT/SLI/SRI.
The ISA requirement remains AdvSIMD.

`model.py` evaluates the GF(16) MDS matrix over independent 128-bit integer
planes. It does not interpret assembly or derive expected outputs from
the optimized kernel. Each module receives 13,042 checks: every round
count 0–24 and offset 0–15, random full-width constants, zero/all-one
states, and every single-bit input through the first four phases.
`validate.py` additionally runs the preserved scalar/public differential,
34 ABI checks, 50 protected-page placements, partial-bit XOF widths and
squeeze boundaries, input immutability and exact/partial output overlap.
All ten production modules passed these gates.

Example, using fresh paths outside the repository:

```bash
python3 tools/arm_optimization.py build --id hash-20 \
  --work "$CACHE/work" --output "$CACHE/build" --jobs 14
clang -dynamiclib -O2 -fPIC "$ABI_SOURCE" -o "$CACHE/abi.so"
python3 vendor/ngcc-opt-aarch64/hash-20/tests/validate.py \
  --build "$CACHE/build" --output "$CACHE/validation" --abi "$CACHE/abi.so"
python3 "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-20.build.json" \
  --output "$CACHE/full-kat"
```

The existing differential imports its immutable scalar oracle from the
`hash-batch-b/reference/hash-20` cache; the ABI source is the campaign's
eight-argument `round2-resume/abi8.S`. Full frozen KAT is an additional
release gate, covering every registered KAT family for all ten modules.
Apple native libraries and an AArch64 ELF object assembled successfully.
Separate predecessor checks preserved negative-round behavior, zero
rounds with null constants, and immutable state/constant aliasing.

Two exclusive paired runs used 30 samples × 3 batches, 56 message bytes
and 256 calls per sample, normalized to one call. The confirmation run
reports 2.508–2.833× against the frozen reference. MOZI-384-XOF-1024 was
2.489× initially and 2.508× on confirmation, so its 2.5× classification
is close to the threshold. Direct paired measurements against the
preserved published predecessor show 1.155–1.210× at 56 bytes.
At 4096 bytes, 32 calls per sample, reference ratios were 2.756–2.873×
and direct predecessor gains were 1.190–1.212×.

The single published comparison table uses the 56-byte confirmation
data. Both runs, long-message measurements, predecessor raw samples,
source/build pins, all frozen KAT and negative/null/alias receipts remain
in the external campaign cache under
`round2-resume/hash-20/static-register-r2-Lb3V33q1/released-01`.
