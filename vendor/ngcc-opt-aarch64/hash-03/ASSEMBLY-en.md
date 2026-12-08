# CHash AArch64 Assembly

[中文](ASSEMBLY.md)

Both `CHash_512` and `CHash_1024` replace only the candidate hash translation
unit, using the schema consumed by `tools/arm_optimization.py`. No reference,
frozen NEON, or shared files are modified.

`asm/permute.S` keeps all 384 expanded nibbles in 24 vector registers for
28 rounds. S-boxes use register `TBL`; row mixing uses vector XOR; half-row
rotations use `EXT`. Byte expansion and packing happen only at the permutation
boundary. The low halves of callee-saved v8-v15 are saved/restored.

`hash_asm.c` includes the parameter's reference file to reuse its constants,
variant construction, padding, and counter serialization. The new hash and
LDXOF paths invoke the assembly permutation. Reference helper exports remain
available, and the reference API is renamed for diagnostics.

## Reproduce

From the repository root, set `CACHE` to an external build/evidence directory:

```bash
export PYTHONDONTWRITEBYTECODE=1
CACHE=/Users/bytedance/Library/Caches/pqforge-arm-optimization/nibble-hashes
python3 tools/arm_optimization.py build --id hash-03 \
  --work "$CACHE/work/hash-03" --output "$CACHE/build" --jobs 4
python3 vendor/ngcc-opt-aarch64/hash-03/test_assembly.py \
  --baseline /Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules \
  --optimized "$CACHE/build/modules" --output "$CACHE/differential/hash-03.json"
```

The differential driver also serves the two other owned nibble-hash candidates
through their local test entry points. It covers all parameters, randomized
messages, zero/all-one patterns, partial bytes, block boundaries, input
immutability, output guards, valid empty inputs, error codes, and CHash LDXOF.

Use `tools/benchmark_arm_optimization.py` with all three build receipts, the
frozen baseline, cached `pqforge-ngcc` runner, and cached `ngcc_kat` harness.
Use a fresh output directory on every run. Full KAT is the default. Do not use
`--qualify` until other compute jobs finish and a coordinated serial run is
authorized. Short single-call timings are quantized; consult raw wall and
process CPU samples, and include multi-block message sizes.

Evidence is outside the repository under `$CACHE`: `build/`, `differential/`,
`exploratory-paired/`, and `exploratory-4096/`. Exploratory speedups do not
constitute performance qualification.
