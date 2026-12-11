# COMPASS-KEM (kem-11) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-11/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

Previously only the shared hardware SM3 was wired (auxfunc.c/drng.c), giving 2.73-3.28x end to end. perf showed SM3 still at 55% after that: hardware compression 30% and the **software wrapper `sm3_bit` 25%**, with NTT/reduction another 24%. Both are addressed here.

- **XOF block templating** ([xof_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/xof_rvv.c)): `xof_absorb` requests XOF_BUFFER_SIZE=8192 bytes, i.e. 256 counter blocks per matrix entry, and `gen_matrix` runs K*K entries in both keygen and encaps. The reference rebuilds the entire 64-byte padded block for every counter (memset 64, memcpy of the message, the padding bit, a second memset, two big-endian length stores, 32 big-endian digest byte stores) while only four counter bytes actually change. The block is now **built once as a template**; each iteration patches the counter, resets the IV, compresses and emits the digest with word stores. Bit-aligned messages and messages whose counter plus padding exceed one block fall through to the reference in full; domain separation, counter order, truncation and the final normalize are unchanged.
- **Inlined reductions** ([reduce_inline.h](../../../../vendor/ngcc-opt-rva23/kem-11/reduce_inline.h)): `reduce.h` defines `montgomery_reduce`/`barrett_reduce` as namespaced **out-of-line exported functions**, so every fqmul in the NTT and every coefficient reduction in poly.c pays a call. Including `reduce.h` first lets its guard suppress redefinition, then the macros are overridden and the reference `ntt.c`/`poly.c` spliced in. The bodies are the reference's expression for expression, including the int16_t truncations.
- **RVV NTT / inverse NTT** ([ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/ntt_rvv.c), SEW=16): butterflies vectorise over j inside a block, contiguous in both halves, with the block's zeta as a scalar operand. Montgomery uses the 16-bit high/low product pair instead of widening: with `lo=low16(b*zeta)`, `hi=high16(b*zeta)`, `m=low16(lo*QINV)`, the result is `hi - high16(m*q) - (lo < low16(m*q))`, bit-identical to the reference's `(b*zeta - m*q)>>16` and its int16 truncations - nine vector instructions with no SEW change inside the butterfly. Barrett widens to compute `((int32)v*a + 2^25)>>26`, then `vnsrl` by 0 reproduces the int16 truncation. q=3329 keeps the reference's lazy forward butterflies and sum-only inverse reduction; q=7681 reduces both, matching the reference's two `#if` branches.
- The reference translation unit is retained verbatim (renamed), so the zetas tables, basemul and every sampling boundary remain the submission's.

Assembly entry: [asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-11/asm/sm3.S). Declared ISA requirements: `v`, `zvksh`.

### Porting note

`ntt.h` maps `ntt`/`invntt`/`zetas`/`basemul` through `COMPASS_KEM_NAMESPACE`. It must be included first (its guard stops the reference `ntt.c` from redefining those macros), then the reference definitions renamed, then the mapping restored for the replacements. Otherwise the replacement lands on an unnamespaced symbol and becomes dead code: KATs still pass but nothing gets faster.

## Parameters and integrated source

| Parameter | Source recipe |
| --- | --- |
| COMPASS-KEM-128<br>COMPASS-KEM-256<br>COMPASS-KEM-384<br>COMPASS-KEM-512 | [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/drng_rvv.c)<br>[ntt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/ntt_rvv.c)<br>[poly_inline.c](../../../../vendor/ngcc-opt-rva23/kem-11/poly_inline.c)<br>[xof_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-11/xof_rvv.c) |

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| COMPASS-KEM-128 | 5.16x | 90 |
| COMPASS-KEM-256 | 5.41x | 90 |
| COMPASS-KEM-384 | 4.78x | 90 |
| COMPASS-KEM-512 | 4.90x | 90 |
Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, full KAT per parameter plus per-sample correctness and deterministic public-output checks. 4/4 parameters reach target.

Component gains (keygen / encaps / decaps): 128 = 5.25x/5.03x/4.90x, 256 = 5.45x/5.33x/5.23x, 384 = 4.96x/4.75x/4.56x, 512 = 5.07x/4.97x/4.80x. The increment over the previously adopted implementation (hardware SM3 only) is 1.37-1.65x.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
