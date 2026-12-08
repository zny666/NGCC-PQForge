# BAG-Piglet (kem-04) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (4/4 parameter sets meet the threshold: bag_piglet_128 = 2.81×, 256 = 3.29×, 384 = 3.24× pass, 512 = 4.05× target; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-04/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 166 members, 0.9MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/bag-2/`, board k3-p212 `~/pqf-rva23-archive/bag-2/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| bag_piglet_128 | pass | 2.81× | pass |
| bag_piglet_256 | pass | 3.29× | pass |
| bag_piglet_384 | pass | 3.24× | pass |
| bag_piglet_512 | pass | 4.05× | target |

## Components and Conclusions

- BAG-Piglet is a Gabidulin rank-metric-code KEM, with field multiplication over GF(2^m) (rbc_elt) and NGCC SM3 hashing.
- **zvbc carry-less field multiplication** (`asm/gf2.S → _shared/gf2/clmul.S`): rbc_elt_mul bit-serial multiplication → clmul.
- **Hardware SM3** (`asm/sm3.S`): auxfunc sm3_bit_compress delegates to K3 hardware SM3.
- **Component profiling verified (pcprof)**: before optimization, bag_piglet_128 spends **35.5%** in `sm3_bit_compress` (software SM3), **33.3%** in `rbc_elt_reduce`, and only 10.2% in clmul_acc. **This corrects the earlier vague attribution that "other operations dominate end-to-end time": software SM3 + field reduction actually dominate.** Adding hardware SM3 raises 128 from 2.08× below_target to 2.81× pass; all 4 parameter sets meet the threshold.
- Remaining optimization opportunity: rbc_elt_reduce (iterative gf2 folding, ~33%) is not yet vectorized and merits further exploration.
- Differential tests: complete KATs passed (4 parameter sets).
