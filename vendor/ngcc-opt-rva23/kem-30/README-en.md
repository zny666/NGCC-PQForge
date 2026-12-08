# kem-30 PolarLAC: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. Measured platform: SpacemiT K3 (VLEN=256, RVA23U64 subset).
The baseline is the K3 reference module frozen in `benchmarks/data/rva23/performance.json`.

## Kernels (asm/gen_ntt.py → asm/ntt.S, Do Not Edit Manually)

| Kernel | Description | Applicable Parameters |
|---|---|---|
| `pqf_pl_ntt/intt_{N}_{q}` | Incomplete NTT/invNTT (N=256 down to len2, N=512 down to len4, N=1024 down to len8), SEW16 Montgomery borrow trick (vmul/vmulh+QINV+unsigned-borrow mask, mu policy); int16 wraparound addition/subtraction matches the reference bit-for-bit (for q=257, 2^16≡1 mod q; q=769 relies on the same wraparound semantics as the reference); len≤8 stages vectorize across blocks with vlse16/vsse16 | All 5 parameter sets × q∈{257,769} |
| `pqf_pl_pw_{256}_{q}` | 2×2 base_mul dot products: vlseg2/vsseg2 pair splitting, 5 Montgomery operations/pair, interleaved ±zeta table | POLARLAC-128/Light |
| `pqf_pl_pw4_{512}_{q}` | 4×4 Karatsuba base_mul: 13 Montgomery operations/block, 16 blocks/iteration with stride 8B | POLARLAC-256 |
| `pqf_pl_pw8_{1024}_{q}` | 8×8 Karatsuba base_mul: 43 Montgomery operations/block; b/c transpose spills to the stack; a0-a4 registers are reclaimed as k0-k4 accumulators after their final use (pairing order grouped by i ensures lifetimes) | POLARLAC-512/512-Star |
| `pqf_pl_adj/adj4/adj8` | Conjugate adjoint: output block index = N/block width-1-input block index (exact reversal), within-block (a0, fqmul(a_{w-1},z), …, fqmul(a1,z)); vrgather reverses lanes (vd≠vs2) | All |
| `asm/sm3.S` | Shared hardware SM3 compression (draft encodings extracted from OpenSSL, `_shared/sm3/hw_compress.S`) | All |
| `asm/polar.S` | SC-decoding LLR kernels: `pqf_pl_polar_f` (min-sum, (a^b)>>63 sign mask + vmax absolute value + conditional negation), `pqf_pl_polar_g` ((1-2u)a+b, u bits via vlse8+vzext.vf8, g requires VLEN≥256); e64 vsetvli loops | All |

Glue `polar_rvv.c`: includes reference polar.c with renaming to obtain parameter-specific tables (lambda_offset/llr_layer_vec/bit_layer_vec/node_type_matrix/psi_vec/data_pos_sorted/polar control block); retains R1_SC_arr/decode_polar verbatim, replacing only f/g beta loops with kernel calls (9 sites); encode_polar_opt retains its public name (external call from poly.c). diff confirms that the decoding function bodies are identical across all five parameter sets.
Glue `ntt_rvv.c`: includes reference ntt.c with renaming to obtain private zeta tables; Star (RL_KEM_Q==769) con transforms use f/fn tables (no con_ntt_* tables); the 128-entry interleaved ±zeta table uses idempotent lazy initialization.
`auxfunc_rvv.c`/`drng_rvv.c`: specialized word accesses in SM3 wrappers (bswap32 output/length words, removal of redundant memset), matching the reference bit-for-bit (including the exact semantics of reference length word `(block_num>>32)<<9`).

## Not Adopted

FFT combine/bound RVV kernels (`_shared/fft/`) agree bit-for-bit in differential tests but measure 0.62×:
ci16_mul_tw has high scalar ILP from 3 independent multiplications + recursive-call overhead; K3's wide scalar core has the advantage (see docs quirks 10).

## Validation

- Differential tests: all 5 parameter sets × 1600 randomized full-int16-domain trials (NTT/intt/dot products/adjoints/rejection scores) agree bit-for-bit; 900 SM3-wrapper tests (sm3hash/pseudohash/pseudoXOF, including non-byte-aligned bit lengths) agree; polar decoding across 5 parameter sets × 400 runs × 2 functions (decode_polar/R1_SC_arr, including the full int64 domain/zeros/bounded LLRs) agrees.
- See `benchmarks/ngcc-opt-rva23/evidence/kem-30/` for complete KAT + 30×3 paired measurements per parameter.
