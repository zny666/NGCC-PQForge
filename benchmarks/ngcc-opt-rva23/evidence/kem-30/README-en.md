# PolarLAC (kem-30) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: partial PROMOTE (2/5 parameter sets meet the threshold: POLARLAC-512 = 2.766×, POLARLAC-512-Star = 2.627×, both pass; POLARLAC-128 = 2.252×, POLARLAC-256 = 2.166×, POLARLAC-Light = 2.160× reported as measured, below_target).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-30/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks; no other compute load on the board. All 5 parameter sets were jointly confirmed (including final modules with the polar-decoding kernel).
- **Archive**: complete evidence bundle, 187 members, 1.04MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/polarlac-2/`, board k3-p212 `~/pqf-rva23-archive/polarlac-2/`. The earlier 2-parameter confirmation bundle `polarlac-1/` remains in the cache (superseded by this joint run).

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| POLARLAC-128 | pass | 2.252× | below_target |
| POLARLAC-256 | pass | 2.166× | below_target |
| POLARLAC-512 | pass | 2.766× | pass |
| POLARLAC-512-Star | pass | 2.627× | pass |
| POLARLAC-Light | pass | 2.160× | below_target |

## Components and Conclusions

- **NTT/invNTT**: SEW16 Montgomery borrow-trick kernels (q=257/769, N=256/512/1024, incomplete transforms with minlen 2/4/8); len≤8 layers use cross-block strided vectorization; int16 wrapping semantics match the reference bit for bit.
- **Dot product/adjoint**: fully vectorized 2×2 (N=256), 4×4 (N=512), and 8×8 (N=1024) Karatsuba base_mul; 8×8 uses stack spills + reclamation of dead registers as k accumulators (i-grouped pairing order ensures lifetimes); adjoint uses exact reversal + vrgather (vd≠vs2).
- **Polar SC decoding**: e64 kernels for f (min-sum)/g ((1-2u)a+b), replacing 9 beta loops; decoding schedule/bit recursion/encoding/packing retain the reference verbatim.
- **SM3**: shared hardware compression (draft encoding) + specialized word accesses in the wrapper (bswap32 output/length words, preserving reference `(block_num>>32)<<9` length semantics).
- **FFT not adopted**: the RVV combine kernel gives 1.74× in an isolated microbenchmark, but gcc generates better reference FFT code in context, yielding only 1.02–1.04× overall; kernel and verification records are stored in `_shared/fft/`.
- **below_target analysis (128/256/Light)**: remaining time is dominated by FFT (~34%, measured vectorization only 1.02–1.04×, with reference code already nearly optimal on K3's wide scalar core) and hardware SM3 (~12%, the 170ns/block hardware limit); NTT/dot product/adjoint/decoding/matrix paths are all vectorized and differentially verified. Without algorithm-level changes, reducing a further 10–15% to reach 2.5× is difficult; results are reported as measured.
- Differential verification: 5 parameter sets × 1600 random trials over the full int16 domain (NTT/intt/dot product/adjoint/rejection scores) + 900 SM3-wrapper trials + 5×400×2 polar-decoding trials (including full-int64-domain LLRs), all bit-for-bit identical.
- See the [optimization notes](../../../../docs/en/optimization.md#rva23-and-k3) for K3 platform constraints.
