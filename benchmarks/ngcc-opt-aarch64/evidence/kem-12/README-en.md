# CTL (kem-12) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| CTL-257-512 | 1.13x | 90 |
| CTL-3329-2048 | 0.59x | 15 |
| CTL-769-1024 | 1.07x | 90 |

Building on exact norm reuse, symmetric squares and fused row updates, integer negacyclic convolution at n≥32 uses signed balanced Kronecker packing. Radix width follows the maximum input bit lengths, ceil(log2 n) and guard bits so every convolution coefficient has magnitude below half a radix. One GMP integer multiplication is decoded into balanced digits and folded modulo x^n+1; squaring reuses one packed input. Small-coefficient Babai row updates also use exact packed convolution followed by scaling and subtraction. Small dimensions, overlap and allocation failure retain existing paths. Floating-point order and stopping conditions remain unchanged.

| Parameter | Incremental mean speedup | Incremental median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| CTL-3329-2048 | 1.448× | 1.420× | 15 |

Adopted sources: [glue/CTL-3329-2048/ntru_solver_macos.cpp](../../../../vendor/ngcc-opt-aarch64/kem-12/glue/CTL-3329-2048/ntru_solver_macos.cpp).

Ratios compare against the preceding adopted AArch64 implementation. Apple M4 Pro/macOS, one thread and no CPU pinning, three alternating-order batches of five samples per side, serial formal measurements and 56-byte messages. Each end-to-end sample sums the three API times. CSV units are µs; estimated cycles use 4.5 GHz.

New ASan/UBSan comparisons passed 1040 cases checking products, squares, signed-extreme row updates, exact norms, outputs, rounds and stall counts. Extra dimensions 31/32/33/63/64/65/127/128/257/512 cover thresholds and non-powers of two, including integers exceeding 1,000 bits.

Full API comparisons passed 12 cases checking output bytes, lengths, statuses, DRNG and tampered inputs. All 1 parameter-specific full KATs passed with canonical SHA-256 checked against submission manifests and raw SHA-256 recorded.


SHA-256 fingerprints bind sources, modules and raw samples. External evidence: `<cache>/pqforge-arm-optimization/bag-dove-ctl-deep/`: `confirmation/kem-12/<parameter>/receipt.json`, `optimized/kem-12/kem-12.build.json`, `baseline.json`, `api-diff.json`, `kat.json`.
