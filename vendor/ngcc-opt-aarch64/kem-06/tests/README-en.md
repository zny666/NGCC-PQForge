# BRA field and protocol validation

[中文](README.md)

The PMULL kernels replace field multiplication and squaring for degrees 67,
83 and 127. Reduction, inverse iteration order, samplers and protocol encodings
retain the submitted behavior. Raw products occupy three words for degrees
67/83 and four words for degree 127. The three-word kernels write within that
declared range.

All three parameters passed the independent field model, deterministic
PK/SK/CT/SS byte comparisons, seed reset, damaged and short ciphertext checks,
output guards and complete submitted KATs.

Formal serial measurements used 10 samples in each of three paired batches.
End-to-end median speedups against the frozen reference were 12.4398x,
15.8583x and 23.6866x for BRA-128, BRA-256 and BRA-512.

Build with `tools/arm_optimization.py build --id kem-06`. Use the module paths
from its build report:

```sh
python3 vendor/ngcc-opt-aarch64/kem-06/tests/field_differential.py \
  /absolute/libBRA-128.so --field 67
python3 vendor/ngcc-opt-aarch64/kem-06/tests/field_differential.py \
  /absolute/libBRA-256.so --field 83
python3 vendor/ngcc-opt-aarch64/kem-06/tests/field_differential.py \
  /absolute/libBRA-512.so --field 127
python3 vendor/ngcc-opt-aarch64/kem-06/tests/protocol.py \
  --baseline /absolute/frozen/modules --optimized /absolute/build/modules \
  --output /absolute/new/protocol-evidence
```

The field model includes noncanonical high bits and the reference inverse's
distinct output/input alias behavior. Protocol comparison runs each module in
an isolated subprocess and saves the complete byte transcripts.
