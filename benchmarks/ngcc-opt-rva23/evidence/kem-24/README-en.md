# MORNING-Scabbard (kem-24) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: scabbard128 = 3.30×, scabbard256 = 5.02×, scabbard512 = 8.45×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-24/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 150 members, 0.5MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/scabbard-1/`, board k3-p212 `~/pqf-rva23-archive/scabbard-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| scabbard128 | pass | 3.30× | target |
| scabbard256 | pass | 5.02× | target |
| scabbard512 | pass | 8.45× | target |

## Components and Conclusions

- Scabbard is a Kyber-like KEM (SCABBARD_N=64/128/256); ring multiplication uses Toom-Cook, with `poly_TC_pointwise_acc` performing 9 N_SM_16×N_SM_16 (16/32/64) u16 schoolbook multiplications; hashing uses NGCC SM3.
- **Vectorized mul16** (`asm/poly16.S`): RVV e16 m4 (VLMAX 64) `vmul.vx` strip-mines NxN schoolbook multiply-add (acc[i+j] += a[i]·b[j]), processing N_SM_16=16/32/64 in one chunk; each of the 9 Toom-Cook products invokes it once. Larger N gives larger gains (512: 8.45×).
- **Hardware SM3** (`asm/sm3.S`): auxfunc/drng sm3_bit_compress delegates to K3 hardware SM3.
- Other poly.c functions differ between parameter sets, so dispatch uses parameter-specific poly_rvv_<param>.c (replacing only pointwise_acc).
- Differential tests: complete KATs passed (fixed correctness of the fixed-width-16 kernel at N_SM_16=32/64, and the single glue layer's accidental use of another parameter set's poly.c).
