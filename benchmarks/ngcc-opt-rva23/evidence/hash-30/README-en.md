# ZC-DM (hash-30) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-30/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

The hot spot is the ZuD permutation `ZuD1280_plain_Permute_*` / `ZuD1536_plain_Permute_*`, each round running **iota -> chi -> rho -> theta -> rho**. Two state sizes: 1280 is 5x4 = 20 lanes, 1536 is 3x8 = 24 lanes.

### Rejected route: RVV m8 gather

The first version was vectorized: chi and the theta parity are both stride-C cycles, so shifted copies came from `vrgather.vv`, and rho was one gather plus one `vror.vv` — only about 31 vector instructions per round. **Measured end-to-end 0.05x (1280) / 0.52x (1536), a severe loss**; the permutation microbenchmark gave 7206 ns against the reference's 5266 ns. The cause is that **m8 `vrgather.vv` costs roughly 146 cycles/op (m4 ~43, m2 ~15; cost scales with LMUL, not vl) on K3**: few instructions, but each is very expensive. That version was discarded.

### Measured K3 `vrgather.vv` unit cost (shared conclusion for later candidates)

Independent microbenchmark on cpu3 at 2.2 GHz with `CLOCK_MONOTONIC_RAW`; each iteration does `I = vadd.vx(I,1)` to form a serial dependency so the compiler cannot hoist the gather, then subtracts an isomorphic loop without the gather:

| Configuration | cycles/op |
| --- | ---: |
| e8 m8 vl=256 | 146.9 |
| e8 m8 vl=20 | 146.3 |
| e64 m8 vl=20 | 146.2 |
| e8 m4 vl=20 | 43.0 |
| e64 m2 vl=8 | 15.0 |

**Cost scales with LMUL and is essentially independent of vl and SEW.** Consequences: (1) large-LMUL gathers must be avoided in favour of scalar code or several small-LMUL operations; (2) packing many lookups into one m8 gather does not amortise the cost — hash-21 Neulaser's 256-byte S-box exactly fills an e8 m8 group at VLEN=256, yet spread over 10 independent `nl_F` calls it is still ~14.7 cycles each, no better than scalar; (3) the "about 38 cycles/op" figure in earlier revisions was an indirect estimate from the ZC end-to-end regression and is superseded by this direct measurement.

### Adopted route: scalar register residency (aarch64-proven)

The aarch64 `asm/permute.S` is **pure scalar** (zero vector registers), keeps 20 lanes resident in GPRs, and measured 2.43x. K3 scalar runs at roughly 3.75 IPC, so the route transfers directly. `asm/zud.S` (emitted by `asm/gen_zud.py`):

- **Whole state register-resident**: 1280 holds 20 lanes in s0-s11 + a0-a7 with t0-t6 as scratch; 1536 holds 24 lanes in s0-s11 + a0-a7 + t0-t3 with t4/t5/t6/ra as scratch (ra is saved on the stack). The state never touches memory during the permutation.
- **rho permutation -> register renaming**: the src mapping is decomposed into cycles; each m-cycle needs only m `rori` plus 1 `mv` (park the cycle's first element, then write in order), and fixed points rotate in place. rho costs 20 instructions for 1280 and 18 for 1536.
- **chi / theta -> andn/xor networks**: zbb `andn` realizes `~b & a` in one instruction.
- **iota via 12-bit immediates**: all 12 round constants are <= 0x3C0, so `xori` injects them directly and **no round-constant pointer is needed**, freeing a register.
- **12 rounds fully unrolled with jump-table dispatch**: `Nrounds(nr)` uses the **last nr** round constants, so the kernel enters at round label `12-nr` and falls through to the end. `6rounds`/`12rounds` enter the same kernel with nr=6/12. nr is clamped to 12, and nr=0 returns before any stack frame is allocated.

### Two correctness details that must be distinguished

1. **chi semantics differ between the variants**: 1280 reads b0..b4 into a snapshot and writes back together (**simultaneous update**); 1536 is the **sequential in-place chain** `a0 ^= (~a1)&a2; a1 ^= (~a2)&a0; a2 ^= (~a0)&a1`, where later steps read the already-updated predecessor. The generator emits each variant accordingly.
2. **theta must compute every column parity before applying any e**: e_g depends on the parity of column (g-1) mod C. Computing and applying group by group would let later groups read already-modified lanes. 1280 keeps its 4 parities in registers; 1536's 8 parities exceed its 4 scratch registers, so they are **spilled to 8 stack slots** and read back.

Assembly entry: [asm/zud.S](../../../../vendor/ngcc-opt-rva23/hash-30/asm/zud.S). Declared ISA requirement: `zbb` (**pure scalar, no vector extension dependency**).

## One kernel for three candidates

The `ZuD1280-plain.c` files of hash-30 (ZC-DM), hash-31 (ZC-DMC), and hash-32 (ZC-EDMC) are **byte-identical** (md5-verified), and their public symbol names match. One `asm/zud.S` plus one glue therefore covers all three candidates and 18 parameter sets; the three overlays carry the same asm file.

## Parameters and integrated source

| Parameter | Integrated source |
| --- | --- |
| ZC-DM-1280-512<br>ZC-DM-1280-768<br>ZC-DM-1280-1024 | [glue/ZuD-1280/plain/ZuD1280-plain.c](../../../../vendor/ngcc-opt-rva23/hash-30/glue/ZuD-1280/plain/ZuD1280-plain.c) |
| ZC-DM-1536-512<br>ZC-DM-1536-768<br>ZC-DM-1536-1024 | [glue/ZuD-1536/plain/ZuD1536-plain.c](../../../../vendor/ngcc-opt-rva23/hash-30/glue/ZuD-1536/plain/ZuD1536-plain.c) |

Replacements are generated by `tests/make_overlays.py` and **swap only the three Permute bodies**; `OverwriteBytes`, `ExtractBytes`, `ExtractAndAddBytes`, and every other function are preserved verbatim. The glue directory **mirrors the reference layout** (`glue/ZuD-1280/plain/`) and copies `ZuD1280.h` and `ZuD1280-plain.h` unchanged so that `#include "../ZuD1280.h"` resolves inside the overlay tree — the harness's `safe_input` forbids include paths escaping the optimization tree, so pointing at `vendor/ngcc` directly is not possible.

## Verification

- Independent oracle (`tests/rva23/hash-30/oracle.c`): the reference round function re-derived from the published plain implementation, 300 random states each for 1280 and 1536 across round counts 0..14 (including the nr>12 clamping path), all bit-exact.
- Full KAT passed for all 6 parameters; paired measurement includes per-sample correctness and deterministic public-output checks.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | Status | N |
| --- | ---: | --- | ---: |
| ZC-DM-1280-512 | 1.180x | below_target | 90 |
| ZC-DM-1280-768 | 1.254x | below_target | 90 |
| ZC-DM-1280-1024 | 1.350x | below_target | 90 |
| ZC-DM-1536-512 | 5.463x | target | 90 |
| ZC-DM-1536-768 | 6.959x | target | 90 |
| ZC-DM-1536-1024 | 8.192x | target | 90 |

Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`, alternating AB/BA.

**1280 is honestly recorded as below_target**: the component-level permutation microbenchmark is 13.58x (12 rounds) / 12.80x (6 rounds), but the 1280 reference's `chi/rho/theta` are `static inline` and gcc -O2 already keeps the 20 lanes largely in registers, leaving little end-to-end headroom — measured 1.18-1.35x. 1536 has 24 lanes and 8 chi groups, so the reference spills heavily and end-to-end reaches 5.46-8.19x. Both are real positive gains with passing KAT, archived at their actual status.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
