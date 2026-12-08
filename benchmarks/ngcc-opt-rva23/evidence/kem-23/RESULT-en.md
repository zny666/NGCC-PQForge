# Mito (kem-23) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (9/9 parameter sets target: 4.74–8.40×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-23/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks (clean rerun, no concurrent contention).
- **Archive**: 252 members, 5.5MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/mito-1/`, board k3-p213 `~/pqf-rva23-archive/mito-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Mito-1-128 | pass | 4.84× | target |
| Mito-1-256 | pass | 5.74× | target |
| Mito-1-512 | pass | 8.09× | target |
| Mito-1-E-128 | pass | 4.74× | target |
| Mito-1-E-256 | pass | 6.39× | target |
| Mito-1-E-512 | pass | 7.44× | target |
| Mito-2-E-128 | pass | 5.26× | target |
| Mito-2-E-256 | pass | 6.67× | target |
| Mito-2-E-512 | pass | 8.40× | target |

## Components and Conclusions

- Mito is a code-based KEM using ring multiplication in GF(2)[x]/(x^n−1). The reference `gf2x.c` Karatsuba base case `schoolbook_mul` performs bit-by-bit shift/masked XOR (64 bits per word × n words), making it the ring-multiplication hotspot.
- **zvbc carry-less multiplication** (`asm/gf2.S → _shared/gf2/clmul.S`): `schoolbook_mul` becomes `pqf_clmul_acc(c+i+j, a[i], b[j])` (vclmul/vclmulh compute a 64×64→128 GF(2)[x] product and XOR-accumulate it in one operation), reducing inner-loop work by 64×; the Karatsuba threshold drops from 16 to 8 to reduce recursion. All 9 parameter sets share the same `gf2x.c` (bit-for-bit identical), covered by one glue layer.
- Larger PARAM_N (n≈10⁵ at level 512) increases the share of ring multiplication and yields larger gains (8.4×).
- Differential tests: 4 representative parameter sets (VN=161/241/1021/1661) × 60 random/sparse-input `vect_mul_1` runs, all bit-for-bit identical.
