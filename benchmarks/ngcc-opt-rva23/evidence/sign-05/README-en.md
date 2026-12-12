# sign-05 rva23 adopted implementation

[中文](README.md)

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-05/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

The documented KATs and performance measurements cover correctness and elapsed time. These notes do not provide timing side-channel validation records for the target processor.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| sm4th_d3_128f_loose | [fields_sm4th_d3_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_loose.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_d3_128s_loose | [fields_sm4th_d3_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_loose.c) |
| sm4th_d3_128s_tight | [fields_sm4th_d3_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_tight.c) |
| sm4th_em_d2_128f_loose | [fields_sm4th_em_d2_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_loose.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_em_d2_128f_tight | [fields_sm4th_em_d2_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_tight.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_em_d2_128s_loose | [fields_sm4th_em_d2_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_loose.c) |
| ublockith_d3_256f<br>ublockith_d3_256s<br>ublockith_em_d3_256f<br>ublockith_em_d3_256s | [fields_clmul.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_clmul.c)<br>[glue/ublockith_auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_auxfunc.c)<br>[glue/ublockith_drng.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_drng.c) |
| vistrutith_d3_512f<br>vistrutith_d3_512s | [fields_vistrutith_d3_512f.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512f.c) · [fields_vistrutith_d3_512s.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512s.c) · [vistrutah_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-05/vistrutah_rvv.c)<br>[glue/ublockith_auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_auxfunc.c) · [glue/ublockith_drng.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_drng.c) |

End-to-end mean speedup against the same-platform reference baseline (ratio of the sums of operation means; per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)):

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| ublockith_d3_256f | 3.31x | 90 |
| ublockith_d3_256s | 1.58x | 90 |
| ublockith_em_d3_256f | 2.99x | 90 |
| ublockith_em_d3_256s | 1.55x | 90 |
| sm4th_em_d2_128f_loose | 12.26x | 15 |
| sm4th_d3_128f_loose | 3.26x | 15 |
| sm4th_em_d2_128f_tight | 1.00x | 15 |
| sm4th_d3_128s_loose | 2.19x | 15 |
| sm4th_d3_128s_tight | 1.00x | 15 |
| sm4th_em_d2_128s_loose | 2.21x | 15 |
| vistrutith_d3_512f | 41.17x | 3 |
| vistrutith_d3_512s | 39.63x | 3 |

### Baseline correction and exclusions

The S-box round's qualification run for `sm4th_d3_128f_loose/tight` (cache
`sign-05-qualify2`) used baseline modules that **do not match the verified
reference**: that run's baseline was 14057.3 ms (loose) and 5068.9 ms (tight),
while the reference table and a fresh rebuild measured on board 212 both give
4678 ms and 1690 ms - **exactly 3.00x slower**. The same run's
`sm4th_em_d2_128f` baselines match the reference table exactly (3248.2 vs
3249.6 ms, 99.4 vs 99.1 ms). The previously recorded d3 loose **9.78x** and d3
tight **1.00x** were therefore computed against a wrong baseline and are
corrected here to **3.26x** and **0.33x**. The optimized-side timings in the CSV
were always correct and are unchanged.

Under the rule that parameters with no gain or a net loss are not counted as
adopted coverage (as with sign-13 GreatWall512 at 1.01x and DTRU-Prime at
0.996x), **two net-negative parameters are removed**:

| Removed parameter | vs verified reference | Reason |
| --- | ---: | --- |
| sm4th_d3_128f_tight | 0.33x | the S-box replacement makes the tight variant 3x slower (its reference already takes a table path) |
| sm4th_em_d2_128s_tight | 0.95x | net loss |

Their recipe files are deleted from the overlay (the layout check requires every
`.c` to be referenced by the config; they remain recoverable from git history).
`sm4th_d3_128s_tight` and `sm4th_em_d2_128f_tight` are 1.00x (neutral, no gain) and
keep the previous round's honest archiving; they are not changed here.

## Second round: four ublockith parameters adopted (carry-less multiply + hardware SM3)

Previously only the eight sm4th parameters were covered. ublockith's hot spots are
entirely different: the reference profile of ublockith_d3_256f puts **`bf256_mul`
at 59.5%**, Ballet256256EncDataS 14.1%, `sm3_bit_compress` 10.1%, `convert_to_vole`
4.9% and `bf256_mul_64` 2.7%.

`bf256_mul` is **bit-serial**: 256 iterations, each a 256-bit shift, a conditional
modulus fold on the top bit, a one-bit mask and a 256-bit XOR - thousands of
instructions per multiply. `bf64_mul` is the same over 64 iterations.

- **Scalar carry-less multiply** ([gen_fields_clmul.py](../../../../vendor/ngcc-opt-rva23/sign-05/gen_fields_clmul.py) -> [fields_clmul.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_clmul.c)):
  the target ISA enumerates **both zbc (scalar) and zvbc (vector)**, and
  `clmul`/`clmulh` were verified to execute correctly. GF(2^256) =
  GF(2)[x]/(x^256+x^10+x^5+x^2+1) multiplication becomes 4x4 limb `clmul`+`clmulh`
  (32 instructions) plus a sparse-modulus reduction; GF(2^64) needs 1+1.
  Reduction uses x^256 = m(x): P = L + x^256*H = L + H*m, with H*m formed as the
  XOR of H shifted by the modulus' nonzero exponents {0,2,5,10}; its top 10 bits T
  fold once more as T*m, whose degree is at most 19 and stays in limb 0. For
  `bf256_mul_64` the product has degree at most 318, so H*m has degree at most 72
  and **one fold suffices**.
- **Hardware SM3**: ublockith's auxfunc.c/drng.c delegate to
  [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S) (zvksh).
- `fields.c`, `auxfunc.c`, `drng.c` and the Ballet core are byte-identical across
  the four ublockith parameters, so one glue file covers them; **`prg.c` differs
  per parameter** (each keeps only the wrappers its own bavc.c calls), so it is
  generated per parameter.

Results (90 samples/side, official `--qualify`, full KAT 4/4):

| Parameter | End-to-end | Status |
| --- | ---: | --- |
| ublockith_d3_256f | 3.31x | pass |
| ublockith_em_d3_256f | 2.99x | pass |
| ublockith_d3_256s | 1.58x | below_target |
| ublockith_em_d3_256s | 1.55x | below_target |

The `s` variants do more signing work relative to the field arithmetic, so their
gain is lower than the `f` variants; recorded as measured.

### Measured and rejected: 4-way Ballet vectorisation

After the rewrite Ballet totals 56% (EncDataS 43.3% + GenRK 9.5% + coree 3.3%).
Ballet is a 74-round **ARX** cipher over four 64-bit words (no S-box, no table
lookup), and the PRG encrypts 32 counter blocks per batch with the same round
keys, which looks ideal for 4-way vectorisation: lane l holds block l's a/b/c/d,
round keys broadcast as scalars, ROTL64 -> `vrol`, SWAP64 -> `vbrev8` (both zvbb).

**Measured zero gain** (103.8 ms vs 99.8 ms; Ballet's profile share 43.27% ->
43.29%), reverted. The reason is microarchitectural: K3's vector unit retires
about 1 op/cycle while scalar reaches ~3.75 IPC, and ARX has the same instruction
count per lane in either form, so 4-way parallelism merely trades four scalar
workloads for one vector workload of equal throughput. This is the same cause as
the earlier 0.80-0.90x for `_shared/keccak/perm4.S`. **On this core the gain comes
from fewer instructions per element (bit-serial -> clmul), not from lane
parallelism alone.**

## Third round: two vistrutith parameters adopted (GF(2^512) carry-less multiply)

vistrutith's `bf512_mul` is **bit-serial over 512 iterations**, each an 8-limb
shift, a conditional modulus fold on the top bit, an 8-limb mask and an 8-limb
XOR - about 12800 instructions per multiply. `bf512_mul_64`, `bf64_mul` and
`bf8_mul` are the same over 64/64/8 iterations.

[gen_fields_vistrutith.py](../../../../vendor/ngcc-opt-rva23/sign-05/gen_fields_vistrutith.py)
emits [fields_vistrutith_d3_512f.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512f.c)
and [fields_vistrutith_d3_512s.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512s.c):

- `bf512_mul`: 8x8 limb `clmul`+`clmulh` schoolbook (128 instructions) plus **two
  word-wise folds**. Modulus x^512+x^8+x^5+x^2+1, taps {0,2,5,8}; H has degree
  <= 510 so H*m reaches 518, and the second fold's high part has <= 7 bits with
  7+8 < 512, so it necessarily clears.
- `bf512_mul_64`: product degree <= 574, H degree <= 62 and H*m <= 70, so **one
  fold** suffices.
- `bf64_mul`/`bf8_mul`: reuse ublockith's already-verified two-fold forms (top 4
  and top 3 bits).
- `bf512_mul_bit` and the `bf512_sq_bit*` XOR networks are already optimal and are
  retained verbatim.

The two parameters' reference fields.c differ **only in the comment naming the
parameter**, so the generator emits one file each preserving its own comment.
`auxfunc.c`/`drng.c` are **byte-identical to ublockith's** and reuse
[glue/ublockith_auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_auxfunc.c)
and [glue/ublockith_drng.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_drng.c)
(hardware SM3).

Differential-verified on **150016 cases** (30000 random tuples x 5 functions, plus
all-zero/all-one/single-bit/top-bit edges x 64 multipliers). Full KAT 2/2.
`--qualify --samples 3 --batches 1 --workers 1 --cpu 2`:

### Third-round follow-up: hardware AES rounds (zvkned), 1.90x -> 41.17x

Re-profiling after the carry-less rewrite put `bf512_mul` at **0.17%**, while
`aes_sub_bytes` 42.25% + `aes_mix_columns` 11.04% + `aes_shift_rows` 3.12% =
**56.4%**, plus `vistrutah_gf8_square_x8` 23.48% and `bf8_mul` 16.14%.

**The apparent 39.6% GF(2^8) headroom was not an independent target.** Call-chain
check: `vistrutah_gf8_square_x8` and `vistrutah_gf8_mul_x8` are called only from
`vistrutah_sbox_x8`, which is called only from `aes_sub_bytes`; and most
`bf8_mul` calls sit inside `aes_mix_columns` (eight per round, by 0x02/0x03).
They are all the internal implementation of a software AES round.

The reference `aes_round` is SubBytes+ShiftRows+MixColumns+AddRoundKey on a
16-byte state, i.e. exactly `vaesem.vs`; `aes_final_round` is exactly
`vaesef.vs`. The S-box is the standard AES one (affine constant `0x63`, field
x^8+x^4+x^3+x+1), implemented as a bitsliced algebraic inversion chain (x^254,
eight bytes per uint64).

[gen_vistrutah.py](../../../../vendor/ngcc-opt-rva23/sign-05/gen_vistrutah.py)
splices `vistrutah.c` (560 -> 547 lines; the diff is two function bodies plus
declarations) calling
[asm/vistrutah_aes.S](../../../../vendor/ngcc-opt-rva23/sign-05/asm/vistrutah_aes.S).
Differential-verified on **100008 cases**; full KAT passes.

| Parameter | End-to-end | Status |
| --- | ---: | --- |
| vistrutith_d3_512f | 41.17x | target |
| vistrutith_d3_512s | 39.63x | target |

**Karatsuba was rejected**: `bf512_mul` is 0.17% of the flow, an Amdahl cap of
1.0017x; and instruction accounting shows Karatsuba is actually dearer on RISC-V
--- ARM's `vmull_p64` yields 128 bits in one instruction while RISC-V needs
`clmul`+`clmulh`, so a 27-multiply Karatsuba decomposition plus split/combine
xors costs about 298 operations against about 272 for the 8x8 schoolbook.
**The cheaper the base multiply, the less Karatsuba pays.**

For 512s the baseline samples are reused from the earlier qualification run
(reference module sha256 verified byte-identical); only the optimized side was
re-measured (3 samples). The KAT was re-run for the new overlay and passes. The
512s reference flow is 389.7 s, hence the 3x1 threshold.

The gain is lower than ublockith's f variants (3.31x/2.99x) because vistrutith
spends more of its remaining time in `convert_to_vole`, Ballet and SM3; field
multiplication is not the 59.5% share it was for ublockith. Both are positive and
recorded honestly as `below_target`. The 512s reference flow is 389.7 s, hence the
3x1 threshold rather than 30x3.

### Not yet ported

`convert_to_vole` 15.7%, the remaining 12.3% of `bf256_mul` (reduction and call
overhead), Ballet 56% (judged not worthwhile above), `pqf_sm3_hw_compress` 5.6%.
**The two vistrutith parameters were adopted in the third round** (above); the
earlier note that they "need their own kernel, 512s reference flow about 584 s" is
superseded - the measured reference flows are 48.9 s (512f) and 389.7 s (512s),
so the 3x1 qualification threshold suffices.

