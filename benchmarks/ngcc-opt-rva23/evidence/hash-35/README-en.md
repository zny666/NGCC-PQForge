# Wish Hash (hash-35) RVA23 Optimization Evidence (Final Confirmation)

[中文](<README.md>)

- **Decision**: PROMOTE (2/2 parameter sets target: Wish512 = 87.3×, Wish1024 = 164.9×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/hash-35/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, kernel 6.18.3, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset (lacking Zacas/Zabha/Zicclsm).
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs for each parameter set + per-sample correctness + deterministic public-output checks; no other compute load on the board.
- **Archive**: complete evidence bundle, 127 members, 3.6MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/wish-1/`, board k3-p213 `~/pqf-rva23-archive/wish-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| Wish512 | pass | 87.3× | target |
| Wish1024 | pass | 164.9× | target |

## Components and Conclusions

- **AES-round layer**: reference `AESR = SubBytes+ShiftRows+MixColumns` exactly matches zvkned `vaesem.vs` (zero round key). The lane layout `lane[col*4+row]` is the AES column-major state; each 128-bit element group is exactly one AES state. `pqf_wish_aesr` uses e32 m8 and one `vaesem.vs` to process all lanes in parallel (Wish512 8 lanes / Wish1024 16 lanes), replacing the reference's per-lane 16 S-box lookups + ShiftRows + 64 bit-serial GF_Mul operations.
- **Mixing layer**: reference byte-wise `memcpy(temp[b], state[mix[b]])` becomes `vrgather.vv` (e8, uint8 index table, vd≠vs2 to follow K3 overlap rules).
- The rest (padding/tweak/rcon/feedforward/squeeze) preserves reference semantics verbatim.
- Differential verification: 2 configurations × 300 random messages (including non-byte-aligned bit lengths 0..32000), 600 bit-for-bit matches.
- Exceeds the same AArch64 candidate (72×): one RVV instruction processes all lanes + a vectorized mixing layer (the ARM mixing layer remains scalar).
