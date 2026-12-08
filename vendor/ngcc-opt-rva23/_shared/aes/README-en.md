# _shared/aes: AES-128 CTR Kernels (Shared by Scloud+ and Future Candidates)

[中文](README.md)

| File | Path | Applicability |
|---|---|---|
| `hw_ctr.S` | `pqf_aes128_ctr_zero(counter_start, block_count, schedule, out)`: zvkned `vaesz.vs/vaesem.vs/vaesef.vs`, 8 blocks/iteration (e32 m4), independent of VLEN | Hosts with usable zvkned (ratified encodings verified executable on K3) |
| `aes_word.c` | Te0-3 word-table AES-128 CTR (2-block interleaved ILP), completely replaces `aes_reference.c` (sbox/key expansion/zeroing preserve reference semantics verbatim) | **Baseline fallback for hosts without zvkned** (RVA23 does not require vector cryptographic extensions) |

## Selection (Build Time)

- Hardware path: overlay `/aes_reference.c → aes_hw.c` (glue calls `pqf_aes128_ctr_zero`); the assembly list contains candidate-local `asm/aes_hw.S` (`#include "../../_shared/aes/hw_ctr.S"`); `required_features` includes `zvkned`.
- Fallback path: `/aes_reference.c →` this directory's `aes_word.c` (referenced by a relative `safe_input` path); remove `asm/aes_hw.S` and `zvkned`. Both paths have identical interfaces and bit-for-bit identical outputs.

## Validation Record (K3, 2026-12-06)

- Hardware: FIPS-197 single-block probe matches; all 300 randomized CTR differential tests match (including odd/large block counts ≤200); Scloud+ AES×5 complete KAT + 30×3 paired confirmation yields **8.255–13.117×** end-to-end (target).
- Word tables: 2000 randomized-column MixColumns differential tests match; Scloud+ AES×5 complete KAT + confirmation runs yield **3.571–4.305×** (target, archived as `scloud-plus-final`).
- Historical diagnosis correction: the early "zvkned SIGILL" was actually caused by `vrgather.vv vd==vs2` overlap (forbidden by the specification), unrelated to AES instructions; ratified `vaesz/vaesem/vaesef` encodings are usable in K3 user mode.
