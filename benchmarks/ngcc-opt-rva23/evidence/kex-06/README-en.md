# kex-06 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-06/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| MAMBA-NIKE-128<br>MAMBA-NIKE-192<br>MAMBA-NIKE-256<br>MAMBA-NIKE-384<br>MAMBA-NIKE-512 | [poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-06/poly_rvv.c) |

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| MAMBA-NIKE-128 | 8.35× | 15 |
| MAMBA-NIKE-192 | 9.82× | 15 |
| MAMBA-NIKE-256 | 8.15× | 15 |
| MAMBA-NIKE-384 | 6.37× | 15 |
| MAMBA-NIKE-512 | 6.75× | 15 |

End-to-end follows the repository convention for KEX: the per-sample sum of all
protocol operations (`complete_protocol`, `init_a`, `init_b`, `pass_1`,
`derive_a`, `derive_b`). All five parameters pass the full author KAT and reach
`target` (>= 3.5x) on the paired AB/BA run, cpu2, 3 batches x 5 samples.

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## Method

The reference `poly_convolution` computes the full integer product with a
recursive int64 Toom-Cook-4 and then folds modulo x^n+1. Because q = 2^13
divides 2^16, the overlay carries every intermediate modulo 2^16 in 16-bit
lanes and applies Toom-Cook exactly once:

- `pqf_nike_eval7` - seven evaluation points `inf, 2, 1, -1, 1/2, -1/2, 0`
  (the `1/2` points carry the usual factor 8), shift-and-add only, e16 m1.
- `pqf_nike_conv64_acc` - the seven point products are built from overlapping
  64x64 schoolbook blocks, e16 m4 `vmul.vx` + `vadd.vv`, so each point product
  is exact modulo 2^16.
- `pqf_nike_interp7` - interpolation over the 2k product indices, e16 m2.
  Toom's non-invertible divisions become `>>2` then multiply by 3^-1 = 43691,
  `>>1` then 9^-1 = 36409, and a plain multiply by 15^-1 = 61167. A single e16
  `vmul.vx` already keeps exactly the low 16 bits, so no widening is needed.
  The outputs accumulate into `out[i + j*k]`, which overlaps between j.
- fold: `r[i] = (prod[i] - prod[i+n]) & (q-1)`.

Bit budget: every `/2` costs one known bit, so after `/12`, `/18` and `/15` the
coefficients are still correct modulo 2^13 - exactly what the final mask needs.
No intermediate masking is required, because bits >= 13 never feed a right
shift. `tests/interp7_model.py` is an executable specification of this algebra
checked against an exact integer schoolbook; `tests/verify_conv.c` +
`tests/run_verify.sh` run the differential test on the board for all five
parameter sets (57 cases each: zero, all-max, all-one, impulse, alternating,
40 random q-domain and 12 random full-16-bit inputs, cross-checked against both
the reference Toom-4 and an independent schoolbook).

## Reproducibility defect found and fixed

The overlay as first committed (`0ba276643`) **did not link**: `poly_rvv.c`
declared and called `pqf_nike_interp7`, but no definition of that symbol existed
anywhere in the repository (`git log --all -S` confirms it was never defined).
The originally published 2.13-2.96x end-to-end figures therefore could not be
reproduced from the committed source, and a warning to that effect was carried
in this directory.

`pqf_nike_interp7` has now been written from the evaluation-point order actually
emitted by `pqf_nike_eval7`, verified as described above, and re-measured with
the full KAT and a paired `--qualify` run. The restored kernel is both
reproducible and substantially faster than the unreproducible original
(6.37-9.82x versus 2.13-2.96x end-to-end); the CSV rows for kex-06 have been
replaced accordingly. The warning is withdrawn.