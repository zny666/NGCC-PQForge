# Optimization integration and platform constraints

[中文](../zh/optimization.md) · [Documentation](../README.md) · [Contribution and maintenance](update-rule.md)

Architecture overlays reuse parameters, common algorithms and adapters from `vendor/ngcc/`. Adopted sources reside in `vendor/ngcc-opt-<target>/<id>/`; per-parameter performance and validation scope reside in `benchmarks/`. This page covers integration and reusable platform findings. Algorithm gains belong in their evidence documents.

## Overlay manifests and builds

```text
vendor/ngcc-opt-<target>/<id>/
  implementation.json
  asm/*.S
  *.c / *.h / *.inc
```

Manifests contain `parameters`, `assembly`, `required_features` and per-parameter `overrides`. `replace` replaces a source identified by a unique suffix; `add` adds glue; `include_dirs` and `defines` set include paths and parameter macros. Paths are relative to the candidate overlay directory. The builder selects one complete configuration per parameter: its override when present, otherwise `default`. Each entry supplies all replacements and compiler settings needed for that parameter. RVA23 also supports `march` and `mtune`.

Baseline sources retain their provenance digests. Builders apply overlays in isolated workspaces and record snapshots, actual flags, module digests and backend identities. Selecting `asm` in CMake builds overlays in `asm-modules/`, while reference modules remain in `modules/`; see [Build](build.md).

```sh
# Run on an AArch64 host
python3 tools/arm_optimization.py build --id kem-35 \
  --work /path/to/cache/arm-work/kem-35 \
  --output /path/to/cache/arm-build --jobs 1

# Run on a RISC-V host
python3 tools/rva23_optimization.py build --id kem-01 \
  --work /path/to/cache/rva23-work/kem-01 \
  --output /path/to/cache/rva23-build --jobs 1
```

Both builders require a matching native host. Each measurement binds the module and source snapshot used at that time. Rebuild, remeasure and create a corresponding record after subsequent changes.

## Paired measurements and adoption

Use identical parameters, APIs and deterministic inputs on both sides. Alternate measurements and retain Wall/Process CPU times, samples, warmups, repetition counts and public-output checksums. Complete KEM/signature costs sum the required operations; KEX uses `complete_protocol` directly, and hashing uses the complete API. Record component and complete-flow gains separately.

For slow algorithms, check components, boundaries and aliases before integration and complete-flow measurement. Coordinate other compute workloads during serial confirmation. Local tuning permits at most four concurrent native jobs and uses `jobs=1` for serial builds. Record actual concurrency, affinity and frequency conditions.

The `--qualify` commands below use the tools' original 2.5× qualification threshold and 3.5× target. Qualification records follow serial confirmation and full KATs. Local improvements can be adopted independently, with complete-flow changes, parameter coverage and executed validation documented.

```sh
python3 tools/benchmark_arm_optimization.py \
  --runner /path/to/pqforge-ngcc \
  --baseline /path/to/baseline-modules \
  --optimized /path/to/optimized-modules \
  --build-report /path/to/build.json \
  --harness /path/to/ngcc_kat \
  --output /path/to/cache/arm-confirmation \
  --samples 30 --batches 3 --workers 1 --qualify

python3 tools/benchmark_rva23_optimization.py \
  --runner /path/to/pqforge-ngcc \
  --baseline /path/to/baseline-modules \
  --optimized /path/to/optimized-modules \
  --build-report /path/to/build.json \
  --harness /path/to/ngcc_kat \
  --output /path/to/cache/rva23-confirmation \
  --samples 30 --batches 3 --workers 1 --cpu 2 --qualify
```

For sub-microsecond hashes, `--hash-repetitions` repeats API calls within one timing interval before normalization. Both sides use the same message and count. Preserve raw batch times and the normalization relationship. Excluded, restricted, zero-duration, KAT-failed and output-mismatch results retain distinct states.

Full snapshots, modules, KATs, drivers and logs stay in caches outside the workspace. `archive_arm_optimization.py` and `archive_rva23_optimization.py` bind those artifacts and accept differential results with `--supplement`. The repository publishes adopted sources, final CSVs and algorithm READMEs limited to 100,000 bytes; see [performance publication](performance-collection.md).

## AArch64

Apple M4 Pro measurements use native Clang. Check and declare NEON and AES/SHA extension support separately. Future SVE/SVE2 implementations must state ISA and vector-length requirements.

The tools do not support hard affinity requests on macOS. Published measurements did not fix cores, temperature or frequency. Interpret Wall time, CPU time and estimated cycles separately. Use batch timing for short operations to reduce the effects of timer granularity and call overhead.

## RVA23 and K3

The measured SpacemiT K3 is a RVA23U64 subset with VLEN=256, lacking Zacas, Zabha and Zicclsm. Publication records must include actual ISA strings and deviations. RVV loops should use `vsetvli` to adapt to VLEN; kernels requiring a fixed VLEN must state that requirement.

K3 confirmation uses cpu2 at a fixed 2.2 GHz, native tools and independent processes, with other compute load checked. Preserve the board GCC default `march` and vendor vector-length configuration before adding verified crypto extensions; retain vendor `mtune`. Manually reducing the ISA string previously caused substantial performance loss.

The following findings come from existing board checks and require revalidation on other chips or toolchains:

1. **Vector crypto encoding:** ratified zvkned AES encoding works. K3 SM3/SHA2 uses draft encoding; toolchains emitting ratified encoding may trigger SIGILL. Use validated encodings or implementations and record the corresponding extension version.
2. **Register overlap:** `vrgather.vv` forbids `vd==vs2`; use a distinct destination. This fault was previously misdiagnosed as unavailable AES instructions.
3. **Narrowing encoding and vtype:** board binutils has `vnsrl.wx` encoding/behavior issues. The validated substitute is `vnclip.wx`. EMUL=2 source groups must start at even registers; set e16 before narrowing 32→16. Clipping equals truncation only for values within the int16 range.
4. **DRNG copies:** several `drng.c` files contain independent static SM3 compression functions. Check every actual copy when replacing auxiliary primitives.
5. **Profiling and clocks:** existing perf/gprof symbol attribution is unreliable for dlopen modules. Record SIGPROF PCs and process maps for offline symbolization. Board `clock_gettime` lacks vDSO acceleration; frequent timing instrumentation can dominate hotspots. Use batch timing or PC sampling.
6. **Integer truncation:** reference Karatsuba calls `barrett_reduce(int16_t)` after truncation. SEW=32 implementations must preserve that truncation point.
7. **Throughput and layout:** the K3 scalar core exploits high instruction-level parallelism. State-parallel Keccak or FFT may not improve complete flows, and indexed gather/scatter may cancel gains. Measure contiguous-block operations and serial dependency chains separately.
8. **External helper cost:** replacing simple loops already inlined and vectorized by GCC with external RVV helpers may regress. Investigate algorithm organization and actual call costs first.
9. **Rotation immediates:** validated `vror.vi` supports e64 immediates 0–63. The current toolchain lacks the corresponding six-bit `vrol.vi`; express left rotation by n as right rotation by `(64-n)%64`.
10. **Remote execution:** persist long-running board processes and logs so SSH disconnections do not lose samples. Verify complete samples and module digests on resume.

See [RVA23 results](../../benchmarks/ngcc-opt-rva23/README-en.md) for measured gains and validation scope, and algorithm evidence for individual methods. Platform probes record instruction availability, component measurements record local timings, and paired end-to-end measurements of the corresponding API establish complete-workflow gains.


## Resource usage and output sizes

Use the [combined memory and size table](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv)
to inspect both sides' workspace heap, process live heap, stack watermark, native RSS and output lengths.
Configurations align by module path, and differences use complete pairs. See [memory collection](memory-collection.md) for collection and validation rules.
