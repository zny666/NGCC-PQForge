# NSS-HQC (kem-26) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (4/4 parameter sets target: HQC-128 = 22.0×, HQC-256 = 30.2×, HQC-384 = 44.2×, HQC-512 = 58.8×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-26/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks; no other compute load on the board.
- **Archive**: complete evidence bundle, 163 members, 2.1MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/hqc-1/`, board k3-p213 `~/pqf-rva23-archive/hqc-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| HQC-128 | pass | 22.0× | target |
| HQC-256 | pass | 30.2× | target |
| HQC-384 | pass | 44.2× | target |
| HQC-512 | pass | 58.8× | target |

## Components and Conclusions

- **Ring multiplication**: reference `ring_mul_by_sparse` performs O(N²) bit operations over each (i,j) bit pair → XOR one cyclic rotation of dense for every set bit in sparse (the same GF(2)[x]/(x^N-1) convolution, O(weight·N/64) word operations). `pqf_ring_rot_xor` uses RVV e64 funnel-shift-XOR; sh==0 has a separate path (RVV shifts mask by log2(SEW), so a 64-bit left shift aliases to 0). N=29443/54493/122579/217901.
- **Reed-Muller decoding**: reference `rm_decode_symbol` repeats 256 symbols ×128 points ×MULT → fold MULT repetitions into a 128-point soft vector + a fast Walsh-Hadamard transform (O(128·7)), obtaining correlations for all 256 RM(1,7) symbols at once. `pqf_fht128`: scalar butterflies for len=1,2,4; RVV e32 vadd/vsub for len=8,16,32,64. Symbol=(i<<1)|(h[i]<0); ties choose the lowest symbol, matching the reference's strict >; reliability=max|h|.
- **Hotspots vary with parameters**: HQC-128 is dominated by RM decoding (ring_mul optimization before FHT yields only 2×, adding FHT gives 22×); HQC-512 is dominated by O(N²) ring multiplication (58.8×).
- Differential verification: 60 ring-multiplication runs (weights 66/100/fully random) + 2000 random-codeword RM decoding runs (symbol+reliability), all bit-for-bit identical.
