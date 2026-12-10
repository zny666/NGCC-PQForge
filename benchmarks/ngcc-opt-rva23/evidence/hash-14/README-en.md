# Laurus (hash-14) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-14/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

The hot spot is `F1600_StatePermute` (16 rounds over 25 64-bit words, iota -> chi -> theta -> pi). Laurus's function is **functionally identical** to Litchi's (hash-15): same RC table, same `theta[5][5]`, same pi formula `B[((i+2j)%5)*5 + ((3i+3j)%5)]`; the sources differ only in trailing whitespace. On the aarch64 side the two candidates' `asm/permutation.S` files are **byte-identical**, verified with `cmp`, proving one implementation serves both.

This candidate therefore **adopts the same RVV kernel as hash-15**, and the two overlays carry the same `asm/f1600.S`. The full method is documented in the [hash-15 evidence](../hash-15/README-en.md); in summary:

- **chi is independent per stride-5 column group and theta per contiguous row group**, so both operate on contiguous 5-word slices with vl=5 (e64 m2) and no cross-lane rearrangement.
- **chi boolean-network reduction**: six shared AND terms let 17 vector instructions cover all 25 words.
- **chi -> theta register handoff**: chi's five outputs are theta's five row inputs, removing 5 stores + 5 loads per round.
- **theta broadcasting stays in the vector domain**: `vrgather.vv` against an all-zero index broadcasts the parity, avoiding `vmv.x.s`/`vmv.v.x` scalar round-trip latency; rotations use zvbb `vror.vv`.
- **pi is a single 25-lane `vrgather.vv`**, respecting the K3 constraint that vd must not overlap vs2 or vs1 (otherwise SIGILL).
- The reference's A[25]+B[25] double buffer and 25 pi moves are eliminated entirely. An earlier `always_inline` attempt on the C measured 0.82x on K3 (a loss, from double-buffer spill); this is a different transformation.

Assembly entry: [asm/f1600.S](../../../../vendor/ngcc-opt-rva23/hash-14/asm/f1600.S). Declared ISA requirements: `v`, `zvbb`.

## Second round (shared kernel with hash-15)

The kernel now avoids gather cost: theta broadcasts use `vmv.x.s`/`vmv.v.x` and `vxor.vx`, and pi walks its single 24-cycle in place (48 scalar memory ops replacing the m8 `vrgather` and both vtype toggles). See the [hash-15 evidence](../hash-15/README-en.md). This candidate's 4 parameters rose from 3.72-3.77x to **4.50-4.52x**.

## Parameters and integrated source

| Parameter | Integrated source |
| --- | --- |
| Laurus-512 | [glue/Laurus-512/laurus_512.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-512/laurus_512.c) |
| Laurus-768 | [glue/Laurus-768/laurus_768.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-768/laurus_768.c) |
| Laurus-1024 | [glue/Laurus-1024/laurus_1024.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-1024/laurus_1024.c) |
| Laurus-XOF | [glue/Laurus-XOF/laurus_xof.c](../../../../vendor/ngcc-opt-rva23/hash-14/glue/Laurus-XOF/laurus_xof.c) |

Note this candidate's parameter labels follow the directory names (`Laurus-512` etc.), unlike hash-15's `litchi_512` style. Replacements are generated from the reference sources by `tests/make_overlays.py` (shared with hash-15) and **swap only the F1600_StatePermute body**; every other byte is preserved.

## Verification

- Independent microbenchmark (hash-15 `tests/rva23/hash-15/bench.c`): 200 random 25-word states, bit-exact; that kernel is the one used here.
- Full KAT passed for all 4 parameters; paired measurement includes per-sample correctness and deterministic public-output checks.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | Status | N |
| --- | ---: | --- | ---: |
| Laurus-512 | 4.502x | target | 90 |
| Laurus-768 | 4.500x | target | 90 |
| Laurus-1024 | 4.501x | target | 90 |
| Laurus-XOF | 4.516x | target | 90 |

Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`, alternating AB/BA. This candidate had never been attempted on K3 before.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
