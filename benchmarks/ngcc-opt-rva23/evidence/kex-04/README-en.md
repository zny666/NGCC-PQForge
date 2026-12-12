# kex-04 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| DKEX-128 | 1.74x | 90 |
| DKEX-256 | 1.71x | 90 |
| DKEX-512 | 1.95x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-04/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| DKEX-128<br>DKEX-256<br>DKEX-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/ntt_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/poly_rvv.c)<br>[polyvec_inline.c](../../../../vendor/ngcc-opt-rva23/kex-04/polyvec_inline.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| DKEX-128 | 1.74x | 90 |
| DKEX-256 | 1.70x | 90 |
| DKEX-512 | 1.95x | 90 |
Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.

## Second round: inlined reductions plus vectorised NTT/pointwise (overturns the earlier "limited RVV gain" conclusion)

Round one only wired hardware SM3 and reached 0.82-1.0x end to end; the previous
note attributed this to "the Dilithium NTT's serial carry chain limiting RVV gain
on K3". That judgement does not hold: the carry chain is avoided entirely by the
high/low product pair.

- **Inlined reductions** ([reduce_inline.h](../../../../vendor/ngcc-opt-rva23/kex-04/reduce_inline.h)):
  `reduce.h` defines `montgomery_reduce`/`reduce32`/`caddq`/`freeze` as namespaced
  **out-of-line exported functions**. In the DKEX-512 profile `montgomery_reduce`
  alone is 19.6% (plus `DKE_montgomery_reduce` 2.7%) while ntt/invntt/pointwise
  themselves total only 18% - much of the cost is the call. Including
  `dilithium/reduce.h` first lets its guard suppress redefinition, then the macros
  are overridden and the reference `ntt.c`/`poly.c`/`polyvec.c` spliced in, with
  the bodies copied expression for expression.
- **Nine-instruction Montgomery at SEW=32** ([ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/ntt_rvv.c)):
  `lo=low32(x*y)`, `hi=high32(x*y)`, `t=low32(lo*QINV)`, result
  `hi - high32(t*Q) - (lo <u low32(t*Q))`, bit-identical to the reference's
  `(x*y - t*Q)>>32` and its int32 truncation. **All e32: no 64-bit group, no SEW
  change, no serial carry chain.**
- **Cross-block vectorisation for short steps**: for len >= 16 the butterflies
  vectorise contiguously over j inside a block; for len 8/4/2/1 a block is
  narrower than a vector group, so those levels vectorise ACROSS blocks - for a
  fixed j every block's a/b operands are strided by 2*len and each block's zeta is
  a contiguous zetas entry (the inverse NTT uses a negative-stride load and
  negates). That turns 64/128/256 single-lane iterations into 8/8/8 full-group ones.
- **Pointwise and add** ([poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-04/poly_rvv.c)):
  `poly_pointwise_montgomery` (9.9%) and `poly_add` (4.0%) are straight 256-element
  loops, vectorised with the same Montgomery kernel and an e32 add. The reference
  `poly.c` is included by path so its own quoted includes resolve inside
  dilithium/ - the DKE top level has headers of the same name earlier on the
  include path.

Result: **1.74x/1.71x/1.95x** end to end (previously 0.82-1.0x), full KAT 3/3,
90 samples/side. Still below_target, recorded as such.

### Located but not yet ported

The new profile has Keccak-f1600 at 20.1% plus shake128_squeezeblocks 6.2%. DKEX's
Keccak is already the **named-variable constant-index** form (not kem-19's `%5`
loops), so kem-19's 16.8x unrolling gain does not apply here; what remains is fully
unrolling 24 rounds and folding the round constants, which is limited in scale.
`rej_uniform` 4.1% and `sm3_bit` 3.4% are also untouched.

