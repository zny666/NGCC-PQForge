# kem-01 Aigis-Enc+: RVV Port Design Notes

[中文](DESIGN.md)

## Progress (2026-12-06)

- **NTT/invNTT kernels completed** (asm/ntt.S + gen_ntt.py generator, ntt_rvv.c glue): 200 randomized fwd+inv rounds agree bit-for-bit with the reference, canaries remain intact, and module KAT/functional tests PASS. Replacing NTT alone yields only **1.072×** end-to-end (enc1, KAT pass).
- **gprof profile (K3, -pg runner + -pg module, 3000 samples)**: KeccakF1600_StatePermute 37.9% + shake512 36.8% + sha3_128 23.0% ≈ **98% Keccak/SHA3**; polyvec_decompress9 1.15%, shake128 1.15%, NTT/poly ≈0.
- **Conclusion: focus on RVV 4-way parallel Keccak-f1600** (e64 4 lanes @VLEN256, zvbb vror; θ=5 vector XORs+rotations, ρ=per-lane vror.vi, π=compile-time register renaming, χ=vnot/vand/vxor, ι=vxor.vx). 25 state vectors + 5 C temporaries + 2 scratch = exactly 32 registers. Sources of 4 independent permutations: multi-stream shake512 sampling, multiple sha3_128 messages, and shake128 gen_a matrix elements. This requires batched fips202 glue (the 4-way interface in reference fips202x4.c is useful, although its AVX2 implementation is excluded from the reference build). The kernel can be reused for sign-01 (Aigis-Sig fips202), sign-19 Phoenix, and others.
- Lessons: the generator once omitted resetting the block pointer at each stage (a2 was not reset to a0), causing out-of-bounds writes, located by canary differential tests; RVV masked operations require the mu policy; vsub.vx/vadd.vx/vwmul.vx do not accept immediates.

Baseline facts (measured on K3, benchmarks/data/rva23): enc1 keygen/encaps/decaps ≈ 0.199/0.254/0.287 ms.
aarch64 template: `vendor/ngcc-opt-aarch64/kem-01/` (ntt_exact.S 287KB generated per-stage code, karatsuba.S, vector.S; glue ntt_asm.c/poly_asm.c; replacements for /ntt.c /poly.c /kat_test/auxfunc.c /kat_test/drng.c).

## Reference Mathematical Contract

- q=3329, QINV=62209 (q^-1 mod 2^16), NTT_DIM=128, PARAM_N=512/1024/2048 (enc1/2/3), int16 coefficients.
- `montgomery_reduce(a32)`: t=(int16)a*QINV (low 16 bits); returns (a32 - t*q)>>16.
- `barrett_reduce(a16)`: standard Kyber form (v=(a*20159+2^15)>>16; a-v*q).
- ntt(): level 6→1 (step=64/32/16/8/4/2), CT butterfly t=mont(zeta*a[j+step]), a[j±step]=a[j]±t; sequential zetas[k++] table (128 entries). Final stage step=1 (64 pairs), with Barrett reduction on both outputs.
- invntt(): GS butterflies + final montgomery scaling (see constants at the end of reference invntt).
- poly pointwise multiplication: Karatsuba (enc1 mul4 / enc2 mul8 / enc3 mul16), with 2×2 schoolbook + Montgomery base cases.

## RVV Kernel Plan (VLEN=256 → SEW=16, 16 Lanes)

1. **step≥16 stages (64/32/16)**: vectorize j within a block. Broadcast scalar zeta; products require 32-bit intermediates:
   - Plan A (SEW=32, 8 lanes): vsext.vf2 → vmul(zeta) → Montgomery using vmul(QINV)/vmul(q)/vsub/vsra16 → vnclip back to 16. Many instructions, but direct.
   - Plan B (SEW=16 + widening): vwmul.vx(zeta) → 32-bit product (LMUL=2 register pair); t=vmul(product low 16 bits, QINV); vwmul(t,q); vwsub; vsra16; vnclip. The 5-instruction Montgomery reduction in the jdk-pqc Kyber stub (vmulh+vmul×2+vmulh+vsub, R=2^16) is useful.
   - Start with plan A as a correctness baseline, then switch to B based on microbenchmarks.
2. **step=8/4/2 stages**: lane utilization drops; use vlseg2/segment loads or slide rearrangement for strided butterflies, or scalar small stages (the aarch64 template also treats the final stage specially). Generate per-stage unrolled code (Python generator, following sm3.S).
3. **Final stage step=1**: vlseg2e16 even/odd deinterleaving → two-vector butterflies + Barrett (vmulh 20159 form) → vsseg2e16 stores.
4. **Pointwise base cases**: elementwise vmul/vwmul + Montgomery, full utilization of 16 lanes; keep Karatsuba recursion in C (glue), vectorizing only base cases and addition/subtraction.
5. **invntt**: reverse the analogous GS butterfly structure + vectorize the final scaling constant.

## Validation Path

- Differential oracle: the aarch64 template's retained/ directory holds original 1/2/3_ntt.c and 1/2/3_poly.c for comparison; on K3 use reference-module outputs as the baseline (api-parity + KAT).
- Boundaries: full coefficient domain within ±q and INT16_MIN corner cases (Montgomery intermediate overflow must match the reference bit-for-bit).
- Measurements: all enc1/2/3 parameter sets, 30×3 paired --cpu 2 --qualify.

## Notes

- Reference ntt.c contains an unused immintrin include → already covered by the tools/compat/riscv stub.
- See kem-35/README.md for K3 cryptographic-instruction quirks (this candidate uses only base V + zvbb, with no such dependency).
