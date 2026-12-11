# VDOO (sign-33) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-33/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

VDOO is a multivariate quadratic signature. Keygen is 73% of the whole flow for vdoo_128 and 98% for vdoo_256/512. The hot spot is matrix multiply-add over the tower field GF(256)=GF(16)[X]/(X²+X+xy): the reference runs one `gf256_mul` Karatsuba scalar circuit (about 100 instructions) per element, behind a secret-dependent branch.

- **RVV bitsliced tower-field kernels** ([vdoo_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-33/vdoo_rvv.h)): vectorise the mask/shift/AND/XOR circuits for GF4/GF16/GF256 and redefine `gf16v_madd`, `gf256v_madd`, `gf256v_add`. No table lookup is used - `vrgather` costs tens of cycles on this core while the whole linear map is a couple of dozen ALU instructions, and the secret-indexed loads disappear with it.
- **SEW=8 with LMUL=4**: the circuits are bitwise and every shift stays inside its byte after masking, so e8 and e32 process the same bytes per iteration (128 at VLEN=256), but e8 avoids the per-call alignment test, word-count shift and partial-word tail. Measured faster (vdoo_128 13.0 ms/flow vs 15.8 for e32). LMUL=4 beat 1 and 2.
- **Tiled S-application in keygen** ([rvv_vdoo_keypair.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_vdoo_keypair.c)): the reference `apply_S_to_FT` is a monomials x rows x cols scalar triple loop (46M multiplies for vdoo_128, 407M for vdoo_256, 3.8G for vdoo_512). Transposing a tile of monomials into `panel[col][j]` turns each (row,col) into one vector madd covering the whole tile.
- **Shared hardware SM3**: `sm3_bit_compress` in auxfunc.c and drng.c delegates to [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh, the draft encodings K3 executes).
- `parallel_matrix_op.c`, `blas_comm.c`, `auxfunc.c`, `drng.c` and `vdoo_keypair.c` are byte-identical across the three parameters, so one set of glue files covers all of them through `default.replace`. Previously only vdoo_256 was adopted.

Assembly entries: [asm/gf256.S](../../../../vendor/ngcc-opt-rva23/sign-33/asm/gf256.S), [asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-33/asm/sm3.S). Declared ISA requirements: `v`, `zvksh`.

### Attempts measured and rejected

- **Vectorising `substitute_fixed_vars` on the sign path**: extracting the contiguous j dimension into a panel and doing vector madds was slower (vdoo_128 15.7 ms vs 10.5 ms). The reference's `if (c != 0)` skips a large fraction of zero coefficients - F is sparse - so dense vector work does more than sparse scalar work. Reverted.
- **Vectorising the S-application over rows instead of monomials**: S is already row-major in `row`, so no transpose is needed, but a batch is only M=70/95/195 rows wide versus 128 monomials. Measured 1.86x/2.31x against the tiled form's 1.95x/2.40x. Reverted.
- Secret-indexed table lookups (`vrgather` or scalar tables) would break constant-time behaviour and were not used.

## Parameters and integrated source

| Parameter | Source recipe |
| --- | --- |
| vdoo_128<br>vdoo_256<br>vdoo_512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-33/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-rva23/sign-33/glue/drng.c)<br>[rvv_blas_comm.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_blas_comm.c)<br>[rvv_parallel_matrix_op.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_parallel_matrix_op.c)<br>[rvv_vdoo_keypair.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_vdoo_keypair.c) |

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| vdoo_128 | 1.95x | 30 |
| vdoo_256 | 2.40x | 30 |
| vdoo_512 | 2.49x | 30 |
Confirmation run: `--qualify --samples 10 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, full KAT per parameter plus per-sample correctness and deterministic public-output checks. **10x3 samples rather than 30x3**: the vdoo_512 reference flow is about 104 s, so 30x3 on both sides would take hours of board time. N is recorded per parameter in the CSV.

Component gains: keygen 2.83x/2.45x/2.57x, sign 1.08x/1.01x/1.01x, verify 1.00x. Keygen dominates the flow and sign/verify do not touch the replaced madd paths, so the end-to-end gain is set by keygen. vdoo_128/256 are honestly recorded as below_target and vdoo_512 as pass.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
