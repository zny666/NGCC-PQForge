# sign-21 rva23 adopted implementation

[中文](README.md)

## End-to-end results

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation; CSV times are µs.

Per-parameter end-to-end mean gain against the same platform's **unoptimized reference baseline**, as the exact ratio of the sums of per-operation means (per-operation medians, P95 and other statistics are in the [CSV](../../comparison.csv)). N is the optimized-side sample count.

| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| ReSolveD-alpha-160f | 7.95x | 15 |
| ReSolveD-alpha-160s | 20.69x | 15 |
| ReSolveD-alpha-256f | 17.24x | 15 |
| ReSolveD-alpha-256s | 32.88x | 15 |
| ReSolveD-alpha-384f | 3.57x | 15 |
| ReSolveD-alpha-384s | 3.96x | 15 |
| ReSolveD-alpha-512f | 1.47x | 15 |
| ReSolveD-alpha-512s | 1.45x | 15 |

The adopted parameter coverage and source recipes are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-21/implementation.json). The [final performance CSV](../../comparison.csv) contains operation means, distributions, and measured sample counts. See the [platform notes](../../README-en.md) for measurement conditions and validation scope.

## Method

- ReSolveD's PRG (`prg.c`) selects a cipher by security level. `enc.c` dispatches: 160 -> `aes192_encrypt_block`, 256 -> `aes256_encrypt_block` (both already accelerated with zvkned `vaesz.vs`/`vaesem.vs`/`vaesef.vs` via [asm/aes.S](../../../../vendor/ngcc-opt-rva23/sign-21/asm/aes.S)), and **384 -> `rijndael256_encrypt_block`**.
- **The 384 level's real hot spot is GF(2^8) multiplication, not the AES structure.** Rijndael-256 uses a 256-bit block; zvkned's AES instructions act on a fixed 128-bit block, so they cannot apply. But its `mix_column` only ever multiplies by the constants 0x02 and 0x03, and `bf8_modulus` is 0x1B, giving the exact identities `bf8_mul(x,0x02) == xtime(x)` and `bf8_mul(x,0x03) == xtime(x)^x`. The reference `bf8_mul` is bit-serial (8 rounds x ~6 instructions, ~48 scalar instructions per call) and perf measured it at **70% of 384f's runtime**. Specializing `mix_column` with `PQF_XTIME` reduces that to ~4 instructions.
- **SM3 had never been wired**: the overlay previously replaced only `enc.c`, with just `asm/aes.S` in `assembly`. perf showed software `sm3_bit_compress` at **37.76% of 512f**. All eight instances' `auxfunc.c`/`drng.c` are byte-identical and match the shared kernel's contract, so [asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-21/asm/sm3.S) plus one glue pair now covers every parameter.
- The three multi-block loops in `generic_aes_ecb_encrypt` were also moved to the hardware kernel (previously only the single-block wrappers were). The two Rijndael-192/256 calls stay in software because they use 192/256-bit blocks.
- **Results**: 160f 7.95x, 160s 20.75x, 256f 17.16x, 256s 32.75x, **384f 3.57x, 384s 4.00x** (six `target`); 512f 1.47x, 512s 1.41x (`below_target`, but a real increment over the previous 0.99x/1.00x, so retained). The two 384 parameters went from 1.00x to passing.

Declared ISA requirements: `v`, `zvkned`, `zvksh`. Full author KAT 8/8 pass; paired `--qualify`, 15 samples per side.

## Adopted parameters, source recipes and results

| Parameter | Source recipe |
| --- | --- |
| ReSolveD-alpha-160f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160f_rvv.c) |
| ReSolveD-alpha-160s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-160s_rvv.c) |
| ReSolveD-alpha-256f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256f_rvv.c) |
| ReSolveD-alpha-256s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-256s_rvv.c) |
| ReSolveD-alpha-384f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-384f_rvv.c) |
| ReSolveD-alpha-384s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-384s_rvv.c) |
| ReSolveD-alpha-512f | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-512f_rvv.c) |
| ReSolveD-alpha-512s | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/drng_protocol_rvv.c)<br>[enc_ReSolveD-alpha-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-21/enc_ReSolveD-alpha-512s_rvv.c) |
| Parameter | End-to-end mean speedup | N |
| --- | ---: | ---: |
| ReSolveD-alpha-160f | 7.95x | 15 |
| ReSolveD-alpha-160s | 20.69x | 15 |
| ReSolveD-alpha-256f | 17.24x | 15 |
| ReSolveD-alpha-256s | 32.88x | 15 |
| ReSolveD-alpha-384f | 3.57x | 15 |
| ReSolveD-alpha-384s | 3.96x | 15 |
| ReSolveD-alpha-512f | 1.47x | 15 |
| ReSolveD-alpha-512s | 1.43x | 15 |
Source-specific optimization notes are available in the paired Chinese document. The published tables retain the adopted implementation's measurements; raw samples and machine-readable build/run records remain in the external evidence cache.
