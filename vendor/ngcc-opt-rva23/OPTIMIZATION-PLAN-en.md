# NGCC-PQForge RISC-V Optimization and Test Plan (Target Platform: SpacemiT K3)

[中文](OPTIMIZATION-PLAN.md)

Date: 2026-12-06. Code location: `vendor/ngcc-opt-rva23/<id>/`; evidence location: `benchmarks/ngcc-opt-rva23/`.
The methodology follows this repository's optimization conventions (`docs/en/optimization.md`) and jdk-pqc RISC-V optimization experience (`~/jdk-pqc/results/deep-opt-20261204/优化方法与修复问题报告.md`).

## 0. Goals and Hard Constraints

- **Target platform**: physical K3 board `k3-p212` (SSH alias, key authentication), 8 cores @2.2GHz, VLEN=256 (`csrr vlenb` measured on board =32), kernel 6.18.3, native Bianbu gcc 15.2.0. The repository prohibits cross-compilation of reference/asm modules (CMakeLists.txt:122); **all official builds run natively on K3**.
- **Actual ISA** (measured from on-board /proc/cpuinfo): rv64gcv + zba/zbb/zbc/zbs + zvbb/zvbc/zvkb/zvkg/zvkned/zvknha/zvknhb/zvksed/zvksh/zvkt/zvfh and others. **No Zacas/Zabha** → not full RVA23U64. Constraints:
  1. Optimized kernels must not depend on Zacas/Zabha (jdk-pqc lesson: amocas implied by `-mcpu` once caused a K3 startup segmentation fault).
  2. Measurement evidence must record the actual ISA string + deviations from RVA23U64, without claiming the full profile (see Phase 0.4 gate adaptation).
- **K3-specific advantages** (correcting earlier understanding): `zvbc` (GF(2) carryless multiplication vclmul), `zvksed` (SM4), `zvknha/zvknhb` (SHA-256/512), `zvkned` (AES), `zvbb` (vrol/vror/vwsll/vbrev). Multivariate/code-based/SM4/AES/Keccak candidates all offer instruction-level opportunities.
- **Acceptance criteria** (same as aarch64): identical parameters, interfaces, and deterministic inputs; end-to-end acceleration **≥2.5× passes, 3.5× expected**; KAT passes for all parameters + byte-level differential tests for all APIs + integer oracles; archive negative results as measured, without cherry-picking.

## 1. Environment Facts (Verified)

| Item | Status |
|---|---|
| k3-p212 | Idle (load 2.0 comes from kernel vq threads in D state, not user workload); cpu2 `userspace` fixed frequency confirmed at 2.2GHz; 31G disk space remaining |
| k3-p213 / 214 | 213 has workload; 214 Jenkins Spark fully loaded (load 27) → **use only 212**, recheck before every measurement |
| On-board compiler | gcc 15.2.0; compilation succeeds with `-march=rv64gcv_zvbb_zvbc_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_zvksh_zvfh` |
| On-board cmake | **Missing** → `python3 -m pip install --user cmake` (Python 3.14 + pip 25.1 available); asm overlays themselves use make/link_rules.mk |
| Local cross GCC | `~/riscv_toolchain/toolchain/bin/riscv64-unknown-linux-gnu-gcc` (Xuantie 14.1.1), only for quick compilation smoke tests, not official artifacts |
| Local QEMU | `~/riscv_toolchain/qemu/bin/qemu-riscv64` (Xuantie 8.2.94, zhijiang CPU); user mode requires `-r 6.8.5` (host kernel 5.4 hwprobe disables ext_v); used for cross-validation across VLEN 128/256/512/1024 correctness matrices. **zhijiang zvk* coverage remains to be verified**; K3 is authoritative for kernels using missing extensions |
| Repository synchronization | rsync the worktree to the board (e.g. `~/zny-test/NGCC-PQForge/`); generate source hashes required for build receipts on board |

## 2. Phase 0: Infrastructure Wiring (Before Any Candidate Optimization)

Current state: CMake already points riscv64 `PQFORGE_OPT_SOURCE` to this directory (CMakeLists.txt:18–28), but selection/build/publication paths all hard-code aarch64.

1. **`tools/build_selection.py`** (~lines 109–111): generalize manifest paths to `ngcc-opt-${arch}/<id>/implementation.json`, enabling the rva23 asm backend.
2. **Create `tools/rva23_optimization.py`** (port `arm_optimization.py`): detect riscv64 host, CC=gcc (native on board), march as needed `rv64gcv_zvbb_zvbc_zvkb_zvkned[_zvknha_zvknhb|_zvksed]`, BACKEND=`RVA23_Assembly`; reuse PQF_REMOVE/PQF_ADD/PQF_INC/PQF_DEFS overlay hooks, symlink-isolated workspaces, and build receipts (input SHA-256/commands/source snapshot/host).
3. **CMakeLists.txt** dispatches asm branches to architecture-specific tools; **`tools/performance.py`** `assembly_jobs()` removes hard-coded `from arm_optimization import BACKEND`.
4. **Publication gate adaptation**: `tools/generate_performance_comparison.py` `measured_target()` currently requires `isa_profile: "RVA23U64"`. Minimal change: accept K3 measurement evidence (full ISA string + explicit deviations list: no Zacas/Zabha), and update this directory's README to state "target directory rva23, measured platform K3 (RVA23U64 subset)." Preserve auditability and hash/receipt validation.
5. **On-board environment**: rsync the repository, install cmake through pip, smoke-build 1 reference module with `build_ngcc.py` + replay `ngcc_kat` to confirm the baseline pipeline; check `perf_event_paranoid` (perf stat availability).
6. **Port differential/measurement tools**: `benchmark_rva23_optimization.py` (parameterize the arm version: --qualify, 30 samples×3 batches, paired scalar control); reuse the `api-parity.c` template directly.
7. **Pipeline rehearsal**: choose 1 minimal candidate (suggest sign-02 BiT single parameter or hash-33 Thunder), exercising "overlay build → ctest → KAT on both sides → api-parity → paired measurements → evidence archive." Label rehearsal artifacts pipeline-shakedown; exclude them from optimization results.

**M0 deliverable**: the tool changes above + 1 end-to-end rehearsal evidence directory.

## 3. Candidate Priorities (119 NGCC Candidates, Revised for Actual K3 Extensions)

### P1 First Batch (3 Candidates, Most Complete Templates and Best RVV Fit)
| Candidate | Hotspot Kernel | RVV Opportunity | Template |
|---|---|---|---|
| **kem-35 Scloud+** | Unstructured LWE matrix×vector mod 2^10 | 16-bit `vwmaccu` widening multiply-accumulate | Both avx2 + neon templates; clean ref kernel separation (matrix/sample/fips202x4/aes/sm3) |
| **sign-31 TSUOV** | GF(256) tensor UOV evaluation = byte dot products | `vwaddu/vwmaccu`; explore zvbc for GF multiplication | aarch64 `asm/dot4.S` (recent commit 3cc53fcb) |
| **kem-01 Aigis-Enc+** | Kyber-style NTT q=3329 | 16-bit Barrett/Montgomery butterflies | `ntt_exact.S/karatsuba/vector.S`; NTT kernel reusable with sign-01 |

### P2 Second Batch (4 Candidates)
- **sign-01 Aigis-Sig+** (Dilithium-style): NTT + Keccak + sparse multiplication + sampling, four templates, reuses the P1 NTT kernel.
- **sign-02 BiT**: q=7681 Montgomery butterflies, `butterfly.S/butterfly256.S` templates (f6ebdf43).
- **kem-26 NSS-HQC**: GF(2) sparse×dense polynomial multiplication → **direct zvbc vclmul opportunity**; aarch64 HQC-512 keygen precedent of 925× suggests substantial headroom.
- **hash-35 Wish + hash-22 Pavelor**: wide AES rounds → **zvkned vaesem/vaesef**; aarch64 already achieves 72×.

### P3 Third Batch (As Opportunities Arise)
- **sign-33 VDOO** (three F2 layers, binary_field.S, zvbc; heavyweight reference sign at 43s).
- **kem-20 MAMBA-Frost** (Frodo-style matrix multiplication + zvkned AES; 92,000 lines, isolate hotspots first).
- **sign-34 YuanYang.DSA** (Falcon-style NTRU-GPV NTT, shared kernels).
- **sign-19 Phoenix** (Keccak-f1600, zvbb vror in ρ, fused-kernel commit 52ab82af).
- **sign-05 Chinith / sign-13 GreatWall** (SM4 core → **direct zvksed opportunity**; promoted from the old "avoid" list because the extension is measured on K3).

### Avoid (With Reasons)
- Related-source sign-25/26/27, kem-31, kex-08: scalar GMP big-integer operations, poor RVV benefit.
- kem-32 QCTM: irregular Goppa decoding and no aarch64 template (reference keygen is expensive at 187s, but ROI is poor).
- kem-38/sign-32 UVW, TRINE-512: explicitly excluded by `metadata/ngcc/performance-policy.json`.
- kex-02/03/05/09: KEM-composition protocol wrappers; optimize the underlying KEM.
- Sub-millisecond lightweight candidates (kem-08/09/13 and others): low ROI, defer.

## 4. Standard Per-Candidate Workflow (7 Steps, Publish Adopted Sources and Compact Evidence)

1. **Baseline profiling**: native K3 reference build; use perf record (when permitted) or timing decomposition to locate hotspots; retain a baseline with `performance.py baseline --id <id> --parameter <p> --samples 30`.
2. **Kernel design**: compare aarch64 asm templates + jdk-pqc RVV experience (5-instruction Montgomery reduction, per-stage generated "contiguous vs gather" decisions, byte planes avoiding unaligned accesses, explicitly independent temporaries for register aliases). Prefer VLEN-independent code (driven by vsetvli); declare mandatory VLEN=256 assumptions explicitly in implementation.json/README. **No Zacas/Zabha dependency**.
3. **Overlay implementation**: `vendor/ngcc-opt-rva23/<id>/{implementation.json, asm/*.S, glue/*.c}`, preserving NGCC interfaces and parameter-specific replace mappings through overrides.
4. **Build**: native K3 `rva23_optimization.py build` → build receipt (SHA-256 of all inputs, compilation commands, source snapshot, host information).
5. **Correctness** (all checks must pass):
   - ctest `assembly_<id>` cases.
   - `test_ngcc_kats.py` all-parameter KAT replay, matching vectors generated by candidate/installed modules (`--kat-sha kat.sha256` frozen manifest).
   - api-parity differential tests: dlopen baseline/candidate .so files, compare **every exported API** output byte per call under the same seed + DRNG state + 0xA5 guard sentinels; integer/arithmetic oracles.
   - Signatures additionally reject modified messages; KEMs compare shared secrets (docs/en/ngcc.md).
   - Optional cross-validation: local Xuantie QEMU zhijiang VLEN 128/256/512/1024 matrix (`-r 6.8.5`).
6. **Performance**: paired `--qualify` measurements, 30 samples×3 batches, separate process per variant, alternating AB/BA, `taskset -c 2` affinity, verify 2.2GHz before measurement; end-to-end (KEM keygen+encaps+decaps / signature keygen+sign+verify / hash API) + per-API reports; separate short/medium/long inputs. Measure vectorization fixed overhead and small-input break-even, setting size thresholds when needed (base64 lesson: negative benefit at 24B → 48B threshold). **Fewer instructions ≠ faster**: use perf stat cycles/instructions to verify CPI (array-hash lesson: instructions 0.72× but CPI 1.38→1.93, net regression). Below 2.5×, iterate or record negative results as measured.
7. **Publication**: retain adopted overlay sources, final `comparison.csv` (backend=RVA23_Assembly), and K3/toolchain/ISA/VLEN conditions in compact README notes. Organize compact evidence under `evidence/<候选 ID>/`, with at most 100 KB (100,000 bytes, all parameters and subdirectories combined) per algorithm; publish after passing `tools/check_evidence_size.py`. Raw samples, complete KATs, source/binary snapshots, per-command receipts, rejected attempts, and previous archives remain in a cache outside the workspace; reference results remain separately in `benchmarks/ngcc/rva23/`.

## 5. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Shared board contention | Use 212 only; **before every measurement check for other people's high-load processes and wait if present** (core pinning does not isolate memory bandwidth/LLC); see section 9.2 |
| RVA23U64 publication gate vs K3 missing Zacas/Zabha | Minimal Phase 0.4 adaptation + truthful deviation list in evidence and explicit README declaration |
| No on-board cmake | Install via pip --user; asm pipeline itself uses make, only ctest needs cmake |
| Unknown zhijiang QEMU zvk* coverage | Verify in Phase 0; K3 is authoritative for kernels using missing extensions; QEMU runs only covered VLEN matrices |
| Restricted perf permissions | Check perf_event_paranoid; if unavailable, use timing decomposition + static instruction-count estimates, stating evidence strength |
| Large candidates (Frost 92,000 lines) | Isolate hotspots first; overlay only hotspot files; downgrade/skip ineffective attempts and archive reasons |
| Unequal rejection-sampling workloads | Fix ngcc_seed and use identical seed/DRNG for baseline and candidate, ensuring identical sampling paths |

## 6. Milestones

- **M0**: infrastructure wiring + pipeline rehearsal (1 minimal candidate end-to-end).
- **M1**: three P1 candidates (Scloud+, TSUOV, Aigis-Enc+) meet the target and are archived; first comparison.csv data.
- **M2**: four P2 candidates (Aigis-Sig+, BiT, NSS-HQC, Wish/Pavelor).
- **M3**: P3 as opportunities arise + complete comparison.csv and compact notes.

Each milestone delivers current adopted overlay code, final comparison updates, and necessary explanations, committed after confirmation. Complete validation materials remain in a cache outside the workspace.

## 7. Measured and excluded attempts (negative results, archived honestly)

All of the following were measured on the K3 board, cpu2, through the paired
protocol. They either miss the 2.5x acceptance bar or are a net loss, and are
**not adopted**. Sources and raw samples stay in the out-of-workspace caches
`~/pqf-rva23-rejected/` and `~/pqf-rva23-evidence/`.

| Candidate / attempt | Measured end-to-end | Conclusion and reason |
|---|---|---|
| hash-16 LLH-256 / LLH-512: fully register-resident scalar permutation (24 state GPRs, chi in 4 scratch regs, linear layer via the in-place parity trick X=A^B^C^D, four 6-cycle permutations fused with the SIGMA rotations, rounds fully unrolled with RC folded) | 1.384x / 1.266x | 501 differential cases each pass, but the kernel needs ~152 instructions per round at IPC~2.2 while the reference itself runs ~97 cycles/round. The instruction count is already near the floor for this structure; the RVV route is blocked by the mix layer's cross-lane dependencies (measured vrgather: ~43 cycles at m4, ~146 at m8). LLH-768/1024 have 288/384-byte states that do not fit in GPRs at all. |
| sign-34 YuanYang.DSA: shared hardware SM3 wired into auxfunc.c | 1.002-1.015x | SM3 is not on its hash-API hot path. |
| sign-34 YuanYang.DSA: also wire the second, contract-identical sm3_bit_compress in drng.c | 1.088-1.161x (sign 1.24-1.26x, verify 1.54-1.60x, keygen 1.00-1.08x) | Still below the bar. perf on the yuanyang-2048 baseline: keygen dominates end-to-end and its cost is a software big-integer library (bigint_mul_quadratic 21.5%, bigint_fast_normalize* 14.7%, bigint_add/sub/mul_scalar ~5%) plus a floating-point FFT (sincosf32x 5.0%, llrintf32x 1.4%) and the NTTs (~15%); sm3_bit_compress is only 11.2%. By Amdahl, even a 3x bigint win caps end-to-end near 1.4x. |
| hash-21/28/29/34 etc.: wire the SM3 inside drng.c | 0.85-1.10x | Their SM3 only serves the DRNG and is off the hash path, so the wiring is pure overhead. |
| sign-02 BiT: shared hardware SM3 | 0.993-1.001x | Same: SM3 is not hot. |
| XRH: recompute sbox expression trees to eliminate spills | 0.64x | Recomputation costs ~45 ops/group vs ~25 originally, more than the reference's L1-resident spills. **Eliminating spills is not the same as getting faster.** |
| WChain: per-round assembly kernel | 0.919x | Per-round call/ret plus callee-saved spills defeat gcc's cross-round register residency. |
| Cuishen: fused round kernel | 1.255x | Passes a 200-block oracle but the gain is insufficient. |
| Cuishen: pointerize key_schedule | 0.856-0.914x | Defeats gcc register promotion, and sizeof(m) changes from 16 to 8. |
| Neulaser: remove the division via a 2^32-5 fold | 0.996-1.075x | Verified equivalent over 2M random uint64, but the reference's division was never the bottleneck. |
| ZC-1280/1536: RVV m8-gather permutation | 0.05x / 0.52x | Gather cost scales with LMUL, not vl. Scalar register residency instead gives 5.5-8.9x on 1536 (adopted). |
| Eijen: m8 gather plus frequent m2/m8 vsetvli toggling | 1.15x | An m2 dual-bank layout (each sigma position vector comes from exactly one other) gives 2.54-2.60x (adopted). |
| DTRU-Prime | 0.996x | No gain. |
| kex-06 `pqf_nike_conv64_acc`: split b into 2 disjoint m2 / 4 disjoint m1 chains to hide load-to-use latency | 0.94x / 0.85x (chain split); m4 unroll-by-8 only 1.02x | Microbenchmark (200000 calls per variant, cpu2, all first passing a 4096-MAC correctness check): m4 single chain 1343 cycles/block, m2 two chains 1425, m1 four chains 1592, m4 unroll-4 1323, unroll-8 1316. The kernel is **throughput-bound, not latency-bound**, so shrinking LMUL only adds instructions. At 0.321 cycles/MAC it is already near the m4 4-beat floor; no substantive optimization point. |

**Methodology distilled**: the large wins come where the reference itself is
spill/memory-bound (MoFang 1059 cycles/round -> 12.7x, ZC-1536 586 -> 8.9x).
When gcc already compiles the reference to IPC 2.5-3.8 (Cuishen 27 cycles/round,
ZC-1280 51 cycles/round, LLH ~97 cycles/round), a scalar rewrite has little room.

## 8. Coverage audit (keyed on modules, not instance names)

Parameter coverage must be judged by **`.so` module path**, not instance name:
`performance.json` contains both one module under several instance names
(`MITO_1_128` vs `Mito-1-128`, `UVW_KEM_128`, `NEV_AKE_*_ICCS`) and one instance
name spanning several modules (kem-40's `YuanYang-KEM` maps to yuanyang-512/1024/2048).
Comparing by instance name produces many false gaps.

Audit basis: `covered modules = {modules reached from CSV parameters via the
instance->module map}`; gap = all modules of the candidate minus covered.
Separately compare `implementation.json`'s `parameters` against the published CSV
parameters - **declared in config but never published** is a distinct gap class
that needs only build + qualify + publish, no new code.

### Closed

| Candidate | New modules | Approach |
|---|---:|---|
| kex-03 CreTAKE | 19 | All 25 instances' protocol auxfunc.c/drng.c are byte-identical after normalization, so one glue pair via `default.replace` covers all; refutes the old evidence's "K2S/S2K/S2S are libc-bound, excluded" |
| hash-18 MEGASCON | 6 | The XOF sources' first substantive difference from the plain parameter is after the permutation, so the same transformation applies directly (2 declarations + 3 scalar calls -> 2 asm calls) |
| hash-33 Thunder | 3 | The three XOF share one instance file whose permutation region matches Thunder-512 line for line; splice the verified permutation onto the XOF's own tail |

### False gaps (no action)

kem-40 (one instance name spanning 3 already-covered modules), and alias-only
"gaps" in kem-23, kem-33, kem-38, hash-14, hash-19, kex-07, sign-07.

### Blocked: no reference module on the board matches the published sha

hash-07 Dragon (all 6 modules differ; the in-tree rebuild differs too), sign-14
Lynxer, kem-38 UVW, sign-29 Tins512.
**Do not pair against a non-matching baseline, and do not modify
`performance.json` to make it fit**; hash-07's XOF glue was prepared and reverted.

### Still needs new kernels

hash-11 Garnet (7: `Garnet_768.c`/`Garnet_1024.c` and four capacity variants are
independent, and dispatch selects by digest_len_bits, so replacing `Garnet_512.c`
does nothing for the 768/1024 instances); sign-05's ublockith/vistrutith (6:
different algorithms from the covered sm4th); kem-12 CTL-257-512 / CTL-769-1024
(2: `ntru_solver.c` constants are derived per parameter set).

### Measured and excluded

kem-14 DTRU-Prime: 0.996x, no gain.

## 9. TODO: port memory/size collection to RVA23

The aarch64 side now measures heap workspace, live heap, stack watermark, RSS and
output sizes (`benchmarks/ngcc/memory/aarch64/`,
`benchmarks/ngcc-opt-aarch64/memory/`, a 589-row combined table). **RVA23 has no
equivalent data yet**; the capability needs porting.

Blockers found by inspection:

- `tools/memory.py` is **macOS ARM64 only**: around line 416 it hard-guards
  `platform.system() != "Darwin" or platform.machine() not in ("arm64","aarch64")`,
  builds probes with `clang -dynamiclib`, and around line 163 globs
  `vendor/ngcc-opt-aarch64/*/implementation.json`.
- `tools/memory/heap_darwin.c` (129 lines) uses macOS malloc introspection ->
  needs a Linux/glibc equivalent (`mallinfo2` / `malloc_info`) for heap workspace
  and live heap.
- `tools/memory/stack_arm64.S` (18 lines) is an ARM64 stack-watermark probe ->
  needs a RISC-V version.
- `tools/memory/rss_calibration.c` (18 lines) uses `getrusage` and is portable,
  but **`ru_maxrss` is bytes on macOS and KB on Linux**; units must be explicit.
- `tools/memory/runner.c` (248 lines) is likely mostly portable; audit it.
- `tools/generate_memory_comparison.py` defaults `--target` to aarch64 and
  **hardcodes aarch64 paths** in the generated README/link text (around lines
  285-306); make it target-aware.

Deliverables: `benchmarks/ngcc/memory/rva23/` and
`benchmarks/ngcc-opt-rva23/memory/` with
modules/operations/sizes/samples/statuses/summary/comparison/environment and
bilingual READMEs, wired into the root README and overview navigation the same
way aarch64 is.

Measurement discipline: k3-p212 only, cpu2 pinned, no concurrent load, full
validated flow per configuration, timeouts recorded rather than hidden.

**Basis difference that must be stated**: the aarch64 figures were collected on
macOS (M4 Pro, Apple allocator); RVA23 will be Linux/glibc on K3. Heap, stack and
RSS semantics differ across OS and allocator, so **the two platforms' memory
figures must not be presented as directly comparable**. Both READMEs and
`environment.json` must state the platform and allocator basis.

### 9.1 Parallel collection plan (verified against the board)

All three metrics are **process-private** - heap uses a per-process mmap'd malloc
record table, stack uses a private `mmap`'d 128 MiB stack, RSS reads
`getrusage(RUSAGE_SELF)` - so parallel processes **do not corrupt each other's
values**, and memory collection does not need timing accuracy. Four processes
pinned to separate cores is viable.

Measured on k3-p212:

- **No NUMA** (single socket). The real topology trap is **heterogeneous
  clusters**: `cpu0-7 = X100 @2.2GHz`, `cpu8-15 = A100 @1.8GHz`. **Never mix
  clusters.**
- **`vq0` runs on cpu6 and `vq1` on cpu7** (the two D-state kernel threads);
  cpu7 carries ~939M interrupts versus ~255-380M on cpu0-6.
- So **do not use cpu6/cpu7**, and avoid cpu1 (lgx). Recommended: **2/3/4/5**, or
  **0/3/4/5** if cpu2 must stay free for timing.

Required safeguards:

- `memory.py`'s `timeout_plan` budgets from the timing CSVs; 4-way bandwidth
  contention lengthens wall time and **marking a completable config as `timeout`
  is data loss**. Inflate timeout budgets by at least the parallelism factor
  (prefer more), or judge against CPU time.
- Record parallelism and core assignment in `environment.json` for auditability.
- Stack mode paints ~128 MiB per process (4 concurrent ~512 MiB resident; the
  board has ~29 GB available) and is the dominant bandwidth consumer -
  **stack mode can run at lower parallelism than heap/RSS mode**.
- **Never overlap with timing runs**: bandwidth contention invalidates cpu2
  timing even though the timing process is pinned. Schedule separately.
- Keep `worker_threads` at 1: glibc per-thread arenas would change heap metrics.

Additional macOS-only API to port: `runner.c` uses
`pthread_get_stackaddr_np` / `pthread_get_stacksize_np`, which do not exist on
Linux; use `pthread_getattr_np` + `pthread_attr_getstack`.

### 9.2 Mandatory pre-measurement check

**Before every measurement on the board, check whether 212 has other people's
high-load processes; if it does, wait instead of starting.** Pinning a core only
guarantees your own placement - it does **not** isolate shared memory bandwidth,
LLC or the memory controller. Someone else saturating another core still
distorts your timings.

Pre-flight commands (run on k3-p212):

```sh
uptime                                                        # load trend
ps -eo user,pcpu,pmem,etime,comm --sort=-pcpu | awk 'NR>1 && $2>5'   # who is burning CPU
ps -eo user,pcpu --no-headers | awk '{n[$1]++;c[$1]+=$2} END{for(u in n) printf "%-12s %3d %6.1f%%\n",u,n[u],c[u]}' | sort -k3 -rn
ps -eo pid,user,stat,pcpu,comm | awk '$3 ~ /^[RD]/ && $4>5'    # R/D state hot processes
```

Decision and handling:

- Only your own measurement processes plus idle system daemons (0% CPU) -> clear to measure.
- **Another user's** hot processes (e.g. lgx), or unexplained high load -> **wait** and re-check
  periodically. Do not preempt and do not kill anyone else's processes.
- The `vq0`/`vq1` kernel D-state threads are resident on cpu6/cpu7 and contribute ~2.5 to uptime's
  load. That is **known background, not contention** - but do not use those cores for measurement
  or parallel collection.
- The load number alone is not sufficient: you must see **whose** processes they are. A high uptime
  caused entirely by your own measurement is normal.

This applies equally to parallel memory collection (see 9.1): parallelism only amplifies bandwidth
contention, so the pre-flight check matters more, not less.
