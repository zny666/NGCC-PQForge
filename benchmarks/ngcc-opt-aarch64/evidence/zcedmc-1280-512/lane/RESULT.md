# ZC-EDMC-1280-512: PROMOTE

Frozen HEAD: `fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73`. One scalar AArch64 arithmetic approach; ordinary `tools/arm_optimization.py` build. Only hash-32 / ZC-EDMC-1280-512 is selected.

The register-resident leaf preserves iota, five-lane chi, both rho steps and theta, all twelve constants and their ordering. Original C bytewise utilities, API, padding, domain, output selection and DRNG remain byte-identical. EDMC absorption is six rounds, old-capacity XOR, then six rounds; squeezing uses twelve rounds. Prior reference verification and reproduction files remain unchanged.

## Complete API Timing

56 message bytes, 256 complete calls per sample, 30 samples in each of three paired alternating-order batches. All 90 samples per side and native wall/CPU elapsed batches are retained. Hash and end-to-end describe the same complete API call.

| Clock | Reference Mean / Median (us) | Assembly Mean / Median (us) | Reduction Mean / Median |
|---|---:|---:|---:|
| Wall | 0.197866016 / 0.197105469 | 0.172084983 / 0.169757812 | 13.0295% / 13.8746% |
| CPU | 0.200260417 / 0.199218750 | 0.175043403 / 0.171875000 | 12.5921% / 13.7255% |

Parent `review_hash_samples.py` gate: PASS. Full digest bytes and public checksums are bound in `formal-full-checksums.json`. No timing rerun.

## Correctness

4097 complete generated KAT records plus three large-message records per side have exact file parity. NOKAT identifies the absence of submitted official-vector comparison. Parent guarded API checks: 3712, including supported bit/rate/squeeze edges, full output bytes, return codes, immutable input and post-operation DRNG.

Independent lane oracle: 5488 permutation cases and 348 complete digests. Unmodified parent integer oracle: 300 complete digests per library. ASAN/UBSAN: 19,567 cases per side, identical full checksum, covering C API, portable utilities and harness/oracle. Assembly is checked with explicit state/output guards and 1,300 ABI probes.

## Review Artifacts

`result.json` schema 1 records decision, exact identity, baseline, approach, correctness, performance and artifact paths. `source-manifest.json` binds actual Make-selected dependencies, external headers, unchanged tools, compiler/linker argv, ordinary O2 flags, library hashes, ABI and frozen runner provenance. `proof-manifest.json` binds evidence bytes; `commands.json` retains commands, exits and complete stdout/stderr.

`promotion.patch` adds five overlay files only. Parent applies, independently rebuilds, publishes and commits. Main repository bytes and status remain unchanged. Binaries and complete archives remain in cache. Test scope excludes unsupported pointer/length/alias cases and uses no hard CPU affinity.
