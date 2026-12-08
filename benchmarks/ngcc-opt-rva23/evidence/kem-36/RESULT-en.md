# TRIKE (kem-36) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (1/4 parameter sets meets the threshold: TRIKE-5 = 2.93× pass; TRIKE-2/7/9 = 1.58/1.33/1.94× below_target, reported as measured; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-36/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 168 members, 2.0MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/trike-1/`, board k3-p212 `~/pqf-rva23-archive/trike-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| TRIKE-2 | pass | 1.58× | below_target |
| TRIKE-5 | pass | 2.93× | pass |
| TRIKE-7 | pass | 1.33× | below_target |
| TRIKE-9 | pass | 1.94× | below_target |

## Components and Conclusions

- TRIKE is a code-based KEM using ring multiplication in GF(2)[x]/(x^r−1) (r=15581/32987/62981/103043, check weight D=35/55/83/111, 7 bit-flipping iterations).
- **Vectorized gf2x schoolbook multiplication** (`asm/gf2.S` `pqf_gf2x_schoolbook`): for each i, zvbc `vclmul.vx`/`vclmulh.vx` processes one e64 m2 chunk of b at once, XOR-accumulating lo/hi into r[i+j]/r[i+j+1] and avoiding per-product call overhead; Karatsuba threshold n64≤1→≤8 (the reference threshold of 1 produces 3^log2(n) leaves). `gf2x_mul` removes per-call aligned_alloc + full-buffer preclear (switching to stack arrays, with Karatsuba writing before reading); TRIKE-5/7/9 byte↔word conversion becomes memcpy (LE bit-equivalent, zeroing only padding bytes).
- **Decoder**: `%PARAM_R` in calc_upc_block becomes branch-free conditional subtraction (the compiler already strength-reduces constant modulus, so gains are limited).
- **Per-operation gains**: keygen (dominated by gf2x_inv ring multiplication) ~9×, encaps ~3×. **decaps is dominated by the bit-flipping decoder calc_upc_block** (sparse check-bit gather+count, O(r·D·iter)); this bit-level gather is difficult to vectorize efficiently on K3 (indexed gather is slow; see platform quirks), limiting end-to-end gains. TRIKE-5 meets the threshold because ring multiplication has the highest relative share; other results are reported as measured, below_target.
- Differential tests: 4 parameter sets × 40 gf2x differential runs (including 0xFF stack poisoning to catch uninitialized bytes), all bit-for-bit identical; complete KATs passed.
- **Remaining optimization opportunity**: calc_upc_block could be vectorized with bitsliced accumulation (7 bit planes of ripple-carry + cyclic funnel shifts), estimated at ~6×, but implementation is complex and was not completed in this phase.
