# Iphe (hash-12) RVA23 optimization

[中文](README.md)

This directory describes the adopted RVA23 implementation. Parameter coverage and source integration are defined by [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-12/implementation.json); single-threaded performance was collected on SpacemiT K3 (RVA23U64 subset, VLEN=256).

## Method

- The hot spot is `CryptHash_AlgorithmInstance_permutation`: 5 rounds x 5 stages = 25 stages over 32 64-bit words, each doing constant injection, the recursive reduction `S(x,k)`, constant multiplication, `rotl64`, and an even/odd transpose. The reference also carries a per-bit `load_final_word` (64 bit-iterations per word) and a per-byte `reverse8`.
- **The method is ported from the frozen aarch64 pure-scalar implementation** (`required_features: []`, no vector register anywhere in its assembly). This candidate's aarch64 gain came from scalar scheduling rather than NEON, so it transfers directly to K3, where scalar runs at roughly 3.75 IPC against roughly 1 vector op/cycle.
- **Full unroll plus constant folding** (`asm/iphe.S`, emitted by `asm/gen_iphe.py`): every stage's group index `l`, destination word `j/2+(j%2)*16`, rotate amount `(7*j%32)+16`, and multiplier `{3,5,9,17,...}` is resolved at generation time. The loop body carries no index arithmetic, no recursion branches, and no `y[]->x[]` copy.
- **Ping-pong buffers**: source and destination alternate between the caller's 256-byte state and a 256-byte stack frame; each stage ends with a 3-instruction pointer swap instead of a 32-word copy. 25 stages is odd, so exactly one copy-back is needed when the result lands in the temporary buffer.
- **Reduction tree**: the ADD/XOR choice in `S(x,k)` is governed by `(k/2)&10`; it expands to a balanced tree evaluated postorder with immediate register release (peak 6 of 8 scratch registers).
- **Instruction mapping**: `add x,x,x,lsl #k` becomes zba `sh1add/sh2add/sh3add` (single instruction for k<=3); larger multipliers use `slli+add`; `ror #imm` becomes zbb `rori`.
- **Vectorized absorb**: `pqf_iphe_absorb` uses zvbb `vbrev8` (e8) over the whole message segment. Per-byte bit reversal plus little-endian loading is equivalent to `vbrev8` over the byte array followed by a byte-wise XOR, so count<=23 words (184 bytes) needs only `vle8/vbrev8/vle8/vxor/vse8` — 5 vector instructions replacing the reference's per-bit loops. K3 lacks zbkb, so scalar `brev8` is unavailable; this was confirmed by measurement.
- **Padding restructure**: MSB-first wire bytes are kept in a 384-byte zeroed buffer, the unused low bits of the last transferred byte are masked off, the first pad bit is set, and absorption proceeds per word. The terminal pad bit is XORed directly into bit 63 of the last rate word. Padding threshold, block count, capacity-only feed-forward, and digest order are unchanged.

Assembly entry: [asm/iphe.S](../../../../vendor/ngcc-opt-rva23/hash-12/asm/iphe.S). Declared ISA requirements: `v`, `zvbb`, `zbb`, `zba`.

## Parameters and integrated source

| Parameter | Integrated source |
| --- | --- |
| Iphe-512<br>Iphe-768<br>Iphe-1024 | [iphe_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-12/iphe_rvv.c) |

The three parameters' reference `CryptHash_AlgorithmInstance.c` files are byte-identical, so one replacement serves all three; `DIGEST_BIT_LENGTH` still comes from each parameter's own header.

## Verification

- Independent oracle (`tests/rva23/hash-12/oracle.c`): permutation over all round counts 0..5 x 400 random states, `pqf_iphe` x 200 states, and invalid counts 6..11 leaving state untouched; absorb over all word counts 0..23 x 300 random states, and invalid counts 24..29 leaving state untouched. All passed.
- Differential (`tests/rva23/hash-12/differential.c`): 3 parameters x 150 message bit lengths = 450 bit-exact comparisons, covering empty input, non-byte-aligned lengths, rate boundaries (rate-2/rate-1/rate/rate+1), the two-padding-block boundary, and multi-block messages. It also checks that injecting junk into the unused low bits of the last byte leaves the digest unchanged (no pad-bit leakage).
- Full KAT passed for all 3 parameters.

## Performance

The [final CSV](../../comparison.csv) holds per-operation timings and sample counts for the adopted implementation. CSV units are µs.

| Parameter | End-to-end mean speedup | Status | N |
| --- | ---: | --- | ---: |
| Iphe-512 | 10.363x | target | 90 |
| Iphe-768 | 9.041x | target | 90 |
| Iphe-1024 | 8.983x | target | 90 |

Confirmation run: `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`, alternating AB/BA. Component level: the 12-round permutation microbenchmark is 13.6x over an independently re-implemented reference. The aarch64 confirmation for the same method was 9.42x/9.12x/8.54x; the K3 port lands in the same range.

See the [performance entry notes](../../README-en.md) for verification scope and measurement conditions. Only READMEs are published here; raw samples and machine-readable run records stay in the out-of-workspace cache.
