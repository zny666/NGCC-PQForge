# ZC-DMC-1280-512: HOLD

Schema 1. One exact two-column NEON ZuD round approach was implemented and validated. The direction ends at HOLD; the retained patch is review-only.

| Complete API | Reference mean / median (us) | Assembly mean / median (us) | Reduction mean / median |
|---|---:|---:|---:|
| Wall | 0.803693 / 0.788006 | 1.431483 / 1.403564 | -78.113% / -78.116% |
| CPU | 0.803689 / 0.792969 | 1.412153 / 1.406250 | -75.709% / -77.340% |

The frozen complete-API runner measured 30 samples in each of three paired batches, with alternating side order, 56 message bytes and 256 complete calls per sample. All 90 samples per side, raw wall/CPU batch elapsed times and full checksums are retained. Hash and end-to-end are the same complete API scope. The parent timing gate requires at least 1% wall mean and median reductions and positive CPU mean and median reductions.

Correctness: 4,097 complete generated KAT records and three large-message records matched exact file bytes; 3,712 parent guarded API pairs, 2,320 lane guarded API pairs, 696 independent complete hashes and 2,800 independent permutation checks passed. The original API, DRNG, byte utilities, round constants, ordering, bit padding, domain tags, capacity-only feedforward and eight-byte squeeze are preserved. The reference implementation and prior reproduction files retain their baseline hashes.

Both ordinary O2 builds passed. The reference was installed by real CMake installation, with installed module bytes equal to the ordinary builder artifact. The candidate used unchanged `tools/arm_optimization.py` and reports its actual `AArch64_Assembly` metadata. The compiler-discovered relative plain ZuD dependency closure, SDK headers, libraries, flags and runner sources are sealed.

ASAN/UBSAN passed 22,010 complete guarded calls per side, covering the full C API, utility bodies, round wrappers and harness. Assembly is uninstrumented; arithmetic state guards and a compiled-register ABI audit cover that boundary separately. DRNG parity is covered by the parent module verifier. Official vector comparison, NULL/negative/huge/short-allocation and unsupported alias probes were outside scope.

Parent review: `verify.py` verifies proof/source/library hashes and regenerates statistics from retained raw samples. `formal-full-checksums.json` binds every raw checksum to the actual full output bytes. `promotion.patch` passes `git apply --check` on the frozen installed tree but remains unpromoted. Archives and binaries stay in cache. Repository publication is reserved to the parent.
