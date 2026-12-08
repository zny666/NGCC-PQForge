# Native AArch64 Overlay

[中文](design.md)

Candidate c03 derives from the frozen published scalar-stack implementation.
It retains every scalar constant injection, unsigned reduction, target-group
mapping, ADD/EOR mask and immediate ROR. No SIMD state residency or rotation
table is used.

Each stage reads its complete source buffer and writes the exact published
even/odd transpose offsets into a disjoint destination. The two buffers are
the caller's 256-byte state and a 256-byte, 16-byte-aligned stack frame.
Three caller-saved pointer moves exchange source and destination after each
stage, replacing the published 16 LDP + 16 STP copy. No source word is
overwritten while any group in that stage still needs it.

x12 retains the original state pointer. After all rounds, a pointer comparison
copies the result back only when it is in the scratch buffer. Five production
rounds have 25 stages and need one final 256-byte copy. Even validation round
counts need none. Eighty adjacent reduction-load pairs per round become LDP
without changing the reduction tree or load byte ranges.

The loop body is 1192 source instructions per round, versus 1417 in the
published implementation. The removed copies save 12,288 read/write bytes
per five-round permutation after accounting for final copy-back. Pair loads
retain the same bytes and arithmetic dependencies; actual LDP micro-ops,
throughput and stack forwarding remain machine-dependent.

`pqf_iphe` runs five rounds. `pqf_iphe_rounds` accepts counts 0..5;
zero and invalid counts return before touching pointers or allocating a frame.
State/constants are internally disjoint, with exactly 256/208 accessible
bytes and no caller alignment requirement. x18, x19-x29, all SIMD registers
and LR remain untouched.

`pqf_iphe_absorb` is the archived exact-word RBIT+REV leaf: raw MSB-first
message bytes become per-byte bit-reversed little-endian state words.
Counts 0..23, invalid counts no-load, disjoint buffers, exact 8-byte loads.
Complete blocks and the nonzero prefix of the first padded block use it.

The final padding buffer remains 384 zeroed bytes. Copy only the remaining
ceil(bits/8) raw bytes when nonempty, discard unused low bits of the last
wire byte, and set the first MSB-first pad bit before absorb. Absorb only
ceil((remaining_bits+1)/64) words into the first padding block. Zero suffix
words need no state access. In the last padding block, XOR bit 63 of the
last rate word directly to inject the terminal pad bit. When two padding
blocks are required, the second has only that terminal bit.
Padding thresholds, block counts, capacity-only feed-forward and digest order
are unchanged. Public message/digest aliases remain supported: output starts
only after every message read and permutation has completed.

ISA: baseline AArch64 integer instructions; no optional crypto features.
The existing parent gate also checks AdvSIMD for its ABI harness.
`implementation.json`, public headers, drng.h, oracle.c, verify.c and abi.S
are unchanged. Historical c01/c02, old freezes, published source and KAT
anchors remain preserved in the hash-12 cache.

Parent validation passed the independent integer/boolean oracle, public API,
AAPCS64 register and stack checks, protected-page bounds, all three reference
and candidate full KATs, and all three ISA audits. The published predecessor's
three full KATs also passed.

Six exclusive timing sets used 30 samples in each of three batches per side.
For Iphe-512/768/1024, the confirmed 56-byte reference speedups are
9.418738x / 9.118570x / 8.538504x. Confirmed speedups over the previously
published assembly are 1.331878x / 1.334216x / 1.322120x. For 4096-byte
messages, predecessor speedups are 1.420994x / 1.389878x / 1.425635x.
All retained raw samples were independently validated and their statistics
recomputed. Exactly six summary rows were replaced; the table retains 2050 rows.

The parent cache retains the original `FROZEN-c03.json`,
`source-pins-c03.sha256`, `REPORT-c03.md`, complete build/KAT receipts,
six timing directories, `raw-audit-c03.json` and `release-c03.json`.
`archive-c03r03/evidence.tar.gz` contains 742 verified members, including
compiled source snapshots, binaries, raw samples and full KAT evidence.
Recipe links are recorded with target/member hashes and flattened into regular
archive files. All archive members passed readback digest verification.
This post-validation documentation update has its own receipt and preserves
the original build and source pins.
