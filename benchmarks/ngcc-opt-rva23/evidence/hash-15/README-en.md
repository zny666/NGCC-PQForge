# Litchi (hash-15) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-15/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

- The hot spot is `F1600_StatePermute`: 16 rounds of iota -> chi -> theta -> pi over 25 64-bit words. The reference keeps a **double buffer A[25] + B[25]**, copies B=A wholesale each round, and performs 25 pi moves.
- **Why the earlier K3 attempt failed**: applying `always_inline` to the C gave **0.82x (a loss)** — inlining leaves the double buffer and the pi moves in place, and the register allocator spills. aarch64's 3.13x came from a structurally different transformation, not from pushing the same trick harder.
- **This attempt uses an RVV slice formulation** (`asm/f1600.S`, emitted by `asm/gen_f1600.py`). The key structural observations:
  - **chi is independent per stride-5 column group**: group i's five inputs are words i, 5+i, 10+i, 15+i, 20+i, and its five outputs depend only on those same words.
  - **theta is independent per contiguous row group**: row i is words 5i..5i+4.
  - Both therefore operate on **contiguous 5-word slices**, handled with vl=5 (e64 m2) and no cross-lane rearrangement.
- **chi boolean-network reduction**: with w0..w4 the column group's words, six AND terms are shared (t23, t34, t01, t12, t04, t13), giving
  `a0 = (t23 & (w0^w4)) ^ t04 ^ t34 ^ w1`, `a1 = (t13&w4) ^ t01 ^ w2`, `a2 = t12^w3`, `a3 = t23^w4`, `a4 = t34^w0` — 17 vector instructions covering all 25 words.
- **chi -> theta register handoff**: chi's five outputs are exactly theta's five row inputs, so they hand off in registers, **eliminating the entire memory round-trip** (5 stores + 5 loads saved per round).
- **theta**: `vredxor.vs` produces the row parity P and the rotated parity Q. Broadcasting uses `vrgather.vv` against an all-zero index vector, **staying in the vector domain** and avoiding the `vmv.x.s`/`vmv.v.x` scalar round-trip latency. Rotations use zvbb `vror.vv` (ROL is realized as ROR by 64-theta).
- **pi**: a single 25-lane `vrgather.vv` with a generation-time index table. The K3 constraint that **vd must not overlap vs2 or vs1** (otherwise SIGILL) is respected throughout.
- This yields roughly 60 vector instructions per round; the permutation microbenchmark measures **4.832x** (the variant without the register handoff measured 3.869x).

Assembly entry: [asm/f1600.S](../../../../vendor/ngcc-opt-rva23/hash-15/asm/f1600.S). Declared ISA requirements: `v`, `zvbb`.

## Second round: removing gather cost (3.7x -> 4.5x)

The first version cost about 485 cycles per round, of which **pi's single m8 `vrgather` was ~146 cycles and theta's ten m2 `vrgather` broadcasts ~150 cycles** - 61% combined. Direct measurement shows K3 `vrgather` cost scales with LMUL, not vl (m8 ~146, m4 ~43, m2 ~15 cycles; see the [hash-30 evidence](../hash-30/README-en.md)).

- **theta broadcasts now use `vmv`**: P needs a per-lane rotate, so `vmv.x.s` extracts the scalar and `vmv.v.x` broadcasts it; Q is just a scalar XOR, so `vmv.x.s` + `vxor.vx` needs **no broadcast at all**. Two m2 gathers removed per row.
- **pi now walks its cycle in place**: the permutation decomposes into **a single 24-cycle plus fixed point 0**, so `ld tmp, A[c0]` then `A[c_k] = A[c_{k+1}]` around the cycle and finally store tmp - 48 scalar memory ops and one temporary, **replacing the m8 gather and both vtype toggles**.
- The permutation microbenchmark rose from 4.832x to **6.159x**, and end-to-end across all 8 parameters from 3.69-3.77x to **4.50-4.63x**.

## Shared kernel with Laurus (hash-14)

Litchi and Laurus have **functionally identical** `F1600_StatePermute` (same RC table, same theta[5][5], same pi formula; the sources differ only in trailing whitespace). On the aarch64 side the two `asm/permutation.S` files are **byte-identical**, verified with `cmp`. One kernel therefore serves both hash-14 and hash-15, and the two overlays carry the same `asm/f1600.S`.

## Parameters and integrated source

| Parameter | Integrated source |
| --- | --- |
| litchi_512 | [glue/litchi_512/litchi_512.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_512/litchi_512.c) |
| litchi_768 | [glue/litchi_768/litchi_768.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_768/litchi_768.c) |
| litchi_1024 | [glue/litchi_1024/litchi_1024.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_1024/litchi_1024.c) |
| litchi_xof | [glue/litchi_xof/litchi_xof.c](../../../../vendor/ngcc-opt-rva23/hash-15/glue/litchi_xof/litchi_xof.c) |

Replacements are generated from the reference sources by `tests/make_overlays.py` and **swap only the F1600_StatePermute body**; the sponge, padding, rate constants, and every other byte are preserved.

## Verification

- Independent microbenchmark (`tests/rva23/hash-15/bench.c`): 200 random 25-word states, bit-exact between the RVV kernel and the reference F1600.
- Full KAT passed for all 4 parameters; paired measurement includes per-sample correctness and deterministic public-output checks.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | Status | N |
| --- | ---: | --- | ---: |
| litchi_512 | 4.631x | target | 90 |
| litchi_768 | 4.547x | target | 90 |
| litchi_1024 | 4.572x | target | 90 |
| litchi_xof | 4.506x | target | 90 |

Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`, alternating AB/BA.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
