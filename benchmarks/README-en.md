# Timing, memory and size benchmarks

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
    memory/aarch64/           AArch64 reference memory, sizes and samples
  ngcc-opt-aarch64/            Measured AArch64 algorithm kernel optimization results
    memory/                   Combined memory and size table, optimized samples and summaries
  ngcc-opt-x86_64/             x86_64 optimization target, awaiting measurements
  ngcc-opt-rva23/              Measured RVA23 optimization results
  data/
    aarch64/                  Local raw samples, evidence, and data quality notes
    rva23/                    K3 raw samples, merge report, build receipts, and data quality notes
```

| Topic | Entry | Corresponding sources |
|---|---|---|
| AArch64 reference results for all 119 candidates | [CSV](ngcc/aarch64/comparison.csv) · [Notes](ngcc/aarch64/README-en.md) | [vendor/ngcc](../vendor/ngcc) |
| RISC-V (K3) reference results for all 119 candidates | [CSV](ngcc/rva23/comparison.csv) · [Notes](ngcc/rva23/README-en.md) | [vendor/ngcc](../vendor/ngcc) |
| Measured AArch64 optimization results | [CSV](ngcc-opt-aarch64/comparison.csv) · [Notes](ngcc-opt-aarch64/README-en.md) | [vendor/ngcc-opt-aarch64](../vendor/ngcc-opt-aarch64) |
| x86_64 optimization status | [Notes](ngcc-opt-x86_64/README-en.md) | [vendor/ngcc-opt-x86_64](../vendor/ngcc-opt-x86_64) |
| Measured RVA23 optimization results | [CSV](ngcc-opt-rva23/comparison.csv) · [Notes](ngcc-opt-rva23/README-en.md) | [vendor/ngcc-opt-rva23](../vendor/ngcc-opt-rva23) |
| AArch64 memory and sizes | [Combined table](ngcc-opt-aarch64/memory/comparison.csv) · [Reference directory](ngcc/memory/aarch64/README-en.md) · [Optimized directory](ngcc-opt-aarch64/memory/README-en.md) | Both implementations |
| Raw timing samples and measurement evidence | AArch64: [Data guide](data/aarch64/README-en.md) · [JSON](data/aarch64/performance.json) · [Data quality](data/aarch64/data-quality-en.md); K3: [JSON](data/rva23/performance.json) · [Data quality](data/rva23/data-quality-en.md) | — |

See the [complete candidate index](../vendor/CANDIDATES-en.md) for algorithm names and IDs, and the [collection guide](../docs/en/performance-collection.md) for measurement and generation commands.

Reference data uses `Reference_Implementation / reference`. See each platform's reference tables and data quality notes for measurement environments, sample counts, and restricted entries. The separately stored [complete AArch64 optimized CSV](ngcc-opt-aarch64/comparison.csv) contains 118 candidates, 576 parameters, and 2262 measured operation rows. Sampling conditions and validation scope are recorded in the corresponding platform and algorithm notes.

CSV files retain all operation statistics, sample counts, backends, APIs, and timing precision, with times in µs. READMEs in the same directories provide compact notes and navigation.

`data/aarch64/performance.json` and `data/rva23/performance.json` are the sole data sources for their respective reference tables. They retain only reference implementation samples, statistics, and evidence. Confirmed samples directly replace the corresponding entries. Data is separated by measured target; CPU, system, and measurement conditions remain in the evidence. After measuring a new target, store its data under `data/<target>/` and generate its reference table. RVA23 publication requires explicit RVA23U64 configuration evidence. A measured subset platform such as K3 must record `isa_profile: RVA23U64-subset`, its complete ISA string, and a list of deviations.

Regenerate reference CSVs and compact notes while preserving existing optimized CSV files and notes:

```sh
python3 tools/generate_performance_comparison.py
```

Use `python3 tools/generate_optimized_comparison.py` to update cycle estimate columns in optimized CSV files and the three-platform Overview. Optimization publications retain adopted sources, final performance tables, and necessary notes. Sampling run directories, plans, logs, rejected attempts, source snapshots, system header copies, and earlier archives remain in caches outside the workspace.

See the [AArch64 algorithm notes](ngcc-opt-aarch64/evidence) for each algorithm's optimization methods, adoption evaluation, and actual validation scope.


## Memory and sizes

The **[AArch64 combined table](ngcc-opt-aarch64/memory/comparison.csv)** provides reference and optimized memory,
differences, cases, statuses, declared capacities and observed length ranges in each configuration row.
Data follows the implementation layout: [reference](ngcc/memory/aarch64/README-en.md) and
[optimized data with comparisons](ngcc-opt-aarch64/memory/README-en.md).
The [measurement guide](../docs/en/memory-collection.md) defines native RSS, heap, stack and sizes and gives reproduction commands.

Memory uses three cases and separate native, heap and stack modes. Timing datasets retain their own cases and statistical fields.
