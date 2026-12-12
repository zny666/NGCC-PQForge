# kex-07 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 2.58x | 90 |
| NEV_AKE_1024_769 | 2.38x | 90 |
| NEV_AKE_1024_769_C | 2.38x | 90 |
| NEV_AKE_2048_1409 | 3.08x | 90 |
| NEV_AKE_2048_769 | 2.98x | 90 |
| NEV_AKE_2048_769_C | 3.01x | 90 |
| NEV_AKE_512_1409 | 2.42x | 90 |
| NEV_AKE_512_769 | 2.13x | 90 |
| NEV_AKE_512_769_C | 2.09x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-07/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| NEV_AKE_1024_1409 | [auxfunc_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_1409_rvv.c)<br>[drng_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_1409_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_1024_769 | [auxfunc_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_rvv.c)<br>[drng_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_1024_769_C | [auxfunc_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_C_rvv.c)<br>[drng_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_C_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_2048_1409 | [auxfunc_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_1409_rvv.c)<br>[drng_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_1409_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_2048_769 | [auxfunc_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_rvv.c)<br>[drng_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_2048_769_C | [auxfunc_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_C_rvv.c)<br>[drng_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_C_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_512_1409 | [auxfunc_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_1409_rvv.c)<br>[drng_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_1409_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_512_769 | [auxfunc_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_rvv.c)<br>[drng_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_512_769_C | [auxfunc_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_C_rvv.c)<br>[drng_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_C_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 2.56x | 90 |
| NEV_AKE_1024_769 | 2.38x | 90 |
| NEV_AKE_1024_769_C | 2.38x | 90 |
| NEV_AKE_2048_1409 | 3.08x | 90 |
| NEV_AKE_2048_769 | 3.00x | 90 |
| NEV_AKE_2048_769_C | 3.00x | 90 |
| NEV_AKE_512_1409 | 2.43x | 90 |
| NEV_AKE_512_769 | 2.14x | 90 |
| NEV_AKE_512_769_C | 2.11x | 90 |
| Parameter | complete_protocol Mean speedup | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 2.56x | 90 |
| NEV_AKE_1024_769 | 2.38x | 90 |
| NEV_AKE_1024_769_C | 2.38x | 90 |
| NEV_AKE_2048_1409 | 3.08x | 90 |
| NEV_AKE_2048_769 | 3.00x | 90 |
| NEV_AKE_2048_769_C | 3.00x | 90 |
| NEV_AKE_512_1409 | 2.43x | 90 |
| NEV_AKE_512_769 | 2.14x | 90 |
| NEV_AKE_512_769_C | 2.11x | 90 |

Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## Second round: vectorising the polynomial Karatsuba base cases

With only hardware SM3 wired the gain was limited (1.56-1.90x end to end). perf
showed `mont_mul4` 27.3%, `mont_square4` 8.5%, `mont_double_mul4` 2.9%, `ntt`
17.6% and `invntt` 5.6% after that - about 62% in the polynomial layer.

`mont_mul4`/`mont_double_mul4`/`mont_square4` each loop over NTT_DIM **independent**
4-coefficient Karatsuba products, and coefficient plane j is contiguous in that
loop index (`a[j*NTT_DIM+i]`), so the instances vectorise with unit-stride loads
and no transpose.

[gen_poly07.py](../../../../vendor/ngcc-opt-rva23/kex-07/gen_poly07.py) generates
[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) and replaces only
those three bodies; the Toom-Cook composition, interpolation, sampling and
serialisation stay verbatim. `poly.c`/`ntt.c`/`reduce.h` are byte-identical across
all nine variants, with `PARAM_Q`/`NTT_DIM` from the workspace's own params.h.

Arithmetic stays SEW=16. The reference keeps `t[]` in int32, but every value is
provably in int16 range: `ntt()` barrett-reduces its output so |a| <= (q-1)/2 with
q <= 1409, and the largest intermediate `t5-t9-t12` <= 9q = 12681; products are
formed by the high/low pair rather than stored. Montgomery uses `lo=low16(x*y)`,
`hi=high16(x*y)`, `m=low16(lo*QINV)` and returns
`hi - high16(m*q) - (lo <u low16(m*q))`, bit-identical to the reference's
`(x*y - m*q)>>16` and its int16 truncation - nine vector instructions with no SEW
change inside.

Result: 1.80-3.06x end to end (previously 1.56-1.90x), 4/9 parameters pass, the
rest honestly recorded as below_target.

### Located but not yet ported

The new profile: `ntt` 27.8% + `invntt` 8.2% = 36%, hardware SM3 19.1% plus
`sm3_bit` 5.2%, `poly_tobytes` 5.5%, `poly_mont2_inverse` 4.8%. ntt.c splits the
NTT into four `#if` variants by PARAM_Q (641/769/1409/3329); steps 32/16/8 suit
contiguous in-block vectorisation while steps 4/2/1 need cross-block form (segment
or strided loads) to fill a vector group.

## Third round: vectorised NTT / inverse NTT

The profile after round two: `ntt` 27.8% + `invntt` 8.2% = 36%. All nine published
parameter sets take the PARAM_Q 769 (NTT_DIM=128) or 1409 (NTT_DIM=64) branch;
those two are structurally identical and differ only in NTT_DIM, the final scaling
f and the Barrett constants, so one vectorised implementation covers both. The 641
and 3329 branches are left verbatim.

[gen_ntt07.py](../../../../vendor/ngcc-opt-rva23/kex-07/gen_ntt07.py) generates
[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/ntt_rvv.c):

- For len >= 8 the butterflies vectorise contiguously over j inside a block (both
  halves contiguous, zeta as a scalar operand).
- For len 4/2/1 a block is narrower than a vector group, so those levels vectorise
  ACROSS blocks: for fixed j every block's operands are strided by 2*len and each
  block's zeta is a contiguous zetas entry (negative-stride load for the inverse).
  64/128/256 single-lane iterations become full-group ones.
- Montgomery is the same nine-instruction high/low pair as the polynomial layer,
  at SEW=16.
- Barrett widens to compute `((int32)v*a + round) >> S`, then `vnsrl` by 0
  reproduces the int16 truncation. S is 25 for q=1409 and 24 for q=769, with
  `round = 1<<(S-1)` and `v = ((1<<S)+q/2)/q`, matching each branch's constants
  exactly.

Per-parameter increment (90 samples/side, official `--qualify`): the six q=769
parameters gain **+13.3% to +19.6%**, the three q=1409 parameters +0.8% to +3.2%
(NTT_DIM=64 and a smaller NTT share of their flow). **9/9 positive, no
regressions.** End to end 2.11-3.08x, 4/9 pass, the rest honestly below_target.

