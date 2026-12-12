# kem-19 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 3.66x | 90 |
| Lore-SHAKE-L2 | 6.08x | 90 |
| Lore-SHAKE-L3 | 6.39x | 90 |
| Lore-SHAKE-L4 | 4.35x | 90 |
| Lore-SM3-L1 | 2.33x | 90 |
| Lore-SM3-L2 | 4.57x | 90 |
| Lore-SM3-L3 | 4.66x | 90 |
| Lore-SM3-L4 | 3.69x | 90 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-19/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| Lore-SHAKE-L1 | [auxfunc_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L1_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L1_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L2 | [auxfunc_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L2_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L2_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L3 | [auxfunc_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L3_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L3_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L4 | [auxfunc_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L4_rvv.c)<br>[drng_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L4_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SM3-L1 | [auxfunc_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L1_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L1_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |
| Lore-SM3-L2 | [auxfunc_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L2_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L2_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |
| Lore-SM3-L3 | [auxfunc_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L3_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L3_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |
| Lore-SM3-L4 | [auxfunc_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L4_rvv.c)<br>[drng_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L4_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 3.65x | 90 |
| Lore-SHAKE-L2 | 6.10x | 90 |
| Lore-SHAKE-L3 | 6.38x | 90 |
| Lore-SHAKE-L4 | 4.35x | 90 |
| Lore-SM3-L1 | 2.33x | 90 |
| Lore-SM3-L2 | 4.56x | 90 |
| Lore-SM3-L3 | 4.66x | 90 |
| Lore-SM3-L4 | 3.67x | 90 |
## Second round: constant-index unrolled Keccak-f1600 for Lore-SHAKE

Round one only wired SM3, which does **nothing for the four Lore-SHAKE
parameters** (1.00-1.02x) because they use SHAKE, not SM3. perf put
`keccak_permute` at **53.2%** of Lore-SHAKE-L1's runtime.

The cause is compilation, not the algorithm: the reference `keccak_permute`
computes `(x+4)%5`, `(x+1)%5` and `(2*x+3*y)%5` inside its innermost loops, and
gcc -O2 does not unroll them, so every lane access pays a multiply-shift modulo.
Measured **786 cycles/round**, against ~48 for a constant-index scalar
implementation.

[gen_keccak19.py](../../../../vendor/ngcc-opt-rva23/kem-19/gen_keccak19.py)
generates [keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c):
all 24 rounds unrolled with **every index, every rho rotation and every round
constant folded at generation time**, emitted as straight-line code over the
25-word state so gcc can keep it in registers. The permutation is still
standard Keccak-f1600 (theta/rho/pi/chi/iota) with the reference's RC and rho
tables.

Microbenchmark: reference 18580 cycles/permutation -> optimized 1106,
**16.80x** (46 cycles/round). Differential: 1026 cases (1000 random 25-word
states, all-zero, 25 single-bit states), bit-exact -
[tests/verify_f1600.c](../../../../tests/rva23/kem-19/verify_f1600.c).

[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)
replaces only the body of `keccak_permute` with one kernel call; absorb,
squeeze, padding and every caller are verbatim. The four SHAKE parameters share
one identical `fips202.c` (matching md5). The four Lore-SM3 parameters have no
`fips202.c` and are unaffected. Full author KAT 8/8 pass; paired `--qualify`
on cpu2, 90 samples per side. Lore-SHAKE-L1 reaches `pass` at 2.87x; L2/L3
1.46-1.48x and L4 1.29x remain `below_target` because the polynomial work
outgrows Keccak's share at higher levels.

**Note**: hash-15's `pqf_f1600` cannot be reused - Litchi/Laurus use a custom
Keccak variant (iota first, chi in algebraic normal form, theta with a
`theta[5][5]` rotation table), not standard Keccak-f1600, and the differential
fails immediately. `_shared/keccak/perm4.S` is standard Keccak but 4-way
parallel, already measured at 0.80-0.90x (K3's 1 op/cycle vector throughput
cannot beat ~3.75 IPC scalar), so the constant-index scalar route is used here.

## Third round: vectorising the Toom-Cook base case karatsuba_simple

After SM3 and Keccak were wired, perf put **79.65% of Lore-SHAKE-L3 in
`karatsuba_simple`**, the base-case multiplication of the 4-way Toom-Cook. It is
nine int16 multiply-accumulates whose inner j loop spans
`KARATSUBA_N/4 = LORE_N/16 = 32` contiguous elements - exactly one e16m2 group
at VLEN=256.

`OVERFLOWING_MUL(X,Y)` is `(int16_t)((int32_t)X*Y)`, a wrapping 16-bit multiply,
so `vmul.vx` reproduces it bit for bit, and the accumulator additions wrap at
int16 too. [gen_toomcook.py](../../../../vendor/ngcc-opt-rva23/kem-19/gen_toomcook.py)
generates [toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)
and replaces **only that inner loop**: the a-side sums (acc1+acc2, acc1+acc3,
...) are invariant in j and hoisted out; the four b segments and five derived
sums are vector loads/adds; each of the nine multiply-accumulates is one
load + vmul.vx + vadd + store.

Everything else - the evaluation points, the seven sub-multiplications, the
interpolation with its int64 shifts, and `poly_mul_acc`'s reduction - is the
reference verbatim. `toomcook.c` is byte-identical across all eight parameters,
so one glue file covers them.

Increment over the previously adopted implementation: SHAKE-L2 3.38x, L3 3.55x,
L4 3.37x; SM3-L2 2.71x, L3 2.96x, L4 2.73x. Both L1 parameters are essentially
unchanged (0.99x) because their flow is dominated by Keccak/SM3 and karatsuba is
a small share. End to end, 6/8 parameters reach target, SHAKE-L1 is pass, and
SM3-L1 is honestly recorded as below_target. Full author KAT 8/8 pass; paired
`--qualify` on cpu2, 90 samples per side.

### Remaining points located but not yet ported

The new L3 profile: `karatsuba_simple` 26.1% (the rest being its four correction
loops and memsets), `basemul4` 22.8%, Keccak 9.4% plus squeeze 7.0%, `ntt` 6.5%.
Lore's `montgomery_reduce` uses q=257 / QINV=-255 and can take the same
nine-instruction high/low product form as kem-11; `barrett_reduce` is two
`(t&0xFF)-(t>>8)` folds, six e16 instructions. `basemul4` handles only four
coefficients per call, so it needs vectorising across instances (the caller
`poly_mul_ntt` keeps them contiguous with stride 4) with int32 accumulation to
preserve the reference's `c[7]` semantics.

## Fourth round: poly_sparse_mul_modt sparse multiply-accumulate (per-parameter)

In the new profile of both L1 parameters `poly_sparse_mul_modt` is the top symbol
(32.5% of Lore-SHAKE-L1, 23.7% of Lore-SM3-L1). For each nonzero term it does
`c_tmp[degree+j] += a_dense[j]*value` - a shifted multiply-accumulate of one
contiguous vector.

The key observation: the reference ends with
`(c_tmp[j] - c_tmp[N+j]) & (LORE_T-1)`, and `LORE_T` is 2 or 4, which divides
2^16. **Wrapping int16 accumulation therefore gives bit-identical output to exact
int32 accumulation** while halving the accumulator's footprint and traffic. The
function is bound by that traffic, not by the multiply - a widening int32 version
(`vwmul` plus e32 accumulation) measured neutral. `c_tmp` and `coeffs` are typed
arrays, so every access is aligned by construction and no head/tail is needed.

[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c) replaces only
this symbol; the reference `poly.c` is retained verbatim (renamed and spliced in),
so the other functions, the CRT helpers and the per-level `LORE_N`/`LORE_T` come
from the workspace's own parameter directory.

Measured per parameter (90 samples/side, official `--qualify`): SHAKE-L1 **+8.1%**,
SM3-L1 **+6.5%**, SM3-L2 +3.4%, SM3-L3 +1.0%; SHAKE-L2/L3/L4 neutral (within
0.2%); **SM3-L4 -2.3%**. It is therefore wired only for SHAKE-L1 and SM3-L1/L2/L3,
with the reference `poly.c` kept for the others - adoption is per parameter, not
per candidate, so a regression is never counted as coverage.

## Fifth round: basemul4 across instances

The profile after round four: `basemul4` 22.8%, `karatsuba_simple` 26.1% (the rest
being its correction loops and memsets), Keccak 9.4% plus squeeze 7.0%, `ntt` 6.5%.

`poly_mul_ntt` calls `basemul4` 128 times (64 iterations x two halves), and
**instance m's coefficients sit at offset 4*m**, so the four coefficient planes are
strided by 8 bytes and the instances vectorise with strided loads, no transpose.
Instance m's zeta is `zetas[64+m/2]` negated for odd m, expanded once into a
128-entry table so each chunk loads it contiguously.

[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c): Montgomery
is the same nine-instruction high/low pair as the polynomial layer (q=257,
QINV=-255), bit-identical to the reference's int64 expression and its int32/int16
truncations. The reference accumulates `c[7]` in int32 because a sum of four fqmul
results is not guaranteed to fit int16 for arbitrary inputs, so the diagonals
accumulate with **widening `vwadd.wv` into e32** and only the outputs narrow.

LORE_N=512 (L1/L2/L3, six parameters) uses basemul4; **L4 is N=768/basemul6 and
keeps the reference `poly_mul_ntt`**.

Result: SHAKE-L1 moves from pass to **target**, 7/8 parameters at target.

| Parameter | Round four | Round five |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 3.09x | 3.65x |
| Lore-SHAKE-L2 | 5.02x | 6.10x |
| Lore-SHAKE-L3 | 5.16x | 6.38x |
| Lore-SM3-L1 | 2.14x | 2.33x |
| Lore-SM3-L2 | 3.98x | 4.56x |
| Lore-SM3-L3 | 4.00x | 4.66x |

The two L4 parameters do not take this round's kernel; their change is within
measurement noise.

