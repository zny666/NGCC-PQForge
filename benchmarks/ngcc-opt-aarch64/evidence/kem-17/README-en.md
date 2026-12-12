# HEP-QC (kem-17) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv) · [Source configuration](../../../../vendor/ngcc-opt-aarch64/kem-17/implementation.json)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| hep-qc-1 | 2.10x | 30 |
| hep-qc-3 | 2.01x | 30 |
| hep-qc-5 | 3.02x | 15 |
| hep-qc-7 | 3.29x | 15 |

For hep-qc-5 and hep-qc-7, PMULL/Karatsuba multiplication uses a 16-word leaf threshold and accumulates product diagonals in SIMD registers to reduce intermediate memory traffic, retaining the original modular reduction and tail mask. Column permutation generates complete 64-bit words row by row with four-way unrolled bit gathering, using one row of scratch instead of a second full matrix. Long XOF outputs reuse their prefix to refresh the state, retaining the submitted 26-byte refresh width and remaining context contents. Three-block SM3 inputs use dedicated zero-block assembly when their last two blocks are all zero. Small-output XOF calls on 208-byte contexts additionally identify the fixed final block and use 64 assembly rounds with a preexpanded message schedule. The specialization compares all 64 bytes before activation; unmatched inputs retain general compression. Binary matrix multiplication caches the 16 GF(2) combinations of four input rows in 64-word panels and shares them across output rows, reducing repeated input scans. Existing nonzero output accumulation is retained; overlapping input/output uses the original routine. Other parameters retain their existing recipes.

| Parameter | Incremental mean speedup | Incremental median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| hep-qc-5 | 1.172× | 1.210× | 15 |
| hep-qc-7 | 1.191× | 1.226× | 15 |

Ratios compare against the frozen AArch64 implementation adopted at task start. Measurements alternate baseline/optimized order by batch, with 56-byte messages and one API thread on Apple M4 Pro/macOS. Each end-to-end sample sums the three API operation times. CSV times use µs; estimated cycles assume 4.5 GHz.

Native kernel comparisons passed 160 boundary and random cases. Full API comparisons passed 24 cases, checking all output bytes, lengths, return values, RNG states and mutated ciphertexts/signatures. Both parameter-specific full KATs passed.

External cache: `<cache>/pqforge-arm-optimization/hep-vdoo-bike-deeper/`. Evidence: `confirmation/kem-17/<parameter>/receipt.json`, `optimized/kem-17/kem-17.build.json`, `oracle.json`, `api-diff.json`, `kat.json`. Raw samples, module binaries, source snapshots and build options remain outside the repository. Only adopted sources, final CSVs and bilingual notes are published.

AddressSanitizer and UBSan comparisons passed another 16 cases covering aliases and noncanonical high input bits; see `sanitize-hep.json` in the cache.

Zero-block SM3 assembly passed 160 comparisons from arbitrary initial states over 0, 1, 2, 3 and 8 blocks. XOF comparisons also cover zero, nonzero and almost-zero context tails and output boundaries from 0 to 513 bytes. See `validate-zero.json` and `oracle.json` in the cache.

Column permutation passed 6 additional ASan/UBSan comparisons covering identity, reverse and random permutations. See `sanitize-deep.json` in the cache.

Tiled binary matrix multiplication passed 10 ASan/UBSan scalar comparisons covering zero, identity and random matrices, noncanonical bytes, nonzero output accumulation and input/output aliasing. See `validate-matrix.json`.

Fixed-tail SM3 assembly passed 256 arbitrary-initial-state comparisons. XOF tests include fallback inputs with a nonzero final context byte. See `validate-fixed-tail.json`.


## Additional kernel optimization

For a 208-byte context and at most 32 output bytes, XOF computes SM3(ctx || BE32(1)) directly: compress the first three blocks, then construct the fourth from the last 16 context bytes, counter, padding and length. This removes generic pseudoXOF heap allocation and extra context copies. Arbitrary nonzero context suffixes, the 26-byte refresh width and overlapping output/context write order are preserved; longer outputs retain the existing path.

| Parameter | Mean time reduction | Median time reduction | CPU mean reduction | Samples per side |
| --- | ---: | ---: | ---: | ---: |
| hep-qc-5 | 5.30% | 4.69% | 5.21% | 15 |
| hep-qc-7 | 4.08% | 3.10% | 3.83% | 15 |

Additional gains compare against the adopted AArch64 implementation frozen for this round. Full API measurements alternate order for each pair within the same process: 15 samples per side, 56-byte messages, one API thread, up to four concurrent single-thread measurement jobs, no hard CPU affinity. End-to-end sums the three API times in each sample. Deterministic full-output checksums match in every pair; raw Wall and CPU samples are retained. Corresponding final CSV rows are replaced directly and Overview is regenerated. Ratios use the paired baseline from this round.

Each parameter passes 1194 XOF output, complete-state, boundary, overlap and canary comparisons plus ABI checks; 1024 independent OpenSSL EVP SM3 digest comparisons and 33792 ASan/UBSan output/state boundary cases also pass for each parameter. Both complete parameter KATs pass.

External cache: `<cache>/pqforge-arm-optimization/qctm-vdoo-hep-next`. Raw pairs: `pairs/hep-final/<parameter>/receipt.json` and both sample JSON files alongside it. Source and module digests: `build/hep-final/kem-17/kem-17.build.json`; validation: `validation/`. Earlier screening data remain in the cache; the final CSV uses these formal samples.
