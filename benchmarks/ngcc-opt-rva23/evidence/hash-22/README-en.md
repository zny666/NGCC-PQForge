# Pavelor (hash-22) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: Pavelor-512 = 9.52×, Pavelor-768 = 9.45×, Pavelor-1024 = 11.85×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/hash-22/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 146 members, 5.3MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/pavelor-1/`, board k3-p213 `~/pqf-rva23-archive/pavelor-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Pavelor-512 | pass | 9.52× | target |
| Pavelor-768 | pass | 9.45× | target |
| Pavelor-1024 | pass | 11.85× | target |

## Components and Conclusions

- **Single hardware AES round** (zvkned): Pavelor's paff permutation has 20 state blocks × 24 rounds; each round performs 19 `aesenc` operations (SubBytes→ShiftRows→MixColumns→AddRoundKey) + round-constant injection into block 7. The reference implements a round with a 256-entry S-box + scalar byte-wise GF multiplication; the overlay replaces each `aesenc` with `pqf_pavelor_aesenc` (`asm/pavelor.S`): `vsetivli 4,e32,mf2` loads 16 bytes each of msg/key, `vaesem.vs` completes the middle round in one instruction, then stores the result.
- 19 aesenc × 24 rounds = 456 single rounds per permutation; one hardware instruction replaces dozens of scalar lookups/multiply-adds, yielding substantial gains (9.5–11.9×).
- The word-table AES fallback is retained in `_shared/aes/` for hosts without zvkned hardware.
- Differential tests: bit-for-bit matches for non-byte-aligned bit lengths across 3 parameter sets; complete KATs passed.
