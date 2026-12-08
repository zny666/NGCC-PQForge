# Performance results

[中文](README.md)

See the [contribution and maintenance rules](../docs/en/update-rule.md#6-where-to-submit-performance-and-validation-evidence) for submitting optimizations, updating published data and synchronizing documentation.

[Overview CSV guide](overview-en.md) · [Overview CSV](overview.csv): the first 7 columns identify entries, followed by 5 columns per platform: reference mean in µs, currently adopted optimized mean in µs, speedup, estimated reference cycles, and estimated optimized cycles. The estimate is µs × GHz × 1000; see the [configuration](overview-frequencies.json) for frequencies and their basis. ARM uses an assumed 4.5 GHz; RVA23 uses the recorded 2.2 GHz. x86_64 has no measurements yet, so its columns remain empty.

Results are organized by implementation scope and measured target, matching the source categories in `vendor/`. Reference sources can be built across platforms; reference performance is stored separately for each measured target.

```text
benchmarks/
  overview.md                 Three-platform overview CSV guide
  overview.csv                Three-platform overview CSV (22 columns, including estimated cycles)
  overview-frequencies.json   Frequencies and basis for cycle estimates
  ngcc/                       Reference implementation performance
    aarch64/                  Local reference table and CSV
    rva23/                    Reference table and CSV measured on SpacemiT K3
  ngcc-opt-aarch64/            Measured AArch64 algorithm kernel optimization results
  ngcc-opt-x86_64/             x86_64 optimization target, awaiting measurements
  ngcc-opt-rva23/              Measured RVA23 optimization results
  data/
    aarch64/                  Local raw samples, evidence, and data quality notes
    rva23/                    K3 raw samples, merge report, build receipts, and data quality notes
```

| Topic | Entry | Corresponding sources |
|---|---|---|
| AArch64 reference results for all 119 candidates | [Comparison table](ngcc/aarch64/COMPARISON-en.md) · [CSV](ngcc/aarch64/comparison.csv) | [vendor/ngcc](../vendor/ngcc) |
| RISC-V (K3) reference results for all 119 candidates | [Comparison table](ngcc/rva23/COMPARISON-en.md) · [CSV](ngcc/rva23/comparison.csv) | [vendor/ngcc](../vendor/ngcc) |
| Measured AArch64 optimization results | [CSV](ngcc-opt-aarch64/comparison.csv) · [Notes](ngcc-opt-aarch64/README-en.md) | [vendor/ngcc-opt-aarch64](../vendor/ngcc-opt-aarch64) |
| x86_64 optimization status | [Notes](ngcc-opt-x86_64/README-en.md) | [vendor/ngcc-opt-x86_64](../vendor/ngcc-opt-x86_64) |
| Measured RVA23 optimization results | [Complete table](ngcc-opt-rva23/comparison.csv) · [CSV](ngcc-opt-rva23/comparison.csv) · [Notes](ngcc-opt-rva23/README-en.md) | [vendor/ngcc-opt-rva23](../vendor/ngcc-opt-rva23) |
| Raw samples and measurement evidence | AArch64: [Data guide](data/aarch64/README-en.md) · [JSON](data/aarch64/performance.json) · [Data quality](data/aarch64/data-quality-en.md); K3: [JSON](data/rva23/performance.json) · [Data quality](data/rva23/data-quality-en.md) | — |

See the [complete candidate index](../vendor/CANDIDATES-en.md) for algorithm names and IDs, and the [collection guide](../docs/en/performance-collection.md) for measurement and generation commands.

Reference data uses `Reference_Implementation / reference`. AArch64 measurements ran on Apple M4 Pro/macOS with one thread and no fixed CPU affinity, yielding 15,472 successful samples. The RISC-V reference baseline was measured on 2× SpacemiT K3 (VLEN=256, pinned to cpu2 @2.2GHz, native gcc 15.2 builds, `CLOCK_MONOTONIC_RAW` at 1 ns), yielding 13,549 successful samples. Both datasets cover 589 reference parameter entries: 580 successful, 5 excluded, and 4 officially restricted. The separately stored [complete AArch64 optimized CSV](ngcc-opt-aarch64/comparison.csv) contains 117 candidates, 575 parameters, and 2258 measured operation rows. Some long-running profiles use reduced sampling under a time limit (5 samples × 1 batch).

Table times are “mean / median” in ms. CSV files retain all operation statistics, sample counts, backends, APIs, and timing precision, with times in µs.

`data/aarch64/performance.json` and `data/rva23/performance.json` are the sole data sources for their respective reference tables. They retain only reference implementation samples, statistics, and evidence. Confirmed samples directly replace the corresponding entries. Data is separated by measured target; CPU, system, and measurement conditions remain in the evidence. After measuring a new target, store its data under `data/<target>/` and generate its reference table. RVA23 publication requires explicit RVA23U64 configuration evidence. A measured subset platform such as K3 must record `isa_profile: RVA23U64-subset`, its complete ISA string, and a list of deviations.

Regenerate the local reference table while preserving existing optimized CSV files and notes:

```sh
python3 tools/generate_performance_comparison.py
```

Use `python3 tools/generate_optimized_comparison.py` to update cycle estimate columns in optimized CSV files and the three-platform Overview. Optimization publications retain adopted sources, final performance tables, and necessary notes. Sampling run directories, plans, logs, rejected attempts, source snapshots, system header copies, and earlier archives remain in caches outside the workspace.

See the [AArch64 algorithm notes](ngcc-opt-aarch64/evidence) for each algorithm's optimization methods, adoption evaluation, and actual validation scope.
