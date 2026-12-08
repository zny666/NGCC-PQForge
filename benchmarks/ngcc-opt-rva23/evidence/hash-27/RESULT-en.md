# Vedak (hash-27) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (3/3 parameter sets pass: Vedak-512 = 2.91×, Vedak-768 = 2.95×, Vedak-1024 = 2.89×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/hash-27/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks (clean rerun, no concurrent contention).
- **Archive**: 147 members, 5.3MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/vedak-1/`, board k3-p213 `~/pqf-rva23-archive/vedak-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Vedak-512 | pass | 2.91× | pass |
| Vedak-768 | pass | 2.95× | pass |
| Vedak-1024 | pass | 2.89× | pass |

## Components and Conclusions

- Vedak is an SPN-permutation sponge hash with a 40-word (u64, 320-byte) state and 40 rounds, each applying apply_S/apply_L/apply_P/apply_AC. All three parameter sets share the permutation, differing only in rate/capacity.
- **Three-layer vectorization** (`asm/gen_vedak.py → asm/vedak.S`):
  - apply_S: the S-box is nibble-wise (high and low nibbles each pass through the same 4-bit permutation P4v); 16-entry vrgather replaces byte-wise 256-entry lookup (e8 strip-mining across 320 bytes);
  - apply_L: a 10×10 GF(2) XOR matrix per column; each state row fits exactly into a contiguous 4-word e64 m1 vector, and subsets of 10 rows are XORed to process 4 columns at once;
  - apply_P: within-row word permutation PI (e64 vrgather) + ALPHA conditional swap32 (masked vror64 by 32) + RHO×4 rotr32 half-words (e32 vror, zvbb).
- **Removal of fixed-size scalar overhead**: the bit-by-bit MSB-first padding loop becomes memcpy + a final-byte mask (bit-equivalent); load64_be/store64_be become memcpy+bswap64. This raises speedup from ~2.5× to ~2.9×.
- Differential tests: 3 parameter sets × 300 runs (including non-byte-aligned bit lengths and random messages), 900 bit-for-bit matches; output buffers also checked for out-of-bounds access.
