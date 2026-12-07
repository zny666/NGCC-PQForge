# VDOO (sign-33) optimization evidence

[中文](README.md) · [Adopted CSV](../../comparison.csv) · [Source configuration](../../../../vendor/ngcc-opt-aarch64/sign-33/implementation.json)

Key generation for vdoo_256 and vdoo_512 uses 256-coefficient tiles and reuses finite-field lookup tables. A four-output assembly reduction uses 32-byte tiles, sharing each source load and nibble extraction across four outputs; EOR3 combines lookup products with accumulators. Triangular and rectangular matrix operations, transposed matrix multiplication and the S transform use this kernel. Remaining outputs and byte tails use the single-output kernel. Generating S/T and their inverses replaces four scalar triangular inverse/product routines with contiguous row-vector updates using the existing tower-field lookup assembly; results are stored once in column-major order. Bytewise RNG call order is retained. GF(16) retains its existing generator.

| Parameter | End-to-end mean speedup | Median speedup | Samples per side |
| --- | ---: | ---: | ---: |
| vdoo_256 | 1.606× | 1.555× | 15 |
| vdoo_512 | 1.431× | 1.392× | 15 |

Ratios compare against the frozen AArch64 implementation adopted at task start. Measurements alternate baseline/optimized order by batch, with 56-byte messages and one API thread on Apple M4 Pro/macOS. Each end-to-end sample sums the three API operation times. CSV times use µs; estimated cycles assume 4.5 GHz.

Native kernel comparisons passed 1536 boundary and random cases. Full API comparisons passed 24 cases, checking all output bytes, lengths, return values, RNG states and mutated ciphertexts/signatures. Both parameter-specific full KATs passed.

External cache: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/hep-vdoo-bike-deeper/`. Evidence: `confirmation/sign-33/<parameter>/receipt.json`, `optimized/sign-33/sign-33.build.json`, `oracle.json`, `api-diff.json`, `kat.json`. Raw samples, module binaries, source snapshots and build options remain outside the repository. Only adopted sources, final CSVs and bilingual notes are published.

The S transform caches tables directly in the four-output kernel's interleaved order and reuses them across tiles, reducing per-tile table repacking.

The four-output assembly passed 66 guarded-page cases with source, output and table ends adjacent to inaccessible pages; see `guard-vdoo.json` in the cache.

The four triangular kernels passed 112 ASan/UBSan comparisons against scalar references, covering 1/15/16/17/31/32/33/63/64/65, actual matrix dimensions and zero diagonals. See `validate-triangular.json`.
