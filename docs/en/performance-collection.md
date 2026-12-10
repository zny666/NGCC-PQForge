# Performance collection and publication

[中文](../zh/performance-collection.md) · [Documentation](../README.md) · [Contribution and maintenance](update-rule.md)

Reference data uses `Reference_Implementation / reference`; adopted optimization results are stored separately by target architecture. KEMs measure keygen, encaps and decaps; signatures measure keygen, sign and verify; KEX measures rounds and the complete protocol; hashes measure the complete API. Component and complete-flow results state their respective scopes.

## Collection commands

Compile as described in [Build](build.md). The entry point reads `generated/selection.json`, binaries and modules. Installed prefixes use `share/pqforge/selection.json`, `bin/` and `lib/pqforge/modules/`. Missing selected modules are errors; stale unselected modules are not measured.

```sh
python3 tools/performance.py baseline --id kem-01 \
  --build-dir /tmp/pqforge-ngcc
python3 tools/performance.py baseline --id kem-01 \
  --parameter Aigis-enc1 --samples 10 --build-dir /tmp/pqforge-ngcc
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --samples 30
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --backend scalar
python3 tools/performance.py optimized --build-dir /tmp/pqforge-build
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --api evp
python3 tools/performance.py selected --build-dir /tmp/pqforge-install --samples 3
python3 tools/performance.py baseline --id kem-01 \
  --build-dir /tmp/pqforge-ngcc --modules /tmp/pqforge-modules \
  --output /tmp/pqforge-baseline
```

`baseline` measures the reference API. `optimized` measures SIMD and available scalar controls. `selected` measures actual backends in the current build and accepts `--backend`, including built asm modules. Omitting `--id` uses the current selection. `--parameter` matches an exact parameter name; reference modules may omit `lib` and the file extension.

`--modules` overrides the reference package path and uses that package's selection. `modules.json` binds architecture, provenance and module digests. Legacy packages without a selection require full candidate coverage unless narrowed with `--id`. In mixed builds requesting EVP, reference modules still use the reference API and native adapters use EVP. Native and reference collection remain available without the Provider.

## Samples and timing

The regular entry point defaults to 30 samples per parameter. Reference `--samples auto` takes at least 3 and at most 30 samples, stopping after at least 3 when the sampling stage reaches 15 seconds of wall time. A slow operation may exceed this budget. Signature and hash messages are 56 bytes. Independent paired tools may use different sample and warmup policies, as recorded in their evidence.

The regular entry point warms up before sampling and checks correctness. Individual operation timing excludes module loading, seeding, output comparison and result writing. Key generation includes allocations and randomness performed by the algorithm. KEX `complete_protocol` includes both parties and protocol orchestration. Prefer `CLOCK_MONOTONIC_RAW`, and record the actual timer and resolution.

Linux supports affinity with `--cpu 2`; macOS rejects explicit affinity requests. Published Apple M4 Pro measurements were not pinned, and frequency, temperature and caches were not fixed. Common parallel-library thread settings are set to 1; successful single-thread summaries require actual single-thread execution.

Outputs default to the system temporary directory. `performance.json` stores samples and provenance/module digests, `comparison.csv` stores successful operation statistics, and `statuses.csv` stores failed, excluded and restricted states. Checkpoints preserve completed parameters on resume. New collections use new directories.

The macOS entry point temporarily runs `caffeinate -i` to prevent idle sleep. A parameter spanning forced sleep is retried from warmup. Three consecutive interruptions produce `interrupted_by_sleep`; keep the lid open during collection.

## Data and statistics

Platform entry points are in [benchmarks](../../benchmarks/README-en.md). Reference sources are `benchmarks/data/<target>/performance.json`, reference CSVs are `benchmarks/ngcc/<target>/comparison.csv`, and adopted CSVs are `benchmarks/ngcc-opt-<target>/comparison.csv`. Exclusions are defined in `metadata/ngcc/performance-policy.json`.

CSVs retain mean, median, P95, sample standard deviation, minimum, maximum and sample count, in µs. Unmeasured values are empty; independent experimental parameters have distinct identities. Some slow parameters use fewer samples, and some measurements repeat fixed cases. Interpret P95 with the actual N and algorithm evidence.

Very short operations may measure zero because of timer resolution; retain the value and its status. Negative and nonfinite measurements are invalid. Paired CPU timing scope and resolution are documented in [data quality](../../benchmarks/data/aarch64/data-quality-en.md).

[`overview.csv`](../../benchmarks/overview.csv) joins platform reference means and adopted means by candidate, parameter, API and operation. `best_us` is the adopted implementation's mean; `speedup` is the same-platform reference mean divided by that mean. Overview ratios across collection batches and paired gains on identical inputs are interpreted separately. See [overview.md](../../benchmarks/overview-en.md) for fields.

Estimated cycles = µs × GHz × 1000, rounded to an integer. ARM uses an assumed performance-core frequency of 4.5 GHz; RVA23 uses the recorded 2.2 GHz. x86_64 has no published measurements. Frequencies and sources are in [configuration](../../benchmarks/overview-frequencies.json).

`end_to_end` sums the three KEM operations or the three signature operations, uses `complete_protocol` directly for KEX, and uses `hash` for hashes. Existing complete-flow values are used directly to avoid double counting.

## Publication and generation

```sh
python3 tools/publish_benchmark_results.py \
  --source /tmp/pqforge-performance --output /tmp/pqforge-publication
python3 tools/generate_performance_comparison.py
python3 tools/generate_optimized_comparison.py
python3 tools/check_evidence_size.py
```

The reference exporter verifies statuses and selection scope. The reference CSV generator requires full candidate coverage and writes compact bilingual READMEs in the same directory. Export partial test results to cache directories for inspection, and use reference records covering the full candidate set when publishing the complete CSV. Confirmed reference records replace the corresponding parameter records directly; adopted data remains separate.

RVA23 environments must record `isa_profile`. Subset platforms such as K3 use `RVA23U64-subset`, with complete `isa_actual` and `isa_deviations`. See [Optimization](optimization.md#rva23-and-k3) for platform requirements.

Optimization publication retains adopted sources, one final data set per parameter and necessary documentation. Each algorithm evidence directory contains only the Chinese `README.md` and English `README-en.md`, with a combined limit of 100,000 bytes across both languages, all parameters, and subdirectories. Full samples, build records, snapshots, logs, binaries and rejected attempts stay in caches outside the workspace. Generation and CI check evidence size. Validation claims follow the corresponding algorithm documentation.


## Memory and size collection

The [combined memory and size table](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv) is generated from independent mode samples.
`tools/memory.py` measures three cases in fresh native, heap and stack processes;
`tools/generate_memory_comparison.py` rebuilds memory and size CSVs from both sides' `memory/samples.json`.
See [memory collection](memory-collection.md) for commands, units and budget rules.
