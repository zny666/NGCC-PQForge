# Thunder-512: PROMOTE

Frozen repository HEAD: `408916e27cced1a6814ae0e7cb9815bef505b5f0`.
Scope: `hash-33`, exact `Thunder-512` only; first AArch64 assembly backend.

## Change

Replace only PHO's 25 lane rotations with fixed-offset scalar AArch64
loads, immediate rotates and stores. The leaf kernel uses only caller-saved
`x1` and `x2`, leaves the stack untouched, and preserves the zero-rotation lane.
One approach was used; no second approach or formal rerun.

The actual Makefile selects the Thunder-X86 reference tree. Its Thunder-512 C
and header match the supplied Thunder-ARM files. The candidate C preserves
all executable tokens except removal of the PHO definition, now supplied by
assembly. Legacy comment bytes are escaped to ASCII for the builder's UTF-8
source parser. IV, 12 rounds, all other permutation steps, feed-forward,
1024-bit rate, the extra block at 1023 residual bits, bit padding and the
existing fixed 64-byte output behavior are unchanged. Requested digest length
is still ignored. No XOF, other parameter, mode or specification repair.

## Validation

- Ordinary reference `tools/build_ngcc.py` O2 build, followed by actual
  `cmake --install`; installed library bytes match the ordinary build.
- Candidate built with unchanged `tools/arm_optimization.py build`, jobs 1.
  Metadata reports `Reference_Implementation` versus `AArch64_Assembly`.
  Full flags and actual source selection are retained in build receipts;
  the common module metadata truncates the displayed flags.
- Exact generated KAT parity: all 4,097 complete records at every bit length
  0..4096, plus the three large-message records in `KAT_2_23_Thunder-512.txt`.
  The large-message file uses the standard abbreviated message/seed format.
  The hash harness ignores `--count 100`; the complete file exceeds that
  requirement. Both generation runs exit 2/NOKAT because no submitted-vector
  comparator was supplied. This is generated parity, not an official-vector
  verification claim. The optional 2^33-bit and million-iteration KATs were
  not requested or run.
- Unmodified parent API verifier: 1,232 exact paired checks including output
  canaries, input immutability, unaligned byte offsets, requested lengths,
  zero bits, byte tails, rate/multiblock edges, return codes and post-call DRNG.
- Independent integer oracle: 300 guarded PHO/permutation states and 64
  complete bit-padded hashes, including the extra-block boundary.
- ASan/UBSan: 65,552 standalone complete `CryptHash` cases per side, lengths
  0..8193 bits and offsets 0..7, with input/output guards. Reference and
  candidate C hash/permutation code and harness are instrumented; the assembly
  is uninstrumented and checked with explicit guards. This does not claim
  sanitizer coverage of the module shim, DRNG or frozen timing runner.
- Valid full input allocations only; no NULL, negative length, physically
  short allocation, enormous-length or unsupported aliasing assertions.

## Performance

Frozen complete API runner, 56-byte message, 256 internal complete hash calls
per sample, 30 samples x 3 paired batches per side. Alternating batch order:
installed/candidate, candidate/installed, installed/candidate. Single thread,
not hard-affinitized. All 180 raw wall/CPU batch elapsed values, normalized
samples and complete public-buffer checksums are retained.

| Clock | Reference Mean / Median (us) | Candidate Mean / Median (us) | Reduction Mean / Median |
|---|---|---|---|
| Wall | 0.310042 / 0.312500 | 0.281760 / 0.281982 | 9.12% / 9.77% |
| CPU | 0.313021 / 0.312500 | 0.283681 / 0.285156 | 9.37% / 8.75% |

Unmodified r04 `review_hash_samples.py` recomputation: PASS. Both wall
reductions exceed 1%, and both CPU reductions are positive. This measures
complete hash API calls, not process launch, allocation or KAT generation.

## Review Package

`result.json` is schema 1 with `decision`, `id`, `parameter`, `baseline_head`,
`approaches`, `correctness`, `performance`, `artifacts` and `limitations`.
`source-manifest.json` binds selected source/dependency snapshots, libraries,
build receipts, the reused frozen runner and tool identities.
`proof-manifest.json` binds evidence paths to SHA-256; `FINAL-BINDING.json`
anchors the result, source/proof manifests and patch. `verify.py` checks the
binding and every retained proof file without rerunning formal timing.

`promotion.patch` adds four overlay files only. All binaries, complete frozen
archives and installation trees remain in this cache lane. Parent alone
applies and publishes the patch and performance rows; no main-repository edit,
commit, push or delegated worker was performed.

Infrastructure failures are retained: initial CRLF extraction, missing
`cmake` on PATH, patch packaging of the header's missing final newline, and
repeated copying of a read-only SDK header while sealing dependencies.
The extraction was corrected before building; installation used an existing
cached native CMake executable. Patch packaging preserves the header bytes.
