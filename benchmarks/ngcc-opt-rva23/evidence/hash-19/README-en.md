# MoFang (hash-19) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-19/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

The hot spot is the 16-round block cipher over a 3x3x64-bit state: `SubBytes` (3-input boolean S-box) -> `MixColumns` (row XOR plus `mul_row`) -> `ShiftRows` (per-word rotate) -> `AddM_Key`, plus the per-round key expansion. The reference works entirely through `uint64_t[3][3]` arrays with a `tmp[3][3]` staging buffer; on K3 each round costs about 1059-1160 cycles, dominated by memory traffic and dependency stalls. (The same algorithm's reference totals only about 1687 cycles on Apple M4, whose wide out-of-order core hides those stalls.)

### Key structural observations

- **The two DBL instances share identical keys**: `MoFang_BC_2_DBL` calls `encrypt2` twice with the same `in_h`/`in_m[0]`/`in_m[1]` and the same initial state, differing only by `state[2][2] ^= 1`. So **one scalar key schedule serves both instances**, while the reference computes it twice.
- **ShiftRows only rotates, never permutes** (`state[i][j] = rotl(state[i][j], rhoy[i][j])`), so the state needs no cross-lane rearrangement at all.
- **Key permutations fold into store offsets**: `new[d] = old[src[d]]` is a fixed permutation, so loading in destination order eliminates every move.

### Implementation (`asm/mofang.S`, emitted by `asm/gen_mofang.py`)

- **DBL pairing**: the two 3x3 states ride as the two lanes of **nine e64 m1 vectors** (lane0 = g instance, lane1 = h instance; `vmv.v.x` broadcasts, then `vmv.s.x` + `vslide1up.vx` injects the differing 1 at `[2][2]`). All state operations are elementwise — **zero cross-lane ops, zero vrgather**.
- **m8 deliberately avoided**: m8 `vrgather.vv` measures about 146 cycles/op (m4 ~43, m2 ~15; cost scales with LMUL, not vl) on K3 (see the hash-30 evidence), while m1 has no such penalty — K3 CHIME (hash-26) already reached 4.87-5.28x with this same style.
- **S-box**: `out0=(in1&in2)^in0; out1=(out0&in2)^in1; out2=(out0|out1)^in2`, sequential and in place, 6 vector instructions per row (`vand`/`vxor`/`vor`) with one temporary.
- **MixColumns**: three column XORs (6 instructions) plus `mul_row`'s `[t0,t1,t2] -> [t2,t2^t0,t1]` (one XOR plus register-role renaming) plus nine row XORs = 16 instructions.
- **ShiftRows**: zvbb `vror.vi` with amount `(64-rhoy)%64`, skipping zero rotates — 8 instructions per round.
- **Scalar key schedule resident on the stack**: k0/k1/k2 (9 words each) live in the frame; each round loads in destination order, rotates with `rori`, and stores in natural order, so the permutation costs no moves. **Rotate amounts are indexed by destination, not source** (`k[i][j]=rotl(old[src],rhok[i][j])`) — the S-box on row 0 is applied and written back first, then the array is re-read in permuted order before rotating.
- **DM single-state kernel**: `encrypt1` has only two key schedules and one lane (vl=1); everything else is identical and shares the same generator.
- **Absorption rewrite (ISA-neutral, taken from aarch64)**: no malloc/memset/free of a whole padded buffer — full blocks are absorbed straight from the input and the final partial block uses a 144-byte stack buffer; on little-endian the key is loaded with one `memcpy` instead of the reference's **144 byte-at-a-time shift/or iterations**.

Assembly entry: [asm/mofang.S](../../../../vendor/ngcc-opt-rva23/hash-19/asm/mofang.S). Declared ISA requirements: `v`, `zvbb`, `zbb`.

## Second round: DM keys fully resident in GPRs (6.8-7.5x -> 8.7-10.4x)

The first DM kernel kept k0/k1 on the stack, costing **78 key memory ops per round** (each expand did 9 ld + 3 sd + 9 ld + 9 sd, plus 18 ld for kk). `encrypt1` has only two 9-word key schedules = **18 registers**, and the state lives in vector registers, so the GPRs are free:

- k0 -> s0-s8, k1 -> s9/s10/s11/a0-a5, with **zero key memory traffic** for the whole permutation (only one ct constant load per round).
- Permutations are walked **in place by cycle decomposition**, rotate amounts indexed by destination, mixing `rori` and `mv` (a zero rotate degenerates to mv).
- Fixed points (index 0) rotate separately - the first version omitted this and failed the oracle; fixed.
- kk is a plain `xor` of two registers then `vxor.vx`, removing 18 loads.

DBL has three key schedules = 27 words, which together with the S-box and cycle temporaries would exceed the 28 usable GPRs, so it keeps the stack version (already 12.0-12.7x).

## Parameters and integrated source

| Parameter | Kernel | Integrated source |
| --- | --- | --- |
| MoFang-256<br>MoFang-512<br>MoFang-256-XOF | `pqf_mofang_dm` (vl=1) | [glue/MoFang-256](../../../../vendor/ngcc-opt-rva23/hash-19/glue/MoFang-256/CryptHash_AlgorithmInstance.c) etc. |
| MoFang-768<br>MoFang-1024<br>MoFang-768-XOF | `pqf_mofang_dbl` (vl=2 paired) | [glue/MoFang-768](../../../../vendor/ngcc-opt-rva23/hash-19/glue/MoFang-768/CryptHash_AlgorithmInstance.c) etc. |

Replacements are generated by `tests/make_overlays.py`: splice the aarch64 `hash_MDP`/`hash_MDPH` absorption rewrite, and replace the bodies of `MoFang_BC_1_DM` / `MoFang_BC_2_DBL` with kernel calls. The S-box, MixColumns, ShiftRows, key tables, `ct` constants, and output order all keep reference semantics.

## Verification

- Independent oracle (`tests/rva23/hash-19/oracle.c`): reference re-derived from the published `encrypt2`/`MessageExpansion2`/`MoFang_BC_2_DBL`, 300 random paired states bit-exact.
- Independent oracle (`tests/rva23/hash-19/oracle_dm.c`): same approach for `encrypt1`/`MessageExpansion1`, 300 random states bit-exact.
- Full KAT passed for all 6 parameters; paired measurement includes per-sample correctness and deterministic public-output checks.
- Two defects were located and fixed during development: `mul_row`'s `t2^t0` was initially written as `t0^t1` (a zero-key single-round test exposed errors confined to column 1), and key rotates were initially indexed by source rather than destination.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | Status | N |
| --- | ---: | --- | ---: |
| MoFang-256 | 10.378x | target | 90 |
| MoFang-512 | 9.580x | target | 90 |
| MoFang-256-XOF | 8.859x | target | 90 |
| MoFang-768 | 12.705x | target | 90 |
| MoFang-1024 | 12.159x | target | 90 |
| MoFang-768-XOF | 10.009x | target | 90 |

Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`, alternating AB/BA.

**Attribution by step**: porting only the absorption rewrite (malloc-free plus memcpy key load) gave just 1.01-1.03x — gcc already optimizes the byte-load loop well, and the cipher body is the real bottleneck. Adding the paired/single-state kernels lifted it to 6.8-12.7x. DBL beats DM because one key schedule serves two instances. aarch64 reports 3.18-6.50x for the same candidate; K3 gains more because its reference suffers heavier memory-stall penalties.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
