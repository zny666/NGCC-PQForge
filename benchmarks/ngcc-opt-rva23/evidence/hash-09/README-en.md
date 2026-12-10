# Eijen (hash-09) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-09/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

The hot spot is `eijen_permutation`: 16 rounds of `eijen_columns` (MixQuad ARX over 8 independent 4-word columns) -> `eijen_sigma` (a 32-word permutation) -> `eijen_linear_layer` (per-column 4-word XOR mixing) -> `eijen_sigma`.

### Position-major layout

The 32-word state is packed by **position** rather than by column: `P_pos[col] = s[4*col+pos]`, i.e. four **e64 m2, vl=8** vectors (one lane per column). Loaded with `vlse64.v` (stride 32 bytes) and stored with `vsse64.v`. Then:

- **MixQuad is purely elementwise**: 15 vector instructions cover all 8 columns. The two column groups use different rotation and round constants (columns 0-3 use `(36,54,45,44,18,9)`+RC0, columns 4-7 use `(56,46,54,34,19,51)`+RC1), so it uses **`vror.vv` with a per-lane rotate-amount vector** and `vxor.vv` with a per-lane round-constant vector, rather than `vror.vi`.
- **The linear layer takes 7 instructions**: `x = P0^P1^P2^P3` (3), then each of the four vectors `^= x`.

### Key finding: sigma does not need m8

The first version placed P0..P3 at v8/v10/v12/v14, exploiting the fact that they alias the 32 lanes of m8 group v8, and did sigma with **one m8 `vrgather.vv`**, toggling `vsetvli` between m2 and m8. Measured end-to-end: only **1.15x**.

Analyzing the permutation showed that **sigma maps each position vector from exactly one other position vector** — `P0<-P2`, `P1<-P0`, `P2<-P1`, `P3<-P3` — with lane permutations `[5,6,7,0,1,2,3,4]`, identity, `[7,0,1,2,3,4,5,6]`, and `[4,5,6,7,0,1,2,3]` respectively. So sigma needs only **8-lane m2 gathers** and never has to widen to m8.

The kernel now **alternates two register banks** (v8/v10/v12/v14 and v16/v18/v20/v22): each sigma writes from the current bank into the other, which naturally satisfies K3's rule that **vrgather's vd must not overlap vs2 or vs1**. `P1<-P0` is the identity and degenerates to one `vmv.v.v`. Each sigma costs 3 gathers + 1 move, and the whole kernel stays **m2 vl=8 with zero vtype toggling and zero m8**.

The gain jumped from 1.15x to **2.54-2.60x**, confirming that m8 gather (~146 cycles/op (m4 ~43, m2 ~15) on K3, see the hash-30 evidence) and LMUL switching were the dominant costs.

Assembly entry: [asm/eijen.S](../../../../vendor/ngcc-opt-rva23/hash-09/asm/eijen.S), emitted by `asm/gen_eijen.py`, which parses sigma's source vectors and lane indices directly out of the reference `eijen_sigma` source rather than transcribing them by hand. Declared ISA requirements: `v`, `zvbb`.

## Parameters and integrated source

| Parameter | Integrated source |
| --- | --- |
| Eijen-256<br>Eijen-384<br>Eijen-512<br>Eijen-768<br>Eijen-1024 | [glue/eijen_ref.c](../../../../vendor/ngcc-opt-rva23/hash-09/glue/eijen_ref.c) |

All five parameters' reference `eijen_ref.c` files are **byte-identical** (matching md5), so one replacement serves all. The change is 9 lines: replace the `eijen_permutation` body with a `pqf_eijen_perm(state)` call plus an extern declaration. MixQuad, sigma, the linear layer, absorption/padding, and the hash API are all preserved verbatim.

## Verification

- Independent oracle (`tests/rva23/hash-09/oracle.c`): MixQuad/sigma/linear layer/16-round driver re-implemented from the reference, 300 random 32-word states bit-exact. Both the m8 and m2 versions passed.
- Full KAT passed for all 5 parameters; paired measurement includes per-sample correctness and deterministic public-output checks.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | Status | N |
| --- | ---: | --- | ---: |
| Eijen-256 | 2.586x | pass | 90 |
| Eijen-384 | 2.580x | pass | 90 |
| Eijen-512 | 2.596x | pass | 90 |
| Eijen-768 | 2.562x | pass | 90 |
| Eijen-1024 | 2.541x | pass | 90 |

Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`, alternating AB/BA. All clear the 2.5x threshold; none reaches the 3.5x target.

**Rejected version**: the m8-gather plus m2/m8 vtype-toggling variant measured 1.027-1.160x (below_target) and was superseded by the m2 dual-bank version. aarch64 reports 3.53x for the same candidate, partly from `eor3`/`xar` three-input fusion and the cheap `ext` cross-register swap, which RVV lacks.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
