# RVA23 reference baseline data quality (measured on K3)

[中文](data-quality.md)

## Measurement platform

- 2× SpacemiT K3 Pico ITX (SSH: k3-board1, k3-board2), 8 cores @2.2GHz, `userspace` governor. Measurements are strictly pinned with `--cpu 2`, with affinity verified before execution and `scaling_cur_freq=2200000` checked before measurement.
- VLEN=256 (on-board `csrr vlenb` measurement =32); kernel 6.18.3; native Bianbu gcc 15.2.0. Reference modules use `-O2` and default `-march=rv64gc` (no RVV auto-vectorization; purely scalar baseline).
- See `evidence.environment` in `performance.json` for the actual ISA string and RVA23U64 deviations (`isa_profile: RVA23U64-subset`, missing Zacas/Zabha/Zicclsm; reference kernels do not depend on the missing extensions).
- Timer: `CLOCK_MONOTONIC_RAW`, resolution 1 ns.
- k3-board3 was unused because of Jenkins Spark load (load ~27). Boards 212/213 were idle in user space during collection (load ~2 came from kernel virtio queue threads in D state, rather than computation).

## Collection method

- Entry point: `python3 tools/performance.py baseline --id <id> --samples auto --cpu 2` for each candidate, with a separate process per candidate and serial execution on each board.
- Sharding: estimates from auto-sampling durations in the published aarch64 baseline balance 58 (212)/60 (213) candidates. sign-32 is skipped entirely under the policy.
- `auto` sampling: at least 3 and at most 30 samples per parameter, with a sampling wall-clock budget of 15 s (a single slow operation can exceed the budget). Warmup and correctness comparisons for each sample are outside the timed region. Signing/hash messages contain 56 bytes.
- The default CMake selection for kem-20/kem-35 contains only scalar integrated backends. Reference collection instead uses `--modules build/modules` (the module package selection includes reference); other candidates use the default path.
- Merging: `tools/merge_k3_baselines.py` uses the 589-profile list from the published aarch64 dataset as the canonical index and combines results across boards. Coverage validation: 119 candidates / 589 profiles / 580 pass / 0 missing.
- Successful samples total 13,549; operation statistics contain 1,707 rows.

## Excluded and restricted entries

- Excluded (5, sample count 0): sign-32 UVW-128/256/512 (excluded by project scope); sign-30 TRINE-512-Balanced/ShortSig (temporarily excluded because of long runtimes). TRINE-128/256 are measured normally.
- Officially restricted (4): sign-19 Phoenix-SM3-384f/384s/512f/512s (the authors' wide-output SM3 profiles are explicitly unavailable; experimental PQForge-Wide instances are measured separately).

## Portability fixes (riscv64)

1. `tools/compat/riscv/{immintrin,x86intrin}.h`: stub declarations for unused x86 includes in reference sources, following the aarch64 compatibility mechanism (sign-15, kem-01, etc.). Actual intrinsic use still causes compilation errors and requires explicit porting.
2. kem-12 (CTL): riscv64 gcc has no libquadmath and does not accept the `Q` literal suffix. The approach is equivalent to the aarch64 `__float128→long double` mapping (riscv64 long double is also IEEE binary128):
   - `tools/compat/riscv/quadmath.h` provides type/function mappings.
   - An empty stub `libquadmath.so` satisfies the Makefile's `-lquadmath` (all used quadmath functions are mapped by macros, with no actual symbol references).
   - Because vendor source hashes are pinned by upstream.json, `Q→L` literal rewriting is performed on copies in an isolated workspace (`sed -E 's/([0-9.])Q\b/\1L/g'`, only 3 ntru_solver.c files under REF paths). Outputs are copied back to vendor build directories; pinned sources remain unchanged.
   - Evidence: `receipts/kem-12.rewrite.diff` (rewrite diff), `receipts/kem-12.manual-build.log` (build log); `pqforge-ngcc test libCTL-257-512.so` PASS, with correctness checks passing for every collected sample.

## Interpretation notes

- Heavy profiles use N=3 (the auto lower limit): on K3, TRINE-256-Balanced takes ~843 s per sign and ~530 s per verify (44.8 s/29.6 s on aarch64; the K3 scalar implementation is about 18 times slower). The same sampling consideration applies to QCTM, NIIKE, Chinith, VDOO, and others. Interpret small-sample P95 together with N.
- Repeated measurements for some parameters reuse fixed input cases and are not independent random inputs.
- Very short operations may measure 0 ns; such values are retained as recorded and marked as timer-resolution limited (K3 resolution is 1 ns; this was not observed).
- Both boards have the same model and configuration but are physically distinct. Comparisons across candidates measured on different boards may reflect individual board differences. Subsequent scalar/optimized controls for an algorithm will be paired on the same board and core.
- Build receipts (input hashes, compilation commands, host): `receipts/k3-p21{2,3}-build.json`; module manifests: `receipts/k3-p21{2,3}-modules.json`. See `collection_origins_sha256` in `merge-report.json` for hashes of per-candidate collection directories. Complete process logs remain in caches outside the workspace (/tmp/k3-results).
