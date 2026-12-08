# Neulaser Validation

[中文](README.md)

The production implementation selects unrolled empty rounds, inlined updates, and bounded reduction paths by digest length.
The batch entry clears the high 32 bits of unsigned count; the assembly requires AdvSIMD and FEAT_SHA3.

All three parameters passed the independent integer model, every S-box value, full uint64 reduction,
state updates, 192-round recurrence, partial-bit padding, public API, input/output overlap, read-only inputs,
protected pages, and preservation checks for x18, x19–x29, d8–d15, and SP.
All four frozen KAT families passed.

Tests load already built modules; the ABI probe is built independently:

```sh
clang -arch arm64 -dynamiclib tests/abi-static.S -o /tmp/neulaser-abi.dylib
python3 tests/static_contract.py --released \
  --modules /absolute/path/to/modules \
  --reference /absolute/path/to/reference/modules \
  --abi-library /tmp/neulaser-abi.dylib \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-21/new-validation.json
```

Standard test settings are 56 B, 256 repetitions per sample, 30 samples, and 3 alternating batches.
The two runs' end-to-end ratios against the frozen reference are:

| Digest | Formal Measurement | Independent Confirmation |
| --- | ---: | ---: |
| 512 | 1.9654× | 1.9425× |
| 768 | 2.1634× | 2.1317× |
| 1024 | 2.0637× | 2.0876× |

The confirmation run achieved 1.2442×, 1.4306×, and 1.6619× against the published ARM predecessor.
The 4096 B / 32-repetition measurement achieved 1.3208×, 1.4660×, and 1.6803× against the predecessor.
All three parameters have real gains but remain below the 2.5× target. The final comparison table uses the independent confirmation run.
