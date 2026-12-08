# CHIME validation

[中文](README.md)

This kernel adopts the preserved fused20 candidate: register routing,
XAR/EOR3 and BCAX replace the generic AdvSIMD round sequence.
The manifest declares AdvSIMD and FEAT_SHA3. The wrappers and public
API behavior are preserved, including the ignored digest selector.
Every defined partial-round exit writes the full 192-byte state.
Nonpositive rounds return before accessing state.

`model.py` is an independent integer row/word transcription of the frozen
C permutation, including its 32-bit shuffles and alternating branch
rotation. `validate.py` checks zero/all-one states, 32 seeded random
states and all 1536 single-bit states over all 0–20 rounds at all 16
alignments. Each production module passed 527,520 full-state comparisons,
774 ABI probes and 96 exact protected-page placements.
The defined round range ends at 20; the frozen C reads beyond its round
constant table for larger counts.

Example with fresh paths outside the repository:

```bash
python3 tools/arm_optimization.py build --id hash-26 \
  --work "$CACHE/work" --output "$CACHE/build" --jobs 14
clang -dynamiclib -O2 -fPIC "$ABI_SOURCE" -o "$CACHE/abi.so"
python3 vendor/ngcc-opt-aarch64/hash-26/tests/validate.py \
  --build "$CACHE/build" --abi "$CACHE/abi.so" --output "$CACHE/validation"
python3 vendor/ngcc-opt-aarch64/hash-26/test_assembly.py --released \
  --baseline "$BASELINE" --optimized "$CACHE/build/modules" \
  --abi-library "$CACHE/abi.so" --output "$CACHE/differential"
python3 "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-26.build.json" \
  --output "$CACHE/full-kat"
```

The ABI source is the campaign's four-argument `abi-reused.S`.
Full frozen KAT is an additional release gate, covering every family
for both parameters. The parent also passed a three-way native model
comparison against independently linked frozen C and the preserved
published predecessor: each parameter had 1,602,552 state/API/overlap
checks, with partial-bit padding, capacity feedforward, direct public
entries, ignored selectors and null-message behavior. Protected-page
checks ran in isolated child processes, including read-only message
pages and unaligned slack canaries.

Historical exploratory measurements are preserved as prior evidence.
The adopted source was freshly built and verified before new paired
timing. Source manifests, native original libraries, predecessor pins,
all oracle/KAT/page receipts and raw samples remain in the external
campaign cache under `round2-resume/hash-26`.

Two exclusive paired runs used 30 samples × 3 batches, 56 message bytes
and 512 calls per sample, normalized to a single call. CHIME-512 measured
2.280/2.281× and CHIME-1024 measured 2.242/2.230× against the frozen
reference. Direct paired predecessor gains were 1.270/1.295×.
At 4096 bytes with 32 calls per sample, reference ratios were
2.232/2.242× and predecessor gains were 1.316/1.306×.
Both short-message ratios remain below the 2.5× target.
The single published table uses the short-message confirmation data.
