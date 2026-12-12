# Scloud+ (kem-35) Optimization Notes

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Scloudplus-128-AES-packed10 | 17.01x | 90 |
| Scloudplus-128-SHAKE-packed10 | 2.24x | 90 |
| Scloudplus-128-SM3-packed10 | 2.62x | 90 |
| Scloudplus-192-AES-packed10 | 14.09x | 90 |
| Scloudplus-192-SHAKE-packed10 | 2.18x | 90 |
| Scloudplus-192-SM3-packed10 | 2.71x | 90 |
| Scloudplus-256-AES-packed10 | 15.76x | 90 |
| Scloudplus-256-SHAKE-packed10 | 2.30x | 90 |
| Scloudplus-256-SM3-packed10 | 2.73x | 90 |
| Scloudplus-384-AES-packed10 | 15.26x | 90 |
| Scloudplus-384-SHAKE-packed10 | 2.26x | 90 |
| Scloudplus-384-SM3-packed10 | 2.73x | 90 |
| Scloudplus-512-AES-packed10 | 15.87x | 90 |
| Scloudplus-512-SHAKE-packed10 | 2.38x | 90 |
| Scloudplus-512-SM3-packed10 | 3.00x | 90 |

This directory documents the currently adopted AArch64 implementation. Parameter sets and source integration are defined in [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-35/implementation.json); single-threaded performance was measured on Apple M4 Pro/macOS.

## Optimization Method

Matrix multiplication uses NEON 4×8 blocking and SME 16×16 outer products, reusing loads after transposing paired inputs. SHAKE absorption and squeezing are fused, and AES interleaves eight blocks while keeping round keys resident. Serialization uses NEON, and AES parameter sets initialize only the required row tails.

Auxiliary hashing and random number generation use the AArch64 SM3 compression kernel. The shared kernel provides scalar compression and four independent NEON compression lanes, using SHA3 Boolean instructions to combine applicable XORs. Each parameter set retains its original wrappers for input organization, domain separation, and output.

Assembly entry points: [asm/matrix.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/matrix.S), [asm/aes.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/aes.S), [asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak.S), [asm/sm3x4.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/sm3x4.S), [asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/sm3.S), [asm/keccak_sme.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak_sme.S), [asm/sm3_sme.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/sm3_sme.S), [asm/matrix_sme.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/matrix_sme.S).

ISA requirements declared by the configuration: `AdvSIMD`, `FEAT_AES`, `FEAT_SHA3`, `FEAT_SME`, `FEAT_SME2`, `SME_I16I32`.

## Parameter Sets and Integrated Sources

Each per-parameter overlay selects its corresponding recipe directly. The table lists the files actually replaced or added, grouping parameter sets that use the same files. Include paths and compiler definitions are specified in the configuration.

| Parameter Set | Integrated Sources |
| --- | --- |
| Scloudplus-128-AES-packed10<br>Scloudplus-512-AES-packed10 | [aes_asm_support.c](../../../../vendor/ngcc-opt-aarch64/kem-35/aes_asm_support.c)<br>[hash_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_asm.c)<br>[hash_sme.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_sme.c)<br>[matrix_rowpad_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_rowpad_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c) |
| Scloudplus-128-SHAKE-packed10<br>Scloudplus-192-SHAKE-packed10<br>Scloudplus-256-SHAKE-packed10<br>Scloudplus-384-SHAKE-packed10<br>Scloudplus-512-SHAKE-packed10 | [asm/keccak_fused.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak_fused.S)<br>[hash_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_fused.c)<br>[hash_sme.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_sme.c)<br>[matrix_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c) |
| Scloudplus-128-SM3-packed10<br>Scloudplus-192-SM3-packed10<br>Scloudplus-256-SM3-packed10<br>Scloudplus-384-SM3-packed10<br>Scloudplus-512-SM3-packed10 | [matrix_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c)<br>[sm3_asm_support.c](../../../../vendor/ngcc-opt-aarch64/kem-35/sm3_asm_support.c)<br>[sm3_xof_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/sm3_xof_asm.c) |
| Scloudplus-192-AES-packed10<br>Scloudplus-256-AES-packed10<br>Scloudplus-384-AES-packed10 | [aes_asm_support.c](../../../../vendor/ngcc-opt-aarch64/kem-35/aes_asm_support.c)<br>[asm/keccak_fused.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak_fused.S)<br>[hash_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_fused.c)<br>[hash_sme.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_sme.c)<br>[matrix_rowpad_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_rowpad_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c) |

## Performance Data

The [final performance table](../../comparison.csv) and [final CSV](../../comparison.csv) record per-operation timings and sample counts for the currently adopted implementation. CSV timings are in µs and the display table uses ms; cycle counts are estimates based on an assumed 4.5 GHz frequency.

## Adoption Results and Validation Scope

The tables show paired changes for matching parameter sets during adoption evaluation; positive values indicate shorter runtimes and negative values indicate regressions. Absolute timings for the currently adopted implementation are recorded in the final CSV. Component gains and end-to-end changes are reported separately.

| Parameter Set | Samples per Side | End-to-End Mean Reduction | End-to-End Median Reduction | Adoption Basis |
| --- | ---: | ---: | ---: | --- |
| Scloudplus-256-AES-packed10 | 90 | 2.978% | 4.909% | Paired Measurements |
| Scloudplus-384-AES-packed10 | 90 | 3.045% | 3.151% | Paired Measurements |
| Scloudplus-512-AES-packed10 | 90 | 6.040% | 6.024% | Paired Measurements |

Adoption records for AES row-tail initialization cover 256/384/512 with 90 samples per parameter set; 128/192 had already been integrated. Standalone builds, the full author-provided KAT, API checks and replay of the 165-byte RNG state, boundary checks, ABI checks, compilation dependencies, and actual main-tree validation passed.

Full samples, source digests, module digests, and validation materials are stored outside the workspace:

- `<cache>/pqforge-arm-optimization/round2-resume/focus-scloud-rowpad-large-gates-r239`
- `<cache>/pqforge-arm-optimization/round2-resume/focus-scloud-rowpad-large-confirm-r238`

This directory publishes only the README files; raw samples and machine-readable run records are stored in a cache outside the workspace.
