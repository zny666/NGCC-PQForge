# CreTAKE (kex-03) RVA23 optimization

[中文](README.md)

## End-to-end results

This candidate has 25 parameter sets, above the Markdown large-table limit; per-parameter values are in the [final CSV](../../comparison.csv). Caliber: exact ratio of the sums of per-operation means against the same platform's unoptimized reference baseline.

Median mean gain 2.04x, range 1.67x--2.61x.

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-03/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

- CreTAKE is a KEM/signature combination shell. **All 25 instances are now covered**: K2K (KEM+KEM), K2S (KEM+signature), S2K and S2S, with POLARLAC or ZEN as the KEM backend and BiT on the signature side.
- **Hardware SM3** ([asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-03/asm/sm3.S), zvksh draft encodings) replaces `sm3_bit_compress` in the protocol layer's `auxfunc.c` and `drng.c`. Only the body is replaced; everything else is verbatim.
- perf: `sm3_bit_compress` 38%, `mq_poly_ntt` 7.65%, so hardware SM3 is the main source of gain.

**One glue pair serves all 25 instances**: after CRLF normalization the `auxfunc.c` and `drng.c` in all 25 instance directories are **byte-identical** (one md5 each), and all satisfy the shared kernel's contract (same IV `0x7380166F`, same variant constants `0x79cc4519`/`0x7a879d8a`, same big-endian loading, same `dgst[i] ^= A..H` chaining, same signature). So [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_protocol_rvv.c) + [drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_protocol_rvv.c) cover every parameter through `default.replace`, replacing six mutually identical per-instance pairs.

The Makefile compiles only the protocol directory's `auxfunc.c`/`drng.c` (each primitive's own copies are not compiled), so the `/auxfunc.c` and `/drng.c` suffixes match uniquely in every instance's source listing. Instances with BiT also carry two `fips202.c` files (PLAC and BiT); those are untouched this round.

Declared ISA requirements: `v`, `zvksh`.

## Coverage correction

This directory previously said "6 K2K parameters adopted; the remaining K2S/S2K/S2S combinations contain the BiT subprotocol and are libc-bound, so excluded". **Measurement refutes that**: all 19 combination instances are measurable and pass their KATs, and `CreTAKE-K2S-PLAC512-BiT512` and `CreTAKE-S2K-BiT512-PLAC512` reach `pass`. They are not libc-bound; SM3 holds a comparable share there too.

## Parameters and integrated source

| Parameter | Integrated source |
| --- | --- |
| All 25 instances | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_protocol_rvv.c) |

## Verification

- Full author KAT: **25/25 pass**.
- Paired `--qualify --samples 5 --batches 3 --workers 1 --cpu 2`, alternating AB/BA, 15 samples per side.
- Outcome: 2 `pass`, 23 `below_target`.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts (µs). The per-parameter result table has 25 rows, above the Markdown large-table limit, so it lives in [details/kex-03-per-parameter.csv](../../details/kex-03-per-parameter.csv).

**Two bases are listed side by side and must not be mixed**:

- `e2e_mean_speedup_sum_of_ops`: the repository CSV basis - sum all protocol operations per sample, then take the ratio of the two sides' means. Matches the `end_to_end` rows in `comparison.csv`. Range 1.672-2.465x.
- `complete_protocol_median_speedup`: the measurement tool's basis - `complete_protocol` only, ratio of the two sides' **medians**. **The `status` column is decided by this value** (>= 2.5 `pass`, >= 3.5 `target`). Range 1.671-2.527x.

They can differ: `CreTAKE-S2K-BiT512-PLAC512` is 2.465 on the first and 2.527 on the second, hence `pass`.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only the README and the details CSV are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
