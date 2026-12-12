# DOVE (sign-09) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| dove_classic_128 | 0.57x | 9 |
| dove_classic_256 | 3.75x | 15 |
| dove_classic_512 | 2.64x | 15 |
| dove_pkc_skc_128 | 0.47x | 9 |
| dove_pkc_skc_256 | 1.42x | 15 |
| dove_pkc_skc_512 | 1.94x | 15 |

Building on existing matrix panels, classic Pi2 reuse and SM3 assembly, GF(256) nibble register tables use ASIMD PMULL. Nibble products and their ×16 products have bounded degree permitting one 0x1b fold; arbitrary GF(256) multiplication retains full reduction. The 256 parameters use eight rows ×32 bytes, and 512 uses four rows ×64 bytes, sharing nibble extraction. Boundary data is zero-padded before the accumulation loop to avoid copies and spills inside that loop. Classic-256 Pi3 key generation caches the Tᵗ tables across all 96 Pi3 matrices, caches Bₖ by k1, and fuses both products before storing. Table preparation drops from 192 sets to 11, using 960 KiB additional scratch space with the ordinary matrix path on allocation failure. Lookups stay in registers. Overlap, allocation failure and DOVE128 retain the existing path.

| Parameter | Incremental mean speedup | Incremental median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| dove_classic_256 | 1.634× | 1.699× | 15 |
| dove_classic_512 | 1.228× | 1.198× | 15 |
| dove_pkc_skc_256 | 1.049× | 1.051× | 15 |
| dove_pkc_skc_512 | 1.163× | 1.144× | 15 |

Adopted sources: [glue/blas_neon.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/blas_neon.h) · [glue/matrix_panel.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_panel.h) · [glue/matrix_panel_8x32.inc](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_panel_8x32.inc) · [glue/matrix_panel_4x64.inc](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_panel_4x64.inc) · [glue/keygen_classic256.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/keygen_classic256.c) · [glue/keygen_pi3.inc](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/keygen_pi3.inc).

Ratios compare against the preceding adopted AArch64 implementation. Apple M4 Pro/macOS, one thread and no CPU pinning, three alternating-order batches of five samples per side, serial formal measurements and 56-byte messages. Each end-to-end sample sums the three API times. CSV units are µs; estimated cycles use 4.5 GHz.

New ASan/UBSan and guarded-page comparisons passed 263768 cases, covering all 65,536 GF(256) products per variant, matrix boundaries, zero dimensions and overlap. Another 32 guarded fused Pi3 comparisons cover zero, all-ones, sparse and random matrices.

Full API comparisons passed 48 cases checking output bytes, lengths, statuses, DRNG and tampered inputs. All 4 parameter-specific full KATs passed with canonical SHA-256 checked against submission manifests and raw SHA-256 recorded.


SHA-256 fingerprints bind sources, modules and raw samples. External evidence: `<cache>/pqforge-arm-optimization/bag-dove-ctl-deep/`: `confirmation/sign-09/<parameter>/receipt.json`, `optimized/sign-09/sign-09.build.json`, `baseline.json`, `api-diff.json`, `kat.json`.
