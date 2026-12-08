# LLH validation

[中文](README.md)

The delivered 32/64-bit scalar cores keep 24 words in GPRs and recycle six
nonlinear outputs. They preserve x19-x30, exclude x18, and use a 128-byte
frame for saved registers and loop controls. The 96/128-bit cores retain
24 vector words, use disjoint-family parity, and eliminate stack T.
SHA3 EOR3/XAR is declared in the feature manifest. Three table permutations
implement 96-bit rotations while excluding the struct padding lane.

All four parameters passed API bit-length/boundary/alignment differentials,
192 scalar primitive comparisons per parameter, 1,344 independent integer
model checks per parameter with arbitrary constants and round counts, and
nine API/core ABI probes per parameter. Every frozen KAT family passed.

Two exclusive 56-byte, 256-repetition, 30-sample × 3-batch measurements of
the final build gave LLH-256 0.806/0.811×, LLH-512 0.714/0.702×,
LLH-768 1.215/1.193× and LLH-1024 1.483/1.468× against the frozen reference.
The small parameters remain slower than the reference. Their delivered
implementations improve on the predecessor; measurements and failed or
intermediate candidates are retained in the external campaign cache.
The published comparison uses the final confirmation, normalized per hash.

Reproduce the differential/model/ABI gate from the repository root using
a successful build and the campaign's four-argument ABI probe:

```bash
BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization
python3 vendor/ngcc-opt-aarch64/hash-16/tests/validate.py \
  --build "$BASE/round2-resume/hash-16/build04" \
  --output "$BASE/round2-resume/hash-16/new-validation" \
  --abi-probe "$BASE/round2-resume/hash-09/validation02/abi.so"
python3 "$BASE/round2-resume/full-kat.py" \
  --build "$BASE/round2-resume/hash-16/build04/hash-16.build.json" \
  --output "$BASE/round2-resume/hash-16/new-full-kat"
```

The differential oracle uses immutable reference modules and the independent
scalar wrappers under `hash-batch-b/reference/hash-16`. Output paths must be
fresh. Complete builds and tests before any performance measurements.
