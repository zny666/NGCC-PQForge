# sign-13 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-13/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## What changed

The previous round hardware-accelerated only single-block AES encryption; profiling showed the bottleneck was elsewhere. This round opens it layer by layer:

- **Carry-less multiply (zbc).** `REF_CLMUL64` in `block_impl.h` is a **bit-serial 64-iteration** shift/mask/xor loop. Its only users are `clmul_block_clmul_ll/lh/hl/hh`; `poly128_mul` calls three, `poly512_mul` nine, and `qs_gf137_mul_constraint` issues 137x137 `quicksilver_mul` calls per constraint. Replacing it with `clmul`/`clmulh` took that function from **53.70% to 3.56%** of the GreatWall128f profile.
- **Field multiply and reduction.** `ref_gf_mul` was a bit-serial schoolbook multiply plus a bit-serial reduction over GF(2^128/137/263/197/521). It is now a clmul schoolbook plus **two word-wise folds**: every field satisfies `2*max(taps) < degree` (128:7, 137:21, 197:21, 263:93, 521:32), so the second fold necessarily clears the high part. Differential-verified on **125,000 cases** (5 fields x 20,000 random products + 5,000 squarings).
- **AES key expansion (zvkned).** After the two layers above, `rijndael_key_expand` accounted for **30.46%**. At `SECURITY_PARAM==128` the schedule is exactly AES-128 (nb=4, nk=4, nr=10), so `vaeskf1.vi` produces one round key per instruction ([asm/aes_keyexpand.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/aes_keyexpand.S)); **200/200 random keys match the software expansion byte for byte**. Rijndael-192/256 (nb=6/8) cannot use zvkned and instead get a word-level `sub_word` plus 32-bit xors; the IV counter add moves from per-byte to big-endian word level.
- **Single-bit QuickSilver specialisation.** In all four `qs_gfN_mul_constraint` loops both operands come from `quicksilver_combine_1_bit`, so `.value` is only ever the field element 0 or 1. The reference performs **two** field multiplies per bit pair. Over GF(2), `(x.value+x.mac)(y.value+y.mac) = x.mac*y.mac + x.value*y.mac + y.value*x.mac + x.value*y.value`; the last three terms are conditional xors and `mac0` is already `x.mac*y.mac`, so **one field multiply per pair suffices**. The bits are taken from `x->bit[i].value`/`y->bit[j].value` - exactly what `combine_1_bit` consumed - making the result bit-identical for every input. The verifier path never reads `.value` and is untouched. Identity differential-verified on **320,000 cases** (4 security levels x 20,000 x 4 bit combinations).
- **SM3.** The shared kernel [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (K3-executable draft `vsm3c`/`vsm3me` encodings) replaces the software `sm3_bit_compress` in `auxfunc.c` and `drng.c`.

### Reaching headers that cannot be replaced

`block.h`/`block_impl.h` are headers, so they are absent from the replaceable `.c` source listing, and `-Isrc/<label>` precedes the overlay include directory. Macro overrides also cannot reach call sites **already expanded** inside the header (`block137_pow_bin`, `block137_mersenne_inverse*`). [gen_block13.py](../../../../vendor/ngcc-opt-rva23/sign-13/gen_block13.py) therefore reproduces both headers verbatim from the pinned reference with exactly three changes: renamed guards, `REF_CLMUL64`, and `ref_gf_mul`; a diff confirms nothing else moved. All eight parameters share byte-identical `block.h`, `block_impl.h`, `owf_proof.c`, `auxfunc.c` and `drng.c`, so one generated pair plus one splice covers them all.

`block_impl.c` is deliberately left unwrapped: its `extern inline` instantiations must keep matching the reference definitions. Unwrapped translation units use the reference external definitions, wrapped ones the hardware inline definitions; both compute the same result.

## Adopted parameters and source recipes

| Parameter | Source recipe |
| --- | --- |
| GreatWall128f<br>GreatWall128s<br>GreatWall192f<br>GreatWall192s<br>GreatWall256f<br>GreatWall256s<br>GreatWall512f<br>GreatWall512s | [clmul_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-13/clmul_rvv.h) · [block_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-13/block_rvv.h) · [block_impl_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-13/block_impl_rvv.h) · [owf_proof_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-13/owf_proof_rvv.c) · [aes_impl_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-13/aes_impl_rvv.c) · [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-13/glue/auxfunc.c) · [glue/drng.c](../../../../vendor/ngcc-opt-rva23/sign-13/glue/drng.c) |

Generators: [gen_block13.py](../../../../vendor/ngcc-opt-rva23/sign-13/gen_block13.py) (the two headers) and [gen_owf13.py](../../../../vendor/ngcc-opt-rva23/sign-13/gen_owf13.py) (the `owf_proof.c` splice: one helper inserted, four call sites changed). Fifteen three-line wrapper `.c` files pull the generated headers into the remaining translation units.

Assembly entry points: [asm/aes.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/aes.S), [asm/aes_keyexpand.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/aes_keyexpand.S), [asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/sm3.S). Declared ISA requirements: `v`, `zbc`, `zvkned`, `zvksh`. Build warnings: 0.

## Results

End-to-end mean speedup per parameter against the same-platform reference baseline (the ratio of the sums of operation means; per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)):

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| GreatWall128f | 21.33x | 90 |
| GreatWall128s | 20.60x | 90 |
| GreatWall192f | 14.78x | 90 |
| GreatWall192s | 21.02x | 90 |
| GreatWall256f | 17.39x | 90 |
| GreatWall256s | 25.56x | 90 |
| GreatWall512f | 5.71x | 90 |
| GreatWall512s | 3.68x | 90 |

Run with `--qualify --samples 30 --batches 3 --workers 1 --cpu 2`, alternating baseline/optimized by batch: **8/8 `target`**, full KAT 8/8 PASS. Source-specific optimization notes are available in the paired Chinese document. Raw samples and machine-readable build/run records remain in the external evidence cache.

## Coverage extension and exclusion

**`GreatWall512f` and `GreatWall512s` are re-included (+2 modules).** With only single-block AES replaced they measured **1.01x / 1.00x** and were excluded under the rule that parameters with no gain are not counted as adopted coverage. Opening the real bottleneck (bit-serial clmul and GF reduction) brings them to **5.71x / 3.68x**, both above the 3.5x target, so the declaration and publication are restored. The 512 level gains less than 128/192/256 because SM3 and `poly512_mul` take a larger share there, and both are already near their lower bound.

**Not adopted:** `aes_round_function_portable` stays scalar (the OWF needs the `after_sbox` intermediate state, which a single zvkned round instruction does not expose); Rijndael-192/256 block encryption cannot use zvkned; the 521x521 convolution in `qs_gf521_mul_constraint` could use Karatsuba but requires a recursive restructure over 256-byte `quicksilver_vec_deg2` values with O(n log n) scratch, not attempted this round.

**Memory profiles pending refresh:** the optimized modules changed and two parameters were added, so the published sign-13 memory rows (six parameters) still describe the previous AES-only implementation and need re-collection once board time is available.
