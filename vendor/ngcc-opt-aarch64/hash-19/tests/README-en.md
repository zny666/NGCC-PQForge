# MoFang validation

[中文](README.md)

Register-cycle schedules remove round-body stack traffic. DBL keeps the shared
third schedule in caller-saved GPRs, with its P0 rotation semantics preserved.
DM and DBL use a 64-byte frame, eight explicit even/odd round pairs, and
SHA3 EOR3/XAR. Vector v31 stays zero for all rotations. The little-endian
absorption fast path uses memcpy; the explicit decoder remains the fallback.

All six parameters passed independent scalar primitive comparisons, full-hash
bit-length and boundary differentials, unaligned accesses, shifted overlap,
input/key immutability, surrounding guards and nine API/core ABI probes each.
Each parameter ran 768 primitive checks; fixed hashes ran 452 API checks each,
and XOF parameters ran 8,136 API checks each. Every frozen KAT family passed.

Two exclusive 56-byte, 256-repetition, 30-sample × 3-batch measurements of the
final build gave: 256 0.778/0.766×, 512 0.827/0.827×, 768 1.825/1.832×,
1024 1.778/1.770×, 256-XOF 0.845/0.843× and 768-XOF 1.528/1.522×.
The DM parameters remain slower than the frozen reference. The published
comparison uses the final confirmation, normalized per hash. Predecessor,
intermediate sources and their evidence remain in the campaign cache.

```bash
BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization
python3 vendor/ngcc-opt-aarch64/hash-19/tests/validate.py \
  --build "$BASE/round2-resume/hash-19/build02" \
  --output "$BASE/round2-resume/hash-19/new-validation" \
  --abi-probe "$BASE/round2-resume/sign-34/abi8.so"
python3 "$BASE/round2-resume/full-kat.py" \
  --build "$BASE/round2-resume/hash-19/build02/hash-19.build.json" \
  --output "$BASE/round2-resume/hash-19/new-full-kat"
```

Run from the repository root with fresh outputs. The differential oracle uses
immutable modules and scalar wrappers in `hash-batch-b/reference/hash-19`.
The ABI probe supports eight forwarded arguments, including DBL's six pointers.
Complete builds and tests before any performance measurements.
