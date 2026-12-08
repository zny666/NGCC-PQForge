# QingLuan arithmetic, hash and protocol validation

[中文](README.md)

Four-row NEON dot products accelerate the syndrome matrix multiplication.
Streaming multipipe SM3 and a context-local four-counter XOF preserve the
submitted prefixes, padding and byte sequence. All translation units use
`glue/pqf_qing_hash.h` through the manifest's forced include; external tests
that instantiate these private contexts must use the matching layout.

All four parameters passed hash/XOF and arithmetic differential tests,
matrix overlap and tail checks, sampler and round-expansion comparisons,
complete submitted KATs, deterministic PK/SK/signature byte comparisons,
seed reset, signature/message rejection checks and ABI probes. XOF output
also matched the independent SM3 counter construction across counters 255,
65535 and the uint32 wrap.

Formal serial measurements used 10 samples in each of three paired batches.
End-to-end median speedups against the frozen reference were 1.5630x,
1.9513x, 2.2931x and 3.0132x for levels 128, 256, 384 and 512.

Build with `tools/arm_optimization.py build --id sign-20`. Run the differential
test for each level using module paths from the build report:

```sh
python3 vendor/ngcc-opt-aarch64/sign-20/tests/differential.py \
  --level 128 --baseline /absolute/libQingLuan-128.reference.so \
  --optimized /absolute/libQingLuan-128.optimized.so
clang -dynamiclib vendor/ngcc-opt-aarch64/hash-21/tests/abi.S \
  -o /absolute/hash-abi.dylib
python3 vendor/ngcc-opt-aarch64/sign-20/tests/boundaries.py \
  --baseline /absolute/frozen/modules --optimized /absolute/build/modules \
  --abi-probe /absolute/hash-abi.dylib --output /absolute/new/boundary-evidence
```

The boundary test checks output canaries and full signatures for all levels.
Both cache and transcript directories belong to each invocation; performance
measurement follows completion of all builds and correctness tests.
