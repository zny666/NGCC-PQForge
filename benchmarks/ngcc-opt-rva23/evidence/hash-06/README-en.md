# Cuishen (hash-06) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-06/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

The hot spot is the OCTARX block cipher: `key_schedule` (64 rounds over m[16]/b[LINK_WORDS]/cnt[2], with three memcpys per round) and `octarx_encrypt` (64 `round_function` rounds, one state memcpy per round). Both `compress_one_block` and `finalization` call `octarx_encrypt` **twice** — the top and bottom paths are independent and their inputs differ only in bit 0 of word 3.

- **The core waste**: both calls receive the **identical master_key and counter**, so `key_schedule` runs twice and produces identical 256/512-word round-key arrays.
- **Adopted change**: add `octarx_encrypt_rk(in, round_keys, out)` (skips expansion) and `octarx_pair(in0, in1, key, counter, out0, out1)` (**expands once**, then drives both paths). The two call sites in `compress_one_block` and `finalization` each become one `octarx_pair`. The feed-forward XOR order for both paths is unchanged.
- The cipher loop **keeps the reference's array form** (`state`/`next` plus memcpy), because gcc 15.2 promotes that form to registers well.

`key_schedule`, `round_function`, `lsb_separate`, padding, and the hash API are **preserved verbatim**.

Assembly entry: [asm/cuishen.S](../../../../vendor/ngcc-opt-rva23/hash-06/asm/cuishen.S) is a placeholder leaf — this round's gain comes from the C-level shared key schedule, and a register-resident OCTARX kernel has not yet landed. Declared ISA requirement: `zbb`.

## Two rejected routes (measured)

1. **Turning key_schedule's m/b/cnt into pointer double buffers, replacing the three per-round memcpys with pointer swaps**: measured **0.856x / 0.897x / 0.914x (a loss)**. The reference's array form lets gcc promote the state to registers; introducing pointer aliasing pushed it back to memory. Reverted — `key_schedule` is untouched.
2. **An earlier round: RVV vectorization of a single serial ARX chain plus state rearrangement**: measured **0.41x**, discarded. aarch64's 3.91x took a different direction — vectorizing **two independent cipher instances** (top/bottom paired into 2 lanes), pushing all rearrangement into scalar register renaming, and computing round keys on the fly with no round_keys array.

## Why 1.3x rather than aarch64's 3.9x

On K3, gcc 15.2 already compiles the reference well: after sharing, each round measures about 26 cycles, close to this core's peak scalar IPC. Sharing the key schedule removes only the duplicated half of the expansion; the remaining cost is dominated by the two cipher paths, so end-to-end lands at 1.26-1.34x.

The fused register-resident kernel **was implemented and measured, gave no gain, and was reverted**: m[16]+b[4]+cnt[2] resident in GPRs, the two instances paired into four e64 vl=2 vectors, an 8-round macro block absorbing every permutation (m's rotate-by-6 has period 8, b's shift period 4, cnt and the cipher state period 2), round keys computed on the fly, no round_keys array and no per-round memcpy. An independent oracle over 200 random paired blocks x 64 rounds is bit-exact and KAT passes, but end-to-end is **1.255x**, slightly below the shared-key-schedule C version (1.282x).

Reason: both the asm and gcc settle at about **27 cycles/round** - the serial ARX and key-schedule dependency chains cap IPC at the same level, so removing memory traffic does not break through it. The earlier "roughly 3x" estimate assumed ideal IPC and is disproved by measurement. **Cuishen-512 has no remaining optimization point**; 768/1024 with LINK_WORDS=8 would need 26 key registers and cannot even fit this design.

## Parameters and integrated source

| Parameter | Integrated source |
| --- | --- |
| Cuishen-512 | [glue/CryptHash_Cuishen-512.c](../../../../vendor/ngcc-opt-rva23/hash-06/glue/CryptHash_Cuishen-512.c) |
| Cuishen-768 | [glue/CryptHash_Cuishen-768.c](../../../../vendor/ngcc-opt-rva23/hash-06/glue/CryptHash_Cuishen-768.c) |
| Cuishen-1024 | [glue/CryptHash_Cuishen-1024.c](../../../../vendor/ngcc-opt-rva23/hash-06/glue/CryptHash_Cuishen-1024.c) |

Replacements are generated from the reference sources by `tests/make_overlays.py`. 512 has a 4-word chaining value while 768/1024 have 8 words with different rotation constants, so they are generated per parameter; `octarx_pair` is expressed in terms of `LINK_WORDS`, so one template serves all three.

## Verification

- Full KAT passed for all 3 parameters.
- Differential (`tests/rva23/hash-06/differential.c`): 3 parameters x 120 message bit lengths = 360 bit-exact comparisons, covering empty input, non-byte-aligned lengths, rate boundaries (rate-2/rate-1/rate/rate+1), the two-block boundary, and multi-block messages; it also checks that junk in the unused low bits of the last byte leaves the digest unchanged. Run on idle cpu3 so it does not perturb cpu2 timing.
- Paired measurement includes per-sample correctness and deterministic public-output checks.
- The pointer-double-buffer version passed KAT but was a performance loss and was reverted; the adopted version passes KAT.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | Status | N |
| --- | ---: | --- | ---: |
| Cuishen-512 | 1.282x | below_target | 90 |
| Cuishen-768 | 1.256x | below_target | 90 |
| Cuishen-1024 | 1.337x | below_target | 90 |

Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`, alternating AB/BA. **Honestly recorded as below_target**: a real positive gain with passing KAT, but short of the 2.5x threshold.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
