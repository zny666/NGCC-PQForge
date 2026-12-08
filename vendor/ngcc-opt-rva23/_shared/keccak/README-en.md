# _shared/keccak: 4-Way Parallel RVV Keccak-f1600 Kernel (Measured Conclusion: Not Recommended on K3)

[中文](README.md)

- `gen_keccak.py` → `perm4.S`: `pqf_keccak4_permute(uint64_t s[25][4])`, lane-major layout, e64 m1 (VLEN≥256, vl=4), with 4 independent states in parallel.
- Design: ρ+π register renaming (24 in-place `vror.vi` instructions, zero moves); θ column parity interleaved stage-major; χ scheduling with 3 temporaries and 15 op/row, interleaved two-row waves; ι table lookup using `vxor.vx`. Left rotation by n emits `vror.vi (64-n)` (binutils 2.46 has no `vrol.vi` 6-bit immediate form).
- Correctness: Python instruction-level simulation ↔ reference XKCP ↔ hashlib SHA3-256 agree; 1000 randomized 4-state differential tests on K3 hardware agree bit-for-bit (2026-12-06).

## Measured Performance (K3 cpu2 @2.2GHz)

| Implementation | ns/permutation | Relative to Scalar |
|---|---:|---:|
| Reference XKCP scalar (gcc -O2 full march) | 523 | 1.00× |
| perm4 sequential scheduling | 652 | 0.80× |
| perm4 interleaved scheduling | 582 | 0.90× |

**Root cause**: K3 vector-unit throughput is 1 op/cycle (measured for e64/e32 m1), with dependency-chain latency of 2 cycle; the scalar core runs XKCP at ~3.75 IPC. 4-way parallelism uses ~39–44 vector instructions per state per round; the instruction-count lower bound already implies a ~1.2× ceiling, insufficient to offset the scalar core's width advantage.

**Conclusion**: retain the kernel and validation records as platform assets; the SHAKE family and future candidates such as Phoenix **will not use state-parallel Keccak**, instead pursuing word-store squeeze, RVV matrices, vectorized unpack, and similar paths (Keccak permutation accounts for 44.6% of SHAKE-128 time, giving an Amdahl ceiling of ~1.8×).
