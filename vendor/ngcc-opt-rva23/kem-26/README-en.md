# kem-26 NSS-HQC: RVA23 RVV Optimization (Measured on K3)

[中文](README.md)

Backend identity: `RVA23_Assembly`. HQC is a code-based KEM with two major hotspots: ring multiplication (GF(2)[x]/(x^N-1)) and Reed-Muller decoding.

## Kernels

| File | Description |
|---|---|
| `nss_hqc_core_rvv.c` + `asm/ring.S` | Reference `ring_mul_by_sparse` O(N²) bit operations over (i,j) bit pairs → XOR one cyclic rotation of dense for every set bit in sparse (same convolution, O(weight·N/64) word operations). `pqf_ring_rot_xor` (RVV e64 funnel shift (ext>>sh)\|(ext_next<<(64-sh)); sh==0 has a separate path because RVV masks shift amounts by log2(SEW)). |
| `code_layer_rvv.c` + `asm/fht.S` | Reference `rm_decode_symbol` repeats O(256·128·MULT) work over 256 symbols ×128 points ×MULT → fold MULT repetitions into a 128-point soft vector, then apply a fast Walsh-Hadamard transform (O(128·7)) to obtain correlations for all 256 RM(1,7) symbols at once. `pqf_fht128` (len=1,2,4 scalar butterflies; len=8,16,32,64 RVV e32 vadd/vsub). Symbol=(i<<1)\|(h[i]<0); ties select the lowest symbol, matching the reference's strict > comparison. |

nss_hqc_core.c / code_layer.c are identical across 4 parameter sets (constants from params.h, N=29443/54493/122579/217901).

## Validation

- Ring-multiplication differential tests: bit-for-bit agreement in 60 runs (sparse weights 66/100/fully random).
- RM-decoding differential tests: bit-for-bit agreement in 2000 random codewords (symbol + reliability).
- See the evidence directory for complete KAT + 30×3 paired confirmation.
