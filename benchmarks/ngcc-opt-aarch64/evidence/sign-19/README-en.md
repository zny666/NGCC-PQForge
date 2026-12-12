# Phoenix (sign-19) End-to-End Optimization Evidence

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Phoenix-SHAKE-128f | 0.64x | 9 |
| Phoenix-SHAKE-128s | 0.73x | 9 |
| Phoenix-SHAKE-192f | 0.80x | 9 |
| Phoenix-SHAKE-192s | 0.73x | 9 |
| Phoenix-SHAKE-256f | 0.77x | 9 |
| Phoenix-SHAKE-256s | 0.69x | 9 |
| Phoenix-SHAKE-384f | 0.69x | 9 |
| Phoenix-SHAKE-384s | 0.65x | 9 |
| Phoenix-SHAKE-512f | 0.57x | 9 |
| Phoenix-SHAKE-512s | 0.62x | 9 |
| Phoenix-SM3-128f | 0.49x | 9 |
| Phoenix-SM3-128s | 0.50x | 9 |
| Phoenix-SM3-192f | 0.53x | 9 |
| Phoenix-SM3-192s | 0.37x | 9 |
| Phoenix-SM3-256f | 0.44x | 9 |
| Phoenix-SM3-256s | 0.44x | 9 |

For the adoption evaluation reported below, the baseline is the adopted AArch64 optimization at task start, frozen and built before candidate edits; the table above instead uses the unoptimized reference. The formal scope comprises SHAKE-128/192/256/384/512 f/s and SM3-128/192/256 f/s: 16 parameters. Each must achieve at least 1.5x in both end-to-end WALL mean and median for `keygen + sign + verify`.

## Implementation

- [batch.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/batch.c) schedules independent candidate-local hashes. SHAKE uses two 64-bit SIMD lanes. Direct absorption handles one/two-node inputs for 16/24/32-byte nodes and one-node inputs for 48-byte nodes; longer inputs use a two-lane, multi-rate-block path.
- [keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S) directly loads the seed, two addresses, and inputs for short pairs, avoiding input packing and full-state writeback. RAX1 computes column deltas, XAR fuses theta/rho, and BCAX implements chi. Existing scalar entries and AAPCS64 d8-d15 preservation remain.
- SM3 uses four independent local NEON compression states, retaining big-endian state encoding, the original 32-byte address, padding, and length counters. All six measured SM3 parameters reuse the existing [sm3_drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-128f/sm3_drng.c) scalar assembly bridge. Shared kernels remain read-only.
- [gwotsx1.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/gwotsx1.c) advances groups of independent, equal-radix chains, capturing signatures before the original hash step and preserving chain order, addresses, and final public-key hashing.
- [octopus.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/octopus.c) generates four independent leaves at once and replaces per-node full authentication-entry scans with ascending per-height cursors. Signature slots, parent order, and tree addresses remain unchanged.
- [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-19/implementation.json) integrates these local files only for the formal 16. SHAKE-384s/512f/s gain batched kernels; their scalar hash/thash selection remains recipe-specific. The declared requirement is `FEAT_SHA3`.

The first generic packing screen regressed SHAKE-128f to 0.846x. Direct short pairs and round changes reached 1.327x; adding GWOTS batching reached 1.911x. Four-lane SM3 further improved the SM3 parameters. These single-sample screens guided implementation selection; formal results use only frozen-source 3x3 records.

## Measurement and Validation

Apple M4 Pro/macOS, frozen runner, 56-byte message. Each parameter has three batches of three samples per side, totaling nine pairs, with baseline/optimized execution order alternating between batches. Each process is single-threaded. Builds, targeted diffs, and measurements run sequentially through `python3 tools/quiet_command.py --cores 4 --duty 1 -- ...`; each pair explicitly binds both build reports.

A sample's end-to-end WALL time is the sum of its three operation times. Mean speedup divides the baseline mean of those sums by the optimized mean; median speedup divides their medians. Qualification concerns the combined end-to-end time, not a 1.5x requirement for each separate operation.

Before the formal rebuild, all 114 input-closure files were snapshotted, including inactive sources and referenced shared dependencies. All four new source files are active, with no unadopted new trial sources remaining. Sources and `implementation.json` remain unchanged after that rebuild.

Targeted exact diffs cover randomized scalar/two-lane Keccak states, all seven short-pair entries including in-place access, and all 16 parameters' batched PRF/two-node in-place thash, GWOTS signing/non-signing outputs and addresses, and Octopus roots/authentication paths/addresses. Paired runs validate public outputs on both sides. Validation is limited to these necessary targeted diffs and the runner's built-in output checks.

## Cache and Audit

Cache root: `<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/phoenix/`.

- `source-freeze.json`, `final-source-snapshot/`: whole-group inputs and snapshot.
- `baseline-build/sign-19.build.json`, `final-build/sign-19.build.json`: explicit builds and module SHA-256 fingerprints.
- `final-diff.json`, `final-short-diff.json`: necessary targeted exact checks.
- `final-<parameter>/receipt.json`: six raw batch records per parameter, fingerprints, mean, and median.
- [parent-confirmation.json](file://<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/phoenix/parent-confirmation.json): all 16 receipt references, recomputed results, complete source closure, and module hashes.

The audit recomputes raw records and checks the complete input set and byte hashes, both modules/builds, runner fingerprints, public outputs, batches, and sample counts.

## Restricted Configurations

The other eight configurations are SM3-384f/s, SM3-512f/s, and their four `-PQForge-Wide-v1` counterparts. They lack frozen measured baselines and retain their original recipes and existing restrictions, listed separately in the parent confirmation. This task neither builds nor measures them and makes no performance-coverage or qualification claim for them.

## Primary References

[SPHINCS+ AArch64 f1600x2](https://github.com/sphincs/sphincsplus/blob/master/shake-a64/f1600x2.s) and its [interface](https://github.com/sphincs/sphincsplus/blob/master/shake-a64/f1600x2.h) provide first-hand references for two-lane Keccak and SHA3 instruction organization. Short absorption entries and chain scheduling are implemented locally for Phoenix. SM3 encoding, domain separation, and Octopus/GWOTS semantics follow the read-only `vendor/ngcc/sign-19` submission sources and are checked directly against the frozen optimized baseline.

## Formal Results

All 16 pass the formal 3x3 measurements with nine samples per side and the raw-record/complete-closure audit. Mean speedups span 1.8590–2.6830x; medians span 1.7400–2.8192x. Every parameter exceeds both 1.5x thresholds. Each row maps to cached `final-<parameter>/receipt.json`.

| Parameter | Incremental WALL mean speedup | Incremental WALL median speedup |
| --- | ---: | ---: |
| Phoenix-SHAKE-128f | 2.2633x | 2.3056x |
| Phoenix-SHAKE-128s | 2.6076x | 2.4999x |
| Phoenix-SHAKE-192f | 2.3024x | 2.2979x |
| Phoenix-SHAKE-192s | 2.3921x | 2.3422x |
| Phoenix-SHAKE-256f | 2.6830x | 2.4121x |
| Phoenix-SHAKE-256s | 2.2936x | 2.2102x |
| Phoenix-SHAKE-384f | 2.2916x | 2.3957x |
| Phoenix-SHAKE-384s | 2.6142x | 2.7213x |
| Phoenix-SHAKE-512f | 2.5935x | 2.8192x |
| Phoenix-SHAKE-512s | 2.5439x | 2.4882x |
| Phoenix-SM3-128f | 1.8590x | 1.7400x |
| Phoenix-SM3-128s | 2.2140x | 2.1819x |
| Phoenix-SM3-192f | 2.1210x | 2.1447x |
| Phoenix-SM3-192s | 2.3461x | 2.1077x |
| Phoenix-SM3-256f | 2.1217x | 2.1326x |
| Phoenix-SM3-256s | 2.6080x | 2.1175x |
