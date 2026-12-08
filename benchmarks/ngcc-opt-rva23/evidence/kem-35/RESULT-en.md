# Scloud+ (kem-35) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (9/15 parameter sets meet the threshold: AES×5 all target (zvkned hardware CTR, 8.255–13.117×), SM3 128/256/384/512 pass; SM3-192 = 2.494× and SHAKE×5 at 1.077–1.352× reported as measured, below_target).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/kem-35/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks; no other compute load on the board. AES×5 was reconfirmed after the hardware CTR upgrade (`plan-aeshw.json`); SHAKE×5 was reconfirmed after the word-store squeeze/absorb + RVV matrix upgrade (`plan-shake.json`); SM3 rows retain the full 15-parameter confirmation run (`plan.json`).
- **Archives** (complete evidence bundles are cached outside the workspace; see `archive.json`):
  - All 15 parameter sets: 365 members, 13.1MB, sha256 `56f88a5057aa207abb1091a290ce93a06b9f74a97ba7e7c2358713f1cfdd3799`; host `~/pqforge-evidence-cache/rva23/scloud-plus/`, board `~/pqf-rva23-archive/scloud-plus-final/` (AES rows superseded by the new archive).
  - AES×5 hardware upgrade: 187 members, 4.5MB, sha256 `95d85c17422995609062ffcefe6efa52f3f377892f18ed87ba2ab312115cb600`; host `~/pqforge-evidence-cache/rva23/scloud-plus-aeshw1/`, board `~/pqf-rva23-archive/scloud-plus-aeshw1/`.
  - SHAKE×5 word-store upgrade: members/hashes in the third entry of `archive.json`; host `~/pqforge-evidence-cache/rva23/scloud-plus-shake1/`, board `~/pqf-rva23-archive/scloud-plus-shake1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Scloudplus-128-AES-packed10 | pass | 13.117× | target |
| Scloudplus-192-AES-packed10 | pass | 9.904× | target |
| Scloudplus-256-AES-packed10 | pass | 9.893× | target |
| Scloudplus-384-AES-packed10 | pass | 8.466× | target |
| Scloudplus-512-AES-packed10 | pass | 8.255× | target |
| Scloudplus-128-SM3-packed10 | pass | 3.019× | pass |
| Scloudplus-192-SM3-packed10 | pass | 2.494× | below_target |
| Scloudplus-256-SM3-packed10 | pass | 2.783× | pass |
| Scloudplus-384-SM3-packed10 | pass | 2.604× | pass |
| Scloudplus-512-SM3-packed10 | pass | 2.630× | pass |
| Scloudplus-{128..512}-SHAKE-packed10 | pass | 1.077–1.352× | below_target |

## Components and Conclusions

- **AES family**: zvkned hardware AES-128 CTR (`_shared/aes/hw_ctr.S`, `vaesz.vs/vaesem.vs/vaesef.vs`, 8 blocks per iteration) + RVV uint16 matrix kernels. FIPS-197 probes + 300 random CTR differential tests match. The earlier "zvkned SIGILL" was a misdiagnosis of `vrgather vd==vs2` overlap; ratified encodings work. **Fallback for hosts without zvkned**: word-table `_shared/aes/aes_word.c` (previously confirmed at 3.571–4.305×; complete archive retained).
- **SM3 family**: 8-way software compression (counter batching) + shared hardware SM3 DRNG. SM3-192 misses 2.5× by 0.24% (consistent across both boards); improvement direction: two-row batching in the sa kernel (amortizing C-row load/store when mbar=12).
- **SHAKE family**: word-access load64/store64 + word-level absorb/squeeze specialization (33,712 matching differential tests) + RVV matrix + hardware SM3 DRNG, 1.077–1.352×. A 4-way Keccak-f1600 RVV kernel is implemented and differentially verified (`_shared/keccak/`), but measures 0.90×: the K3 vector unit executes 1 op/cycle, while the scalar core runs XKCP at ~3.75 IPC (-O3 does not improve it), limiting state-parallel vectorization theoretically to ~1.2×; the permutation accounts for 44.6% with no further reduction, with an Amdahl ceiling of ~1.8×. Results are reported as measured, below_target.
- See the [optimization notes](../../../../docs/en/optimization.md#rva23-and-k3) for K3 platform constraints (draft encodings, vnsrl encoding issues, vnclip register/vtype semantics, vendor march, and vector throughput).
