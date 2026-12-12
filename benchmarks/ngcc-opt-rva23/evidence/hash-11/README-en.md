# hash-11 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Garnet_1024 | 1.89x | 90 |
| Garnet_1024_DM4x4 | 1.87x | 90 |
| Garnet_512_Cap1024 | 2.07x | 90 |
| Garnet_512_Cap512 | 2.90x | 90 |
| Garnet_512_Cap640 | 2.86x | 90 |
| Garnet_512_Cap768 | 2.88x | 90 |
| Garnet_512_Cap896 | 2.87x | 90 |
| Garnet_768 | 2.40x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-11/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Coverage extension: seven parameter sets

Previously only `Garnet_512_Cap1024` was covered. This round adds the other seven:
the four capacity variants `Garnet_512_Cap512/640/768/896`, plus `Garnet_768`,
`Garnet_1024` and `Garnet_1024_DM4x4`.

**Extending the parameter list alone would not work.** `CryptHash_Garnet.c`
dispatches on `digest_len_bits` to `CryptHash_512/768/1024`, so replacing
`/Garnet_512.c` does **nothing** for the `Garnet_768`/`Garnet_1024` instances; the
four capacity variants likewise compile their own
`Garnet_512_512.c`/`_640`/`_768`/`_896`. Each instance needs its own source file
replaced.

**Verified item by item before reusing the existing asm kernels** (identical
across all seven source files):

| Check | Result |
|---|---|
| `STATE_4x4` | 16 everywhere |
| u128 layout | `garnet_u128_t` and `struct garnet_u128_t` are both `{uint64_t v[2]}`, the same contiguous 16-byte layout |
| `reduction_table_1_MC4` | `{0x0, 0x87}` everywhere (x^128+x^7+x^2+x+1) |
| subword | 16 x `aesround(out, state[i], round_key)` everywhere |
| mix_column indices | `col, col+4, col+8, col+12` everywhere |
| multiplier | `gf128_mul_alpha_aa_MC4` everywhere, circulant [2,3,1,1] |

So `pqf_garnet_subword` and `pqf_garnet_mixcol` transfer directly;
[gen_garnet.py](../../../../vendor/ngcc-opt-rva23/hash-11/gen_garnet.py) generates
six glue files replacing each variant's subword/mix_column bodies.
**`mix_diagonal` is untouched**: it uses a different polynomial
(x^128+x^29+x^15+x^2+1, the MD4 multiplier) so `pqf_garnet_mixcol` does not apply,
and vectorizing it was previously measured to drop 1.72x to 1.32x.

**Results**: full KAT 8/8 pass. The four capacity variants reach **2.72-2.77x,
all `pass`**; `Garnet_768` 2.22x, `Garnet_1024` 1.88x, `Garnet_1024_DM4x4` 1.89x
(`below_target`, real increments); `Garnet_512_Cap1024` 1.97x.

`Garnet_1024_DM4x4` passes its KAT - the Makefile notes its author vectors
disagree from 512 message bits with original expectations retained in the
alignment ledger, but no failure appeared in this run.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Garnet_1024<br>Garnet_1024_DM4x4 | [garnet_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_1024_rvv.c) |
| Garnet_512_Cap1024 | [garnet512cap1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet512cap1024_rvv.c) |
| Garnet_512_Cap512 | [garnet_512_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_512_rvv.c) |
| Garnet_512_Cap640 | [garnet_512_640_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_640_rvv.c) |
| Garnet_512_Cap768 | [garnet_512_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_768_rvv.c) |
| Garnet_512_Cap896 | [garnet_512_896_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_512_896_rvv.c) |
| Garnet_768 | [garnet_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-11/garnet_768_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Garnet_1024 | 1.89x | 90 |
| Garnet_1024_DM4x4 | 1.88x | 90 |
| Garnet_512_Cap1024 | 2.07x | 90 |
| Garnet_512_Cap512 | 2.90x | 90 |
| Garnet_512_Cap640 | 2.86x | 90 |
| Garnet_512_Cap768 | 2.88x | 90 |
| Garnet_512_Cap896 | 2.87x | 90 |
| Garnet_768 | 2.40x | 90 |
Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
