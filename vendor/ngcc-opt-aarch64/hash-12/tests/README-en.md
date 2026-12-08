# Iphe Deferred Gates

[中文](README.md)

Candidate c03 is source-only and unexecuted. The parent owns execution and
serial timing. `deferred.sh` has an explicit release gate and runs no benchmark.
Use native Apple AArch64 with AdvSIMD and the ordinary base PCS.
Use `FROZEN-c03.json` and `source-pins-c03.sha256` in the hash-12 cache.
The old `FREEZE.json` and `code-pins.sha256` describe archived c01 only.
The parent passed c01/c02 correctness gates and measured predecessor
regressions. Both negative candidates remain archived. c03 must pass its
own gates on its own pinned source, especially alternating stage buffers,
odd/even round copy-back, sparse MSB-first final padding and its terminal bit.

`oracle.c` has two arithmetic implementations: native uint64_t and
individual-bit ripple carry/XOR/shift/rotation. Its reduction is bottom-up,
and its group map comes from the published loop rather than assembly tables.
The public hash oracle loads message bits individually, adds both pad bits,
applies capacity-only feed-forward, and serializes little-endian digests.

`verify.c` checks the directly linked assembly and each of the three
parent-built candidate modules. Coverage includes deterministic random
states/constants (seed `0x12f04d5127681024`), all state and constant bit-basis
inputs, 0..5 rounds, invalid counts, all offsets 0..31, constant/input
immutability, redzones, and exact-ending native guard pages. The module
primitive symbols must be exported for this macOS gate.

Public checks compare the frozen reference modules, oracle and candidate:
all message lengths 0..4096 bits, 128 random lengths up to 65536 bits per
parameter, each padding threshold at all offsets, negative/zero/positive
message-digest overlap, invalid arguments and exact-ending input/output pages.
Internal state/constant overlap and absorb state/message overlap are outside
the primitive contracts; public message/digest overlap is covered.

`abi.S` guards x19-x29, d8-d15 and SP restoration around each three-argument
assembly leaf call, including zero/invalid-count returns. x18 is reserved
and is never seeded or modified. A corrupted return address/SP may fault
instead of producing a mask; either outcome is a gate failure.

## Parent Order

1. Complete parent Phoenix/BIKE builds and gates; stop all build workers.
2. Authorize and run this correctness gate serially, with fresh output.
3. Inspect native/ABI/page logs and all six complete KAT logs.
4. Only then run the parent's paired public-API timing: 30 samples x 3
   alternating batches, reference vs candidate and published vs candidate,
   all three parameters. Require >=2.5x reference speedup; target >=3.5x.
   Report predecessor-time/candidate-time incremental speedup separately.
   Require a real predecessor improvement at 56 B and preservation of the
   predecessor advantage at 4096 B before accepting c03.
5. Preserve module/source/tool hashes, raw results and failures in cache.

Deferred command, after authorization only:

```bash
PQFORGE_IPHE_RELEASE='RELEASE IPHE GATES' bash \
  /Users/bytedance/dev/PQForge/vendor/ngcc-opt-aarch64/hash-12/tests/deferred.sh \
  /absolute/parent/modules/hash-12/lib \
  /absolute/frozen/baseline/hash-12/lib \
  /absolute/parent/ngcc_kat \
  /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-12/run-c03
```

The supplied baseline must be the frozen bundled reference modules, not an
overlay rebuilt under the baseline label. Current published source and KAT
pins live in the actual `round2-resume/hash-12` cache. All 12 canonical strict
anchors are frozen; the harness hashes normalized KAT text, while the cache
byte-pin ledger separately protects the recovered historical KAT files.
No expectation is generated or changed to match the candidate.
