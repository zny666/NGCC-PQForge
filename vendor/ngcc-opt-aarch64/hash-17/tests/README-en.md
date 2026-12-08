# M-Cube validation

[中文](README.md)

The assembly preserves the complete 1536-bit state in two alternating register
banks. Register arguments encode row and half swaps; independent nonlinear rows
share an interleaved schedule. REV16 handles eight-bit halfword rotations and
SHA3 EOR3 combines three-input XORs. The left and right column mappings retain
their distinct output equations. Public squeezing omits the transform after
the last digest chunk because the private state is then discarded.

All three parameters passed public hash bit-length/boundary/alignment
differentials, 384 nine-round primitive comparisons each, 120 API width and
overlap checks each, and all frozen KAT families. Each module and the separately
compiled pure NEON primitive passed 3,072 independent full-state comparisons,
24 register-preservation probes and 48 guard-page boundary checks. The oracle
covers both directions, round counts -1 through 32, and all sixteen offsets.
It retains the reference inverse's `AddConstant(i+9)` contract; a generic
forward/inverse identity is not used as a correctness oracle.

Two exclusive measurements of 56-byte messages with 256 hash repetitions,
30 samples and three alternating batches gave 6.728/6.613×, 5.108/4.961× and
4.451/4.560× against the frozen reference for 512/768/1024 bits. The comparison
table uses the second measurement, normalized per hash. A separate 4096-byte
measurement with 32 repetitions and the same sample/batch counts gave
3.632/3.590/3.545×. Direct paired measurements against the preserved predecessor
gave 2.504/1.786/1.614× for 56 bytes and 1.352/1.328/1.241× for 4096 bytes.
These measurements apply to the tested SHA3-capable Apple arm64 host.

The standard manifest requires SHA3. `PQF_MCUBE_FORCE_NEON` selects the source
fallback, which was compiled with `-march=armv8-a` and validated independently.
The fallback validation covers the primitive; it does not claim that the
standard complete hash build runs on a processor without SHA3.

Reproduce from the repository root with fresh output paths:

```bash
BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization
CASE="$BASE/round2-resume/hash-17"
clang -O2 -fPIC -march=armv8-a -DPQF_MCUBE_FORCE_NEON -dynamiclib \
  vendor/ngcc-opt-aarch64/hash-17/asm/mastercube.S \
  -o "$CASE/new-core-neon.dylib"
python3 -B vendor/ngcc-opt-aarch64/hash-17/tests/validate.py \
  --build "$CASE/build-sha3-r2" --output "$CASE/new-validation" \
  --abi-probe "$BASE/round2-resume/sign-34/abi8.so" \
  --neon "$CASE/new-core-neon.dylib"
python3 -B "$BASE/round2-resume/full-kat.py" \
  --build "$CASE/build-sha3-r2/hash-17.build.json" \
  --output "$CASE/new-full-kat"
```

The differential gate uses frozen reference modules and scalar wrappers in the
external campaign cache. The extended round oracle includes the unmodified
repository reference implementation and records its source hash. Complete all
builds and tests before exclusive performance measurements. Failed builds,
the initial column-mapping mismatch, and all intermediate evidence are retained
in the external cache.
