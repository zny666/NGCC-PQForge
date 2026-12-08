# ADKEX AArch64 Assembly

[中文](README.md)

Scope: kex-01 only, ADKEX-128/256/512. No shared or reference source edits,
no commit or push. Requires AdvSIMD and FEAT_SHA3 (EOR3); no SM3 or SVE
instructions. Arithmetic uses natural-order, exact signed intermediates.

## Frozen Candidate

Cache root: `/Users/bytedance/Library/Caches/pqforge-arm-optimization/adkex`

- Modules: `v12/modules/kex-01/lib/libADKEX-{128,256,512}.so`
- Build receipt and flags: `v12/kex-01.build.json`
- Exact compiled input snapshot: the receipt's `source_snapshot` directory.
- Build log: `v12/kex-01.build.log`
- Differential evidence: `v12/differential.json`, 239,910 passing comparisons.
- Direct primitives: `v12/primitives.json`, 15,640 passing comparisons.
- ADKEX-128 10,000-sample protocol comparison: `stress-v12-128/result.json`,
  both runner exits zero and deterministic public checksums identical.
- Full KATs, generated outputs, paired raw measurements and hashes:
  `exploratory-v12/kex-01/ADKEX-{128,256,512}/`.

| Parameter | Baseline Median ns | Assembly Median ns | Exploratory Speedup |
|---|---:|---:|---:|
| ADKEX-128 | 212562.5 | 76042.0 | 2.7953x |
| ADKEX-256 | 570312.0 | 192042.0 | 2.9697x |
| ADKEX-512 | 1837062.5 | 365416.5 | 5.0273x |

These are alternating baseline/assembly batches, 30 samples per batch,
three batches, one worker, message size 56. End-to-end means the existing
`complete_protocol` operation, not a sum of overlapping API operations.
All three full parameter KATs passed and paired public output checksums match.
Every measurement remains exploratory until the parent coordinates an idle
serial qualification run. ADKEX-128/256 have not reached the 3.5x target.

## Implementation

`asm/arithmetic.S` implements forward/inverse NTT, exact Barrett reduction,
Montgomery multiplication, base multiplication, add/sub and conversion.
The last two forward and first two inverse stages batch multiple independent
butterflies with NEON structure loads. Bounded-constant Montgomery products
use SQDMULH and SHSUB; arbitrary polynomial products retain full-width SMULL.

`asm/sm3.S` implements single-stream integer and four/eight-stream NEON SM3.
The eight-stream function preserves d8-d15 and expands schedule words just
before their consuming round. The scalar schedule is unrolled; constants are
pre-rotated. Local glue retains the reference padding, bit-string semantics,
DRNG state transitions and rejection-sampling chunk boundaries. Matrix and
fixed noise hash inputs construct independent counter lanes directly.

## Checks

`differential.py` covers arithmetic, in-place add/sub, matrix transpose,
noise, all partial-bit offsets near padding boundaries, XOF lengths and DRNG
state/output. `primitives.py` additionally covers all 65,536 int16 inputs to
tomont, randomized full-int16 NTTs, and unrelated eight-lane SM3 states across
one to five blocks. `stress_protocol.py` archives both runner invocations,
module hashes, raw records, logs and exact deterministic public comparisons;
it never qualifies timings. `microbench.py` and `profile.py` are exploratory.

The earlier profiling failure is retained in `profile-v1b`; subsequent
10,000-sample baseline and v6 ADKEX-128 profiling invocations passed.
This does not establish the cause of that earlier failure.

Do not modify frozen modules or receipts. Rebuild to a fresh cache directory
after source changes, then run full KAT and paired checks. Retain failed
attempts, earlier build directories, logs, raw files and exact source snapshots.
No further CPU workloads should launch during the parent's quiet window.
