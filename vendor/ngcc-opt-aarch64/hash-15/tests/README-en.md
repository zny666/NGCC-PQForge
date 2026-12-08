# Round-Two Validation Passed

[中文](README.md)

This directory belongs only to the current candidate. `generate.py` only generates or compares source text;
by default it writes only this candidate's `asm/permutation.S` and neither depends on nor modifies
`hash-09/tests/generate.py`. `validate.py` and `parent_validate.sh` build and execute and must be run
centrally by the parent process. The parent has completed native builds and validation:
32 Boolean truth-table checks, 5580 permutation-model calls, 11612 named hash/XOF differential checks,
formal-module API/ABI checks, and 16 complete frozen KATs all passed.
Exclusive 256rep 30×3 end-to-end results were 1.804113× / 1.846641× / 1.860372× / 1.841805×
(512 / 768 / 1024 / XOF), below the 2.5× target.

## Changes and Risks

- Retain `pqf_f1600(void *)`, 200-byte in-place state, 16 rounds, and all constants.
- Nonlinear column inputs are `a,b,c,d,e`, sharing `t=d&e` and `q=c&d`:
  `u=b^(a&(q^e))^(t&~c)`, `v=c^(b&(t^a))`,
  `w=d^(b&c)`, `x=e^q`, `y=a^t`.
- Each column drops from 16 logical instructions plus 5 `mov` instructions to 13; output registers directly
  become the next layer's logical state. pi still uses renaming only, and final stores follow the mapping.
- theta retains its formula and instruction count, placing five independent `ROR(P,k)` operations before
  five `eor3` operations; the last rotation overwrites the dead P. Only six temporary registers are still used,
  with v31 dedicated to zero.
- The low 64 bits of d8-d15 and the 64-byte stack frame retain the original save/restore scheme; no additional state memory access.
- C glue, floating point, algorithm RNG, bit padding, public API, and overlap semantics are unchanged.
- Main risks: cross-round mappings and the timing of overwriting the final P require native differential confirmation;
  the new logical-instruction mix and batched rotations may be limited by target CPU throughput, physical registers, and scheduling.
  Removing 640 source instructions is neither end-to-end performance evidence nor proof of reaching 2.5×/3.5×.

## Static Reproduction

Run from the repository root, setting `ID` to `hash-14` or `hash-15`:

```bash
ID=hash-14
python3 vendor/ngcc-opt-aarch64/$ID/tests/generate.py --check
python3 vendor/ngcc-opt-aarch64/$ID/tests/generate.py --serial-theta \
  --output "$BASE/candidates/boolean-rename-serial-theta.S"
```

`--serial-theta` is a control candidate that changes only theta ordering; no failure or performance verdict exists yet.
Do not overwrite this round's assembly with the old hash-09 generator.

## Parent-Process Validation

The original overlays are in `$BASE/original/hash-14` and `$BASE/original/hash-15`.
First pause other builds/tests/timing, confirm FEAT_SHA3, and coordinate a test window.

```bash
export BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/laurus-litchi
ID=hash-14
python3 vendor/ngcc-opt-aarch64/$ID/tests/validate.py \
  --allow-build-and-run --frozen "$BASE/original/$ID" \
  --work-dir "$BASE/parent-differential-$ID"
```

Run separately for both candidates. Low-level tests compare real native assembly against an independent,
expanded scalar reference ANF model, without importing generator expressions. Coverage includes 32 Boolean
truth-table checks, zero/all-one/alternating values, 1600 walking-bit cases, and 256 deterministic digest-fill values,
with three consecutive permutations per case and before/after state canaries.
The native `abi.S` probe checks d8-d15 preservation and permutation results.
High-level comparisons against the frozen overlays check every output byte and out-of-buffer byte for eight parameters:
0..64 bit, absorption/final-block boundaries and ±1/7/8/63/64 bit, 8192/32768 bit inputs,
non-byte-aligned XOF output, multiple squeezes, and disjoint, fully overlapping, and one-byte-offset overlaps in both directions.
Lengths use the implementation's bit semantics; do not change them based on byte descriptions in individual original comments.
This differential coverage cannot replace full official KAT.

A complete parent entry point is ready. `BASELINE`, `RUNNER`, and `HARNESS` must point to the parent-held,
verified same-platform reference-module package, native timer, and KAT harness; `RUN` must be a new external directory:

```bash
export BASELINE=/absolute/path/to/reference-modules
export RUNNER=/absolute/path/to/native-benchmark-runner
export HARNESS=/absolute/path/to/ngcc_kat
export RUN="$BASE/parent-validation"
bash vendor/ngcc-opt-aarch64/hash-14/tests/parent_validate.sh --allow-build-kat-timing
```

This entry point serially completes native differential checks for both candidates, unified-tool builds,
full KAT for eight parameters, and formal
`--hash-repetitions 256 --samples 30 --batches 3 --workers 1 --qualify`.
The default real end-to-end message is 56 bytes; adopt it when consistent with the parent's formal measurement convention.
Use separate evidence directories for other message lengths.
If the unified qualification filter skips any parameter, the coverage check fails, so all eight cannot be declared passed.
The parent must supply independent full KAT for skipped parameters and determine timing eligibility under the existing restriction policy.

Hand off only parameters passing full KAT/differential checks with real end-to-end speedup >1 for parent archival,
recording whether the 2.5×/3.5× targets were reached. Old coarse short-hash data cannot replace this round's measurements.
Control candidates, logs, source snapshots, and raw samples remain in cache; formal data updates the main comparison table.
The independent probe in `validate.py` compiles with O3, while unified E2E builds retain repository O2;
the probe establishes correctness only, and its throughput must not be used to infer formal gains.
