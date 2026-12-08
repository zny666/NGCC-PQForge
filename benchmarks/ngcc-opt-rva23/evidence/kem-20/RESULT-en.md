# MAMBA-Frost (kem-20) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (10/10 parameter sets target: 16.74–27.08×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-20/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 282 members, 8.9MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/frost-2/`, board k3-p212 `~/pqf-rva23-archive/frost-2/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | e2e | Parameter set | e2e |
|---|---:|---|---:|
| MAMBA-Frost-128 | 18.52× | MAMBA-Frost-CC-128 | 17.40× |
| MAMBA-Frost-192 | 19.15× | MAMBA-Frost-CC-192 | 18.01× |
| MAMBA-Frost-256 | 20.29× | MAMBA-Frost-CC-256 | 19.02× |
| MAMBA-Frost-384 | 27.08× | MAMBA-Frost-CC-384 | 25.03× |
| MAMBA-Frost-512 | 16.74× | MAMBA-Frost-CC-512 | 17.82× |

(All KATs pass; all results target.)

## Components and Conclusions

- **Hardware AES-128/256 ECB** (zvkned, `asm/aes_ecb.S`): 8 blocks per iteration at e32 m4, replacing reference block-by-block Cipher.
- **Vectorized matrix multiply-add** (`asm/macrify.S` `pqf_frost_muladd_row`, e16 m8 `vmul.vx`): generation/multiplication hotspot in `frost_mul_add_sa_plus_e`.
- **Component profiling verified (pcprof ITIMER_PROF sampling)**: before optimization, Frost-384 spends **94.6%** in `frost_mul_add_sa_plus_e`, only 1.15% in AES, and negligible time in SHAKE. **This corrects the earlier attribution to "matrix arithmetic and SHAKE row generation": matrix multiply-add overwhelmingly dominates; SHAKE is not the bottleneck.**
- Critical: 128/192/256/384 use the **MATERIALIZED** matmul path (only 512 defines `FROST_U16_STREAMING_MATMUL`). The reference MATERIALIZED inner loop is a strided `A[j*N+i]` dot product (cache-unfriendly); **reordering to k/j/i** makes A row j and out row k contiguous, with inner i loop `out[k*N+i] += A[j*N+i]*sp`, vectorized by `pqf_frost_muladd_row`. uint16 wrapping addition is commutative/associative, so the reordering is mathematically equivalent (confirmed by KATs).
- Earlier AES-only optimization (1% of time) left Frost-384 at 2.43× below_target; vectorizing matrix multiply-add, which accounts for 94.6%, raises it to 27×, with all 10 parameter sets target.
- Differential tests: complete KATs passed (10 parameter sets).
