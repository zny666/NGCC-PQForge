# Dragon Round-Two Source Handoff

[中文](README.md)

The current source has completed builds for all six parameters, differential tests, ABI checks, full KAT,
and two formal serial performance measurements.

## Changes

- `asm/permutation.S` retains all 16 rounds and the original ARX instruction order, inlined into leaf functions using macros.
- `pqf_dragon_blocks` completes multi-block absorption and capacity-region feed-forward in one call;
  25 state words remain in GPRs, with the capacity snapshot stored in `d0-d7/d16-d24`.
- `pqf_dragon_squeeze` directly outputs multiple complete squeeze blocks while retaining registers across blocks;
  permutation and feed-forward occur only between two output blocks.
- Shared `glue/dragon_mode.h` retains the official IVs, capacities, rates, and output-length semantics for all six parameters.
  Tail input is assembled directly into words with `pd10*` added; XOF output is written directly by word/byte,
  with invalid bits in the last byte cleared.
- A single complete squeeze block uses direct C output to avoid extra assembly state loads and stores.

## Correctness Validation

`verify.py` retains the original 512 permutation and public-API differential cases and adds:

- Independent differential tests of fused absorption, empty-message feed-forward, and fused squeezing for three capacities;
  these include 0/1/2/3/17 blocks, unaligned addresses, output canaries, and final-state checks.
- XOF negative lengths, zero length, 0 to 65 bit, word/block boundaries, and multiple blocks plus tail bits;
  input rate boundaries and overlapping buffers.

All six parameters passed 653 low-level tests and 3096 public-API differential tests each; the three XOF parameters
also passed 2656 variable-output-length tests each. Full KAT and ABI preservation checks all passed.

## Commands

The following commands reproduce the build and differential validation.
Working directory: `/Users/bytedance/dev/PQForge`.

```bash
python3 tools/arm_optimization.py build --id hash-07 \
  --work /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/build-work \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/build \
  --jobs 5

python3 vendor/ngcc-opt-aarch64/hash-07/tests/verify.py \
  --build-report /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/build/hash-07.build.json \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/differential
```

`--baseline-root` can specify the parent agent's frozen reference-module root, which should contain
`hash-07/lib/libDragon-*.so`; the default retains the original test script's frozen reference directory.
`--output` must name a differential directory that does not yet exist; use a new directory for each rerun.

## Archive

`/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/`:
`original/` contains the unchanged original; `candidate-01/` contains the intermediate internal-round-call version;
`candidate-02/` contains the current inlined version; `HANDOFF.md` includes static cost analysis and rollback instructions.

Both formal serial measurements used 256 repetitions per sample, 30 samples × 3 batches, normalized to one call.
Fixed-digest speedups were approximately 1.19–1.25 times the frozen reference; XOF speedups were approximately 10.19–12.25 times.
