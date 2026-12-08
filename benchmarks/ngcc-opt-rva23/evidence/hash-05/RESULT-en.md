# uHash (hash-05) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (3/3 parameter sets target: uHash-512 = 4.69×, uHash-768 = 4.79×, uHash-1024 = 4.94×; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/hash-05/`).
- **Measured platform**: SpacemiT K3 (k3-p213), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 147 members, 5.3MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/uhash-1/`, board k3-p213 `~/pqf-rva23-archive/uhash-1/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| uHash-512 | pass | 4.69× | target |
| uHash-768 | pass | 4.79× | target |
| uHash-1024 | pass | 4.94× | target |

## Components and Conclusions

- uHash is a sponge hash built from a nibble SPN block cipher (32-byte state = X[16]‖Y[16], 52 rounds). All three parameter sets share RoundFunction/KeySchedule, differing only in the branch count A and IV.
- **Full-round vectorization** (`asm/gen_uhash.py → asm/uhash.S`, e8 m1, the 32-byte state fits exactly into a single VLEN=256 vector):
  - The S-box is nibble-wise (high and low nibbles each pass through the same 4-bit permutation P4), replacing a 256-entry lookup with a 16-entry vrgather;
  - ROL32_4/8/20 become vrgather within 4-byte groups (IDX8/IDX16/IDX3) + nibble shifts;
  - NibblePermuitation expands hi‖lo and uses two composite-index (IE/IO) vrgather operations to perform the 32-nibble permutation and packing in one step.
- **Removal of fixed-size heap allocations**: reference BlockCipher calls malloc/free for 54 round-key blocks per invocation (uHash-1024 invokes it 8 times per hash = 432 pairs), and the top level also mallocs 18 buffers of 32/128 bytes. After switching to stack arrays, only variable-length message M retains malloc; RoundFunction loads P before storing C, making aliasing safe for in-place iteration and eliminating the 32-byte copy-back per round. This raises speedup from ~2.7× to ~4.7–4.9× (malloc is fixed Amdahl overhead).
- Differential tests: 3 parameter sets × 300 runs (including non-byte-aligned bit lengths and random messages), 900 bit-for-bit matches; output buffers also checked for out-of-bounds access.
