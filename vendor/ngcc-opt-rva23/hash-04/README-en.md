# hash-04 CHAMP: RVA23 Fused mulmod and Addition-Chain Inversion Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. CHAMP is a Cayley-graph walk hash over GL(2,F_p), with a pseudo-Mersenne prime p (CHAMP-512: 2^128−15449, u128; CHAMP-1024: 2^256−36113, u256). Each byte multiplies a precomputed 2×2 matrix; the final 4 components undergo Fermat inversion.

## Kernels (asm/gen_champ.py → asm/champ.S, Scalar mul/mulhu Only)
- `pqf_champ_mulmod256(r,a,b)` / `pqf_champ_mulmod128(r,a,b)`: operand-scanning long multiplication and pseudo-Mersenne folding reduction are entirely register-resident, without intermediate memory round trips; native mulhu replaces the reference u64_mulhi using 32-bit splitting. Reduction: fold hi·c → add lo → at most one conditional subtraction of p (r≥p is equivalent to overflow of r+c).
- The 128-bit path uses only caller-saved registers (limbs loaded on demand), with no stack frame.

## Glue
`champ_rvv.c` (u256) / `champ512_rvv.c` (u128): mulmod calls assembly; invmod uses an addition chain. The consecutive high 1 bits of p−2 (240/112 bits) are handled with a doubling chain based on b16=a^(2^16−1) to construct a^(2^n−1), followed by a 16-bit shift and multiplication by a^L (L=0x72ED/0xC3A5). The mulmod count falls from 458→~300 (1024) and 248→~162 (512). `implementation.json` dispatches the two glue implementations by parameter through overrides (512 and 1024 have different word lengths and primes).

## Validation
Bit-for-bit agreement in 2 parameter sets × 500 differential tests (including non-byte-aligned bit lengths, random messages, and bounds guards); complete KAT + 30×3 measurements confirm CHAMP-1024 3.11× (pass), CHAMP-512 2.41× (below_target, recorded as measured).

## Verification Update (Binary Euclidean Inversion)
CHAMP hashes public inputs, so inversion contains no secret → variable-time **binary extended Euclid** (`shr1`/`half_mod`/`sub_mod`, ~256/512 shifts and subtractions) replaces the constant-time Fermat addition chain. Component profiling (clock_gettime microbenchmarks) confirms that inversion accounts for 82.5% of the reference 1024 implementation and 59.3% of optimized 512. Results: 512 2.41×→3.03× pass, 1024 3.11×→3.63× target.
