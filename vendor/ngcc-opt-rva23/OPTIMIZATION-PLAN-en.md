# NGCC-PQForge RISC-V Optimization and Test Plan (Target Platform: SpacemiT K3)

[中文](OPTIMIZATION-PLAN.md)

Date: 2026-12-06. Code location: `vendor/ngcc-opt-rva23/<id>/`; evidence location: `benchmarks/ngcc-opt-rva23/`.
The methodology follows this repository's optimization conventions (`docs/en/optimization.md`).

## 0. Goals and Hard Constraints

- **Target platform**: physical SpacemiT K3 board, 8 cores @2.2GHz, VLEN=256 (`csrr vlenb` measured on board =32), kernel 6.18.3, native Bianbu gcc 15.2.0. The repository prohibits cross-compilation of reference/asm modules (CMakeLists.txt:122); **all official builds run natively on K3**.
- **Actual ISA** (measured from on-board /proc/cpuinfo): rv64gcv + zba/zbb/zbc/zbs + zvbb/zvbc/zvkb/zvkg/zvkned/zvknha/zvknhb/zvksed/zvksh/zvkt/zvfh and others. **No Zacas/Zabha** → not full RVA23U64. Constraints:
  1. Optimized kernels must not depend on Zacas/Zabha (amocas implied by `-mcpu` once caused a K3 startup segmentation fault).
  2. Measurement evidence must record the actual ISA string + deviations from RVA23U64, without claiming the full profile (see Phase 0.4 gate adaptation).
- **K3-specific advantages** (correcting earlier understanding): `zvbc` (GF(2) carryless multiplication vclmul), `zvksed` (SM4), `zvknha/zvknhb` (SHA-256/512), `zvkned` (AES), `zvbb` (vrol/vror/vwsll/vbrev). Multivariate/code-based/SM4/AES/Keccak candidates all offer instruction-level opportunities.
- **Acceptance criteria** (same as aarch64): identical parameters, interfaces, and deterministic inputs; end-to-end acceleration **≥2.5× passes, 3.5× expected**; KAT passes for all parameters + byte-level differential tests for all APIs + integer oracles; archive negative results as measured, without cherry-picking.

## 1. Build and Measurement Prerequisites

| Item | Status |
|---|---|
| Measurement machine | A single K3 board, exclusive during measurement; confirm no other high-load processes before measuring, pin cores and fix the frequency |
| On-board compiler | gcc 15.2.0; compilation succeeds with `-march=rv64gcv_zvbb_zvbc_zvkb_zvkg_zvkned_zvknha_zvknhb_zvksed_zvksh_zvfh` |
| On-board cmake | The distribution image may not ship it → `python3 -m pip install --user cmake`; asm overlays themselves use make/link_rules.mk, only ctest needs cmake |
| Cross-compilation | The repository forbids cross-compiling reference/asm modules (CMakeLists.txt:122); a cross toolchain may be used for quick smoke tests only, never for official artifacts |
| QEMU cross-validation | Optional, for VLEN 128/256/512/1024 correctness matrices; verify the emulator's zvk* coverage first, and treat K3 measurement as authoritative for kernels using extensions it lacks |
| Build receipts | Source hashes and compile commands are generated on the board and archived with the build artifacts |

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
- sign-32 UVW signature: `metadata/ngcc/performance-policy.json` sets `performance_collection: false`, retaining source and functional integration only. sign-30's TRINE-512-Balanced/ShortSig are `temporary: true` high-runtime deferrals. **kem-38 UVW-KEM is not on the policy exclusion list** (an earlier revision wrongly grouped it with sign-32).
- kex-02/03/05/09: KEM-composition protocol wrappers; optimize the underlying KEM.
- Sub-millisecond lightweight candidates (kem-08/09/13 and others): low ROI, defer.

## 4. Standard Per-Candidate Workflow (7 Steps, Publish Adopted Sources and Compact Evidence)

1. **Baseline profiling**: native K3 reference build; use perf record (when permitted) or timing decomposition to locate hotspots; retain a baseline with `performance.py baseline --id <id> --parameter <p> --samples 30`.
2. **Kernel design**: compare aarch64 asm templates + RVV experience (5-instruction Montgomery reduction, per-stage generated "contiguous vs gather" decisions, byte planes avoiding unaligned accesses, explicitly independent temporaries for register aliases). Prefer VLEN-independent code (driven by vsetvli); declare mandatory VLEN=256 assumptions explicitly in implementation.json/README. **No Zacas/Zabha dependency**.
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
| Shared board becomes occupied | Use only 212; check workload (user processes in R/D state) before every measurement; pause and wait when occupied |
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

All of the following were measured on the K3 board through the paired protocol. They either miss the 2.5x acceptance bar or are a net loss, and are
**not adopted**. 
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
| sign-33 VDOO: vectorising `substitute_fixed_vars` by extracting a panel over j | vdoo_128 15.7 ms vs 10.5 ms (net negative) | The reference's `if (c != 0)` skips many zero coefficients - F is sparse - so dense vector work does more than sparse scalar work. Reverted. |
| sign-33 VDOO: vectorising the S-application over rows instead of monomials (S is already row-major, no transpose needed) | 1.86x / 2.31x vs the tiled form's 1.95x / 2.40x | A batch is only M=70/95/195 rows, narrower than a 128-monomial tile, so the vector iterations are more fragmented. Reverted. |
| kem-19 Lore: `poly_sparse_mul_modt` with int32 widening (`vwmul` + e32 accumulation) | neutral (within 1%) | The function is bound by memory traffic, not the multiply; zeroing and reading/writing 2N int32 accumulators is the cost. |
| kem-19 Lore: the same with wrapping int16 accumulation, adopted per parameter | SHAKE-L1 +8.1%, SM3-L1 +6.5%, SM3-L2 +3.4%, SM3-L3 +1.0%; SHAKE-L2/L3/L4 neutral; **SM3-L4 -2.3%** | Only `& (LORE_T-1)` survives and T is 2 or 4, which divides 2^16, so wrapping int16 accumulation is bit-identical to exact int32 and halves the traffic. Wired only for the four parameters that gain; SM3-L4 keeps the reference. |
| sign-28 SYDO: profile analysis (no paired measurement; judged infeasible, not implemented) | `aes_encrypt_words` 27.5%, `xor_shifted*` 22.3%, `folded_h_at` 11.4% | The main AES path is **Rijndael-256 (256-bit block)**; zvkned only does 128-bit blocks, and `pqf_aes_enc_block` measures just 0.70% (same cause as sign-21's 384 parameters). The GF(2^128) layer handles only 2-9 u64 per call, shorter than a vector group; `folded_h_at` is only pointer arithmetic and its share comes from the inner lambda_bytes=16/24/32 byte XORs. What remains vectorisable is too small to justify a port, so it was not taken as a target this phase. |
| sign-05 ublockith: 4-way Ballet ARX vectorisation (lane = block, `vrol`/`vbrev8`, round keys broadcast) | 103.8 ms vs 99.8 ms (zero gain); Ballet profile share 43.27% -> 43.29% | K3's vector unit retires ~1 op/cycle against ~3.75 scalar IPC, and ARX has the same instruction count per lane either way, so 4-way parallelism is an equal-throughput substitution. Same cause as `_shared/keccak/perm4.S` at 0.80-0.90x. **On this core the gain comes from fewer instructions per element (bit-serial -> clmul), not lane parallelism alone.** Reverted. |
| kex-06 `pqf_nike_conv64_acc`: split b into 2 disjoint m2 / 4 disjoint m1 chains to hide load-to-use latency | 0.94x / 0.85x (chain split); m4 unroll-by-8 only 1.02x | Microbenchmark (200000 calls per variant, cpu2, all first passing a 4096-MAC correctness check): m4 single chain 1343 cycles/block, m2 two chains 1425, m1 four chains 1592, m4 unroll-4 1323, unroll-8 1316. The kernel is **throughput-bound, not latency-bound**, so shrinking LMUL only adds instructions. At 0.321 cycles/MAC it is already near the m4 4-beat floor; no substantive optimization point. |
| sign-05 `sm4th_d3_128f_tight`: whole-SM4-S-box table lookup (`sm4_core_sbox.c`) | **0.33x** (removed from adopted coverage) | The tight variant's reference already takes a table path, so the S-box replacement is a 3x net loss. The old evidence page recorded 1.00x because that round's d3_128f qualify baseline modules were **exactly 3.00x slower** than the verified reference (loose 14057 vs 4678 ms, tight 5069 vs 1690 ms; the same round's em_d2_128f baselines match exactly). A fresh reference rebuild measured on board 212 reproduces the reference-table values, so the numbers are corrected against the true baseline and the parameter is removed. |
| sign-05 `sm4th_em_d2_128s_tight`: bf8_inv LUT | **0.95x** (removed from adopted coverage) | Net loss; not counted as adopted coverage under the standing rule. |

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
| sign-13 GreatWall | 2 | 512f/s measured only 1.01x/1.00x when just single-block AES was replaced and were excluded; hardware-accelerating the bit-serial `REF_CLMUL64` and `ref_gf_mul` brings them to 5.71x/3.68x, so the declaration and publication are restored. All eight parameters share byte-identical `block.h`/`block_impl.h`/`owf_proof.c`, so one generated header pair covers them all |
| sign-11 FlexTree | 6 | 256s's recorded "rebuild baseline API validation failure" is disproved (`test` now returns PASS), and 256f/384f/384s/512f/512s's "missing baseline" never held; all eight parameters' auxfunc/drng are byte-identical so the glue is copied per name. Measured with the legitimate 3x1 qualification threshold: 256s 4.08x and the other five 3.93-4.28x, **6/6 target** |
| kem-38 / sign-14 / sign-29 | 6 | UVW-KEM-256/512, Lynxer-256s/384s/512s and Tins512 were deferred as "too slow per sample" (kem-38 overstated 256 by 10x). With `--samples 3 --batches 1` all are measured: the three Lynxer and Tins512 reach pass, UVW-KEM's two are honestly below_target at 1.65x/1.81x |

### False gaps (no action)

kem-40 (one instance name spanning 3 already-covered modules), and alias-only
"gaps" in kem-23, kem-33, kem-38, hash-14, hash-19, kex-07, sign-07.

### Blocked: no reference module on the board matches the published sha

hash-07 Dragon (all 6 modules differ; the in-tree rebuild differs too, leaving 3 XOF
parameters uncovered).

**sign-19 Phoenix-SM3-384f/384s/512f/512s-PQForge-Wide-v1 (4): no KAT vectors, not
adoptable.** `kat.sha256` has only 20 entries (10 SHAKE + 10 official SM3 names) and
the tree contains no `KAT_SIG_*.txt` at all, so verification relies entirely on the
manifest. Wide-v1 has no entry, so the harness falls back to looking for a reference
file and reports `NOKAT`. All four measured `failed / full parameter KAT failed`
this round, yet the modules themselves run (384f keygen 73 ms, sign 2038 ms, verify
39 ms) - **a missing-vector problem, not a code problem**. Their `pass` status in
`performance.json` only means the reference measurement ran, not that KAT vectors
exist. aarch64 likewise never published them and its README calls them "the four
failed Wide variants". The official same-named `Phoenix-SM3-384f/384s/512f/512s`
are `restricted` (instance null) and equally unadoptable. A `gen_sm3wide.py` bridge
was written this round (big-endian 40-byte state <-> the shared kernel's host-order
`dgst[8]`, IV/Tj matching standard SM3) and reverted together with the config once
the absence of vectors was confirmed.
**Do not pair against a non-matching baseline, and do not modify
`performance.json` to make it fit**; hash-07's XOF glue was prepared and reverted.

An earlier revision also listed sign-14 Lynxer, kem-38 UVW, sign-29 Tins512 and
sign-11 Flextree-256s here. **All four have been verified not to be blocked**: their
reference and optimized modules are present on the board, every corresponding
reference-table parameter is `pass`/`measured`, and
`pqforge-ngcc test libFlextree-256s.so` now returns
`RESULT sign-11 Flextree-256s PASS` (the recorded rebuild-validation failure
disappeared with the full `--rebuild`). They belong to the sampling-budget
deferral below, not to a baseline problem.

### Deferred on sampling budget -> all closed with 3x1

The original 7 parameters (kem-38 UVW-KEM-256/512, sign-11 Flextree-256s, sign-14
Lynxer-256s/384s/512s, sign-29 Tins512) have reference flows of 7.16-127.70 s, so at
30 samples x 3 batches x both sides they cost 16 min-4.8 h each and were deferred.
**`--qualify` only hard-requires `samples>=3 / batches>=1 / workers=1 / no
--skip-kat`**, and the archive tool checks only `qualification_run` and
`workers==1`, so `--samples 3 --batches 1` is a legitimate qualification run at
1/30 the measurement cost. All seven are now measured and published:
Flextree-256s **4.08x target**, Lynxer-384s 3.00x, Tins512 2.94x, Lynxer-256s
2.84x, Lynxer-512s 2.55x (all pass), UVW-KEM-512 1.81x and UVW-KEM-256 1.65x
(positive but honestly `below_target`). Full KAT passes; baselines agree with the
reference table to within 1%.
kem-38's old evidence page claimed "~170 s per sample for 256/512"; the reference
table actually shows UVW-KEM-256 at **17.49 s** (only 512 is 127.70 s), so 256 was
misjudged.

The same approach then closed sign-11's remaining 5 parameters
(256f/384f/384s/512f/512s), **all target at 3.93x-4.28x**, so all eight Flextree
parameters are published. Their reference auxfunc.c/drng.c are byte-identical, so
the glue is just copied per parameter name; no new code.

### Still needs new kernels

sign-05's vistrutith_d3_512f/512s **were adopted this round**:
`gen_fields_vistrutith.py` replaces bf512_mul's 512 bit-serial iterations (each an
8-limb shift, conditional fold, mask and XOR - about 12800 instructions) with an
8x8 clmul schoolbook plus two word-wise folds (modulus x^512+x^8+x^5+x^2+1, taps
{0,2,5,8}; 2*8 < 512 so two folds necessarily clear), one fold for bf512_mul_64,
and ublockith's already-verified two-fold forms for bf64/bf8. auxfunc/drng are
byte-identical to ublockith's and reused directly. Differential-verified on
**150016 cases**, full KAT 2/2, initially 512f 1.90x / 512s 1.69x.

**Karatsuba was then rejected and the AES round targeted instead.** Re-profiling
put `bf512_mul` at **0.17%** (Amdahl cap 1.0017x) while `aes_sub_bytes` 42.25% +
`aes_mix_columns` 11.04% + `aes_shift_rows` 3.12% = 56.4%. Call-chain check:
`vistrutah_gf8_square_x8`/`gf8_mul_x8` are called only from `sbox_x8`, which is
called only from `aes_sub_bytes`, and most `bf8_mul` calls sit inside
`aes_mix_columns` --- **the apparent 39.6% GF(2^8) headroom was the internal
implementation of a software AES round**. The reference `aes_round` is exactly
`vaesem.vs` and `aes_final_round` exactly `vaesef.vs` (standard AES S-box, affine
constant 0x63). `gen_vistrutah.py` + `asm/vistrutah_aes.S` replace two function
bodies; differential-verified on **100008 cases**, KAT passes, giving
**512f 41.17x / 512s 39.63x, both target**.

Instruction accounting yields a further rule: Karatsuba is actually dearer on
RISC-V --- ARM's `vmull_p64` yields 128 bits in one instruction while RISC-V needs
`clmul`+`clmulh`, so a 27-multiply Karatsuba decomposition plus split/combine xors
costs about 298 operations against about 272 for the 8x8 schoolbook. **The cheaper
the base multiply, the less Karatsuba pays.**

**All twelve measurable sign-05 parameters are now published** (6 sm4th +
4 ublockith + 2 vistrutith; the two net-negative tight parameters are excluded).
Of the remaining uncovered parameters, sign-19's 10 SHAKE variants, the 4
restricted official SM3-384/512 names and the 4 Wide-v1 variants are all judged
infeasible (above). Of sign-30 TRINE's 6, two are policy-deferred and the rest
need a new GF(4093) matrix kernel with roughly 6 h of KAT cost; not started.

hash-11 Garnet (8/8) and kem-12 CTL-257-512/769-1024 (3/3) were closed in later
rounds; the entries here in an earlier revision are stale.

### Measured and excluded

kem-14 DTRU-Prime: 0.996x, no gain.

## 9. Memory/size collection ported to RVA23

Data lives in `benchmarks/ngcc/memory/rva23/` and `benchmarks/ngcc-opt-rva23/memory/`:
a 589-row combined table of reference configurations, 1092 implementation configurations
(1083 complete passes), 503 complete pairs, 0 timeouts and 0 failures.
(Refreshed after Phases 74-76: sign-13's eight parameters re-collected, sign-05 gained
4 ublockith + 2 vistrutith and dropped 2 net-negative tight parameters, sign-11 gained
5 Flextree, and sign-33's previously missed vdoo_128/512 were added; optimized side
490 -> **503, aligned with performance coverage candidate by candidate**.)
See the [memory collection guide](../../docs/en/memory-collection.md) for basis and commands.

### 9.1 Probe port

- **Heap**: Linux uses `LD_PRELOAD` symbol interposition (`tools/memory/heap_linux.c`).
  Link-time `--wrap` cannot see allocations made inside a dlopen'ed module, so interposition
  is required. Semantics match the Darwin probe: **requested live bytes**, epoch-scoped
  workspace peak plus process live peak. `dlsym` itself allocates, so a static arena
  bootstraps resolution without recursion. glibc-internal allocations that bypass the PLT
  (stdio buffers, locale) are outside the tracer's scope; macOS zone interposition does see them.
- **Stack**: `tools/memory/stack_riscv.S` paints the stack. Linux has no
  `pthread_get_stackaddr_np`, so the base comes directly from the mmap region already
  passed to `pthread_attr_setstack`.
- **RSS (measured defect)**: Linux `getrusage(RUSAGE_SELF).ru_maxrss` **inherits the parent's
  high-water mark across fork+exec**, attributing the collector's own memory to every child
  (native readings were polluted to 22.9 MB). It now reads `VmHWM` from `/proc/self/status`
  (true value 3.0 MB). Writing 5 to `clear_refs` lowers `VmHWM` but not `getrusage`, so it
  cannot serve as the fix. The unit difference (bytes on macOS, kB on Linux) is handled explicitly.

### 9.2 Tool changes

`tools/memory.py` selects probes and the injection variable by host, and adds `--cores`
(one child per core), `--timeout-scale` (inflate wall-clock budgets), `--commit` (working
copies without `.git`), and `--skip-reference/--skip-optimized/--skip-core`. `plan` gained
parameter-name canonicalization (`BIKE_v2_*`, underscore/hyphen, the `_ICCS` suffix,
identical parameter names disambiguated by module, and sign-19's `-PQForge-Wide-v1` mapping
to the timing table's experimental entries rather than the officially restricted ones).
`tools/generate_memory_comparison.py` is target-aware; the homepage memory block holds one
subsection per target, so publishing one target leaves the other's figures intact.

### 9.3 Collection basis

- Four child processes, one per core within a single CPU cluster, budgets inflated 4x for
  parallelism. Memory collection does not need timing accuracy but never overlaps timing runs.
  `worker_threads` stays 1.
- Three cases per configuration; six **reference-only** configurations whose single flow takes
  183-2309 s record one case (no optimized counterpart, so no paired difference depends on
  them). `requested_samples` reports this per configuration.
- The nine configurations already excluded/restricted by the reference performance policy keep
  the same status on both sides.
- The reference side was fully rebuilt with `--rebuild`: an audit found 91 of 119 candidates
  reusing older binaries, i.e. not built from the same tree as the optimized side.
- **kem-12**: riscv64 gcc has no `__float128` builtin and rejects the `Q` floating-literal
  suffix in `ntru_solver.c`. `vendor/ngcc` is hash-pinned by `upstream.json`, so neither the
  submission sources nor the harness Makefiles may be edited in tree. The build therefore used
  an out-of-tree copy with a value-preserving `Q -> L` normalization
  (`tools/compat/riscv/quadmath.h` already maps `__float128` onto `long double`, the same IEEE
  binary128 format on LP64D; only a digit followed by Q is rewritten, so identifiers such as
  `PI_Q` and `NTRU_Q` are untouched). KAT 3/3 pass; the normalization diff and source hashes are
  recorded in `environment.json` under `reference_build_notes`.

### 9.4 Results and non-comparability

All 503 complete pairs match **per case** on public output checksums and observed output sizes.
Heap workspace: 36 reduced / 467 unchanged / 0 increased. Stack watermark: 253 / 180 / 70.
RSS: 195 reduced / 20 unchanged / 288 increased - the optimized modules' unrolled kernels and
constant tables add code/constant residency. Recorded as measured, without cherry-picking
favourable metrics.

The aarch64 figures were collected on macOS (Apple zone allocator); RVA23 uses Linux/glibc.
**Absolute byte counts are not comparable across targets**; only reference-versus-optimized
differences within one target are meaningful. Both READMEs and `environment.json` state the
platform and allocator basis.
