# CHAMP (hash-04) RVA23 Optimization Evidence (Final Confirmation)

[中文](<RESULT.md>)

- **Decision**: PROMOTE (2/2 parameter sets meet the threshold: CHAMP-512 = 3.03× pass, CHAMP-1024 = 3.63× target; complete KATs passed).
- **Backend**: `RVA23_Assembly` (overlay: `vendor/ngcc-opt-rva23/hash-04/`).
- **Measured platform**: SpacemiT K3 (k3-p212), VLEN=256, pinned to cpu2 @2.2GHz, Bianbu gcc 15.2.0, `CLOCK_MONOTONIC_RAW` at 1 ns. RVA23U64 subset.
- **Baseline**: frozen K3 reference modules in `benchmarks/data/rva23/performance.json` (hashes checked individually).
- **Confirmation run**: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, complete KATs + per-sample correctness + deterministic public-output checks.
- **Archive**: 130 members, 3.6MB; sha256 in `archive.json`; host `~/pqforge-evidence-cache/rva23/champ-2/`, board k3-p212 `~/pqf-rva23-archive/champ-2/`.

## Results (End-to-End Wall-Clock Speedup, Confirmation Run)

| Parameter set | KAT | e2e | Status |
|---|---|---:|---|
| CHAMP-512 | pass | 3.03× | pass |
| CHAMP-1024 | pass | 3.63× | target |

## Components and Conclusions

- CHAMP is a Cayley-graph-walk hash on GL(2,F_p): each byte multiplies a precomputed 2×2 matrix (8 mulmod + 4 addmod); the 4 state components are inverted modulo p and concatenated at the end. p is a pseudo-Mersenne prime (512: 2^128−15449; 1024: 2^256−36113).
- **Fused mulmod assembly** (`asm/gen_champ.py → asm/champ.S`, purely scalar mul/mulhu): schoolbook multiplication + pseudo-Mersenne folding reduction entirely in registers, with no intermediate memory round trips.
- **Binary extended Euclidean inversion** (replacing the Fermat addition chain): CHAMP is a **public-input hash**, so inversion inputs are not secret; variable-time binary Euclid (~256/512 shifts/subtractions) can replace fixed-time Fermat (~162/300 complete mulmod operations). Measured invmod: 512 drops from 3732ns→1277ns (2.9×); 1024 drops substantially from roughly ~61µs.
- **Component profiling verified (clock_gettime microbenchmarks, not operation-count estimates)**: reference CHAMP-1024 inversion accounts for **82.5%** (4×invmod/CryptHash), absorption 18.9%; optimized CHAMP-512 inversion accounts for 59.3%, absorption 41.1% (mulmod128 accounts for 93%). Earlier "~80%/~59%" figures were estimated from mulmod counts; measured profiling now confirms and corrects the reporting basis.
- Switching inversion to binary Euclid raises CHAMP-512 from 2.41× below_target to 3.03× pass, and CHAMP-1024 from 3.11× pass to 3.63× target.
- Differential tests: 2 parameter sets × 500 runs (including non-byte-aligned bit lengths, random messages, and out-of-bounds guards), all bit-for-bit identical; complete KATs passed.
