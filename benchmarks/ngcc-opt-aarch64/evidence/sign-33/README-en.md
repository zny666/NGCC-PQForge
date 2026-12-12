# VDOO (sign-33) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv) · [Source configuration](../../../../vendor/ngcc-opt-aarch64/sign-33/implementation.json)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| vdoo_128 | 3.13x | 5 |
| vdoo_256 | 19.95x | 15 |
| vdoo_512 | 38.42x | 15 |

Key generation for vdoo_256 and vdoo_512 uses 256-coefficient tiles and reuses finite-field lookup tables. A four-output assembly reduction uses 32-byte tiles, sharing each source load and nibble extraction across four outputs; EOR3 combines lookup products with accumulators. Triangular and rectangular matrix operations, transposed matrix multiplication and the S transform use this kernel. Remaining outputs and byte tails use the single-output kernel. Generating S/T and their inverses replaces four scalar triangular inverse/product routines with contiguous row-vector updates using the existing tower-field lookup assembly; results are stored once in column-major order. Bytewise RNG call order is retained. GF(16) retains its existing generator.

| Parameter | Incremental mean speedup | Incremental median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| vdoo_256 | 1.606× | 1.555× | 15 |
| vdoo_512 | 1.431× | 1.392× | 15 |

Ratios compare against the frozen AArch64 implementation adopted at task start. Measurements alternate baseline/optimized order by batch, with 56-byte messages and one API thread on Apple M4 Pro/macOS. Each end-to-end sample sums the three API operation times. CSV times use µs; estimated cycles assume 4.5 GHz.

Native kernel comparisons passed 1536 boundary and random cases. Full API comparisons passed 24 cases, checking all output bytes, lengths, return values, RNG states and mutated ciphertexts/signatures. Both parameter-specific full KATs passed.

External cache: `<cache>/pqforge-arm-optimization/hep-vdoo-bike-deeper/`. Evidence: `confirmation/sign-33/<parameter>/receipt.json`, `optimized/sign-33/sign-33.build.json`, `oracle.json`, `api-diff.json`, `kat.json`. Raw samples, module binaries, source snapshots and build options remain outside the repository. Only adopted sources, final CSVs and bilingual notes are published.

The S transform caches tables directly in the four-output kernel's interleaved order and reuses them across tiles, reducing per-tile table repacking.

The four-output assembly passed 66 guarded-page cases with source, output and table ends adjacent to inaccessible pages; see `guard-vdoo.json` in the cache.

The four triangular kernels passed 112 ASan/UBSan comparisons against scalar references, covering 1/15/16/17/31/32/33/63/64/65, actual matrix dimensions and zero diagonals. See `validate-triangular.json`.


## Additional kernel optimization

The four-output reduction adds 64-byte panels with 16 vector accumulators. One 128-byte set of multiplication tables serves 64 source bytes; remaining 32-byte panels retain the existing path. Assembly saves and restores ABI-preserved d8–d15. vdoo_256 improves by about 1% in the mean, with smaller median and CPU gains; its change is close to measurement noise. vdoo_512 shows a clearer gain.

| Parameter | Mean time reduction | Median time reduction | CPU mean reduction | Samples per side |
| --- | ---: | ---: | ---: | ---: |
| vdoo_256 | 1.05% | 0.55% | 0.69% | 15 |
| vdoo_512 | 18.81% | 18.59% | 18.80% | 15 |

Additional gains compare against the adopted AArch64 implementation frozen for this round. Full API measurements alternate order for each pair within the same process: 15 samples per side, 56-byte messages, one API thread, up to four concurrent single-thread measurement jobs, no hard CPU affinity. End-to-end sums the three API times in each sample. Deterministic full-output checksums match in every pair; raw Wall and CPU samples are retained. Corresponding final CSV rows are replaced directly and Overview is regenerated. Ratios use the paired baseline from this round.

Each parameter passes 544 random, boundary and canary comparisons plus ABI checks, and 48 protected-page cases with source, output and lookup-table ends adjacent to inaccessible pages. Both complete parameter KATs pass.

External cache: `<cache>/pqforge-arm-optimization/qctm-vdoo-hep-next`. Raw pairs: `pairs/vdoo-final/<parameter>/receipt.json` and both sample JSON files alongside it. Source and module digests: `build/vdoo-final/sign-33/sign-33.build.json`; validation: `validation/`. Earlier screening data remain in the cache; the final CSV uses these formal samples.
