# Loong (kem-18) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (4/4 parameter sets pass: Loong128 = 2.61×, 256 = 2.51×, 384 = 2.99×, 512 = 2.84×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-18/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 167 members, 0.9MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/loong-2/`, board k3-p212 `~/pqf-rva23-archive/loong-2/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Loong128 | pass | 2.61× | pass |
| Loong256 | pass | 2.51× | pass |
| Loong384 | pass | 2.99× | pass |
| Loong512 | pass | 2.84× | pass |

## Components and Conclusions

- Loong is a lattice KEM modulo Q=8191 (2^13−1, a Mersenne prime), with N=12/16/20/24; ring multiplication uses a negacyclic matrix + schoolbook poly_mul, and hashing uses NGCC SM3.
- **Vectorized schoolbook ring multiplication** (`asm/poly.S` `pqf_loong_mulacc`): `vwmul.vx` (e16→e32 widening signed multiplication) strip-mines accumulation t[i+j] += a[i]·b[j].
- **Vectorized Mersenne reduction folding** (`asm/fold.S` `pqf_loong_fold`): the branch-based Mersenne reduction in negacyclic folding c[i]=standard_mod(t[i]−t[i+N]) (|x|, two (a>>13)+(a&0x1FFF) steps, conditional subtraction of Q, sign correction) becomes a branch-free e32 vector (vmax for absolute value, vmsgeu/vmsne masks, vrsub sign correction, vnclip narrowing).
- **Hardware SM3** (`asm/sm3.S`): auxfunc/drng sm3_bit_compress delegates to K3 hardware SM3.
- **Component profiling verified (pcprof)**: before optimization, Loong128 spends **~38%** in SM3 (pqf_sm3_hw_compress 21% + sm3_bit 17%) and ~46% in matrix/schoolbook multiplication. **This corrects the earlier inference that "SM3 accounts for relatively little time": SM3 is actually substantial (already hardware-accelerated); the remaining bottleneck is scalar standard_mod in matrix operations.** Vectorized folding reduction raises Loong128 from 2.40× below_target to 2.61× pass; all 4 parameter sets meet the threshold.
- Differential tests: complete KATs passed (4 parameter sets; fixed the folding kernel c-cursor advance when N>16 requires two chunks).
