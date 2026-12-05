# TRINE AArch64 overlay

All six parameters retain the ICCS SM3 implementation. `TRINE-256-Balanced`
and `TRINE-256-ShortSig` additionally replace `matrixmod.c` with exact NEON
arithmetic for dimension 40 over the prime field 4093.

The matrix product keeps all 40 output columns in widening accumulators and
loads each right-hand matrix row contiguously. Matrix-vector products and
the transpose variant fuse input validation with their arithmetic scan.
Linear combinations use 80-element tiles and defer output stores until all
input elements have been checked.

Canonical dot products are bounded by `40 * 4092² = 669,778,560`, which fits
in an unsigned 32-bit accumulator. Three folds using `4096 = 3 mod 4093`
and one masked subtraction produce the original residue. Speculative sums
for noncanonical inputs are discarded before the scalar fallback executes.
Matrix products and vector products retain staged output for aliases.
Overlapping linear combinations retain the reference's sequential behavior.
Other dimensions, counts and parameter sets use the scalar implementation.

Each parameter directory carries byte-identical original matrix code and
headers. Its wrapper renames four private scalar fallback functions and
retains the remaining matrix APIs. The production map adds no protocol,
serialization, rejection-loop or randomness changes.

`tests/component_test.py` builds and validates both parameter variants.
Validation compares every output element with an arbitrary-integer oracle,
including canonical boundaries, noncanonical values, generic dimensions,
zero-count combinations and overlapping outputs. `tests/page_abi.c` tests
guarded buffers and aliases through the actual typed void APIs.
`tests/abi_probe.S` checks AAPCS64 integer and SIMD callee-saved registers
and includes deliberate-clobber controls.

For an actual production module, pass its `sign-30.build.json` to
`--candidate-build-report`. The driver binds the module's exported matrix
functions and verifies the captured build sources and module hashes.
ASan/UBSan checks use a separate instrumented standalone build.

```sh
python3 vendor/ngcc-opt-aarch64/sign-30/tests/component_test.py build \
  --candidate-build-report /absolute/build/sign-30.build.json \
  --output /absolute/cache/trine-components
python3 vendor/ngcc-opt-aarch64/sign-30/tests/component_test.py validate \
  --output /absolute/cache/trine-components
python3 vendor/ngcc-opt-aarch64/sign-30/tests/component_test.py memory \
  --output /absolute/cache/trine-components
```

Run `measure` only while other compute work is idle. It records 30 samples
in each of three batches, alternates scalar/candidate order, uses identical
calibrated repeat counts and checks every output against the oracle.
Component measurements are separate from full-algorithm acceptance and
the main end-to-end performance table.

The [published component results](../../../benchmarks/ngcc-opt-aarch64/components/sign-30/)
contain all eight rows, 1,440 raw samples and validation receipts. The changed
256 parameters passed three strict KAT records each; both 128 parameters passed
ten records each. The two 512 KAT runs and new end-to-end measurements remain
pending.
