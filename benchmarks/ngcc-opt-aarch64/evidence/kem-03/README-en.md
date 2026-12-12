# BAG-Loong (kem-03) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| BAG-Loong-128 | 1.83x | 90 |
| BAG-Loong-256 | 1.68x | 90 |
| BAG-Loong-384 | 5.55x | 15 |
| BAG-Loong-512 | 11.05x | 15 |

Building on existing PMULL fields and SM3 assembly, random 83/97-bit elements are zero-padded and loaded directly into their two-word representation. Logical vectors use byte reversal and packing instead of per-bit field access. Arbitrary offsets and boundary bits are preserved; truncated buffers, length overflow and overlapping storage retain the original partial-write/error path. Public-object XOF generation retains the worst-case allocation and attempt limit, initially generates the first g candidate plus h prefix, and extends geometrically on retries. h is always consumed immediately after the successful g candidate. Output length is absent from the hashed message, preserving prefixes, cursors and outputs.

| Parameter | Incremental mean speedup | Incremental median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| BAG-Loong-384 | 3.462× | 3.656× | 15 |
| BAG-Loong-512 | 4.478× | 4.628× | 15 |

Adopted sources: [glue/BAG-Loong-384/loong_pke.c](../../../../vendor/ngcc-opt-aarch64/kem-03/glue/BAG-Loong-384/loong_pke.c) · [glue/BAG-Loong-512/loong_pke.c](../../../../vendor/ngcc-opt-aarch64/kem-03/glue/BAG-Loong-512/loong_pke.c) · [glue/field_pmull.inc](../../../../vendor/ngcc-opt-aarch64/kem-03/glue/field_pmull.inc).

Ratios compare against the preceding adopted AArch64 implementation. Apple M4 Pro/macOS, one thread and no CPU pinning, three alternating-order batches of five samples per side, serial formal measurements and 56-byte messages. Each end-to-end sample sums the three API times. CSV units are µs; estimated cycles use 4.5 GHz.

New ASan/UBSan comparisons passed 18490 cases covering bit offsets, truncation, overflow, overlap, random-reader cursors, forced 0/1/4/100 retries and exhaustion after 1024 attempts.

Full API comparisons passed 24 cases checking output bytes, lengths, statuses, DRNG and tampered inputs. All 2 parameter-specific full KATs passed with canonical SHA-256 checked against submission manifests and raw SHA-256 recorded.


SHA-256 fingerprints bind sources, modules and raw samples. External evidence: `<cache>/pqforge-arm-optimization/bag-dove-ctl-deep/`: `confirmation/kem-03/<parameter>/receipt.json`, `optimized/kem-03/kem-03.build.json`, `baseline.json`, `api-diff.json`, `kat.json`.
