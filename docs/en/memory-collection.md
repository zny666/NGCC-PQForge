# Memory and size measurement

[中文](../zh/memory-collection.md) · [Documentation index](../README.md)

PQForge provides AArch64 memory and size data for reference and optimized implementations.
The **[combined table](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv)** aligns configurations by module path,
with both sides' memory peaks, differences, case counts, statuses, declared capacities and observed length ranges in each row.
Current coverage and complete pairs are generated in the [reference directory](../../benchmarks/ngcc/memory/aarch64/README-en.md)
and [optimized directory with comparisons](../../benchmarks/ngcc-opt-aarch64/memory/README-en.md).

## Data and layout

Memory follows the reference and target architecture benchmark hierarchy:

```text
benchmarks/
  ngcc/memory/aarch64/
    README.md, README-en.md
    modules.csv, operations.csv, sizes.csv, samples.json
  ngcc-opt-aarch64/memory/
    README.md, README-en.md
    modules.csv, operations.csv, samples.json, environment.json
    comparison.csv, sizes.csv, statuses.csv, summary.csv, candidates.csv, fields.csv
```

| File | Contents |
|---|---|
| [Combined table](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv) | Both sides' memory, sizes, statuses and complete-pair differences |
| [Reference modules](../../benchmarks/ngcc/memory/aarch64/modules.csv) / [optimized modules](../../benchmarks/ngcc-opt-aarch64/memory/modules.csv) | Module peaks, cases by mode and failure details |
| [Reference operations](../../benchmarks/ngcc/memory/aarch64/operations.csv) / [optimized operations](../../benchmarks/ngcc-opt-aarch64/memory/operations.csv) | API workspace heap, live heap and stack watermark |
| [Sizes](../../benchmarks/ngcc-opt-aarch64/memory/sizes.csv) | Declared and observed sizes for all built modules; the reference directory also has its own size table |
| [Statuses](../../benchmarks/ngcc-opt-aarch64/memory/statuses.csv) | Both sides of each reference configuration, including missing optimized placeholders |
| [Reference samples](../../benchmarks/ngcc/memory/aarch64/samples.json) / [optimized samples](../../benchmarks/ngcc-opt-aarch64/memory/samples.json) | Rebuildable modes, cases, operations and sizes |
| [Environment and provenance](../../benchmarks/ngcc-opt-aarch64/memory/environment.json) | Commit, methods, probe and input hashes, and slow configuration budgets |
| [Field guide](../../benchmarks/ngcc-opt-aarch64/memory/fields.csv) | Units, definitions and blank semantics |

Timing remains in `benchmarks/ngcc/<target>/comparison.csv` and `benchmarks/ngcc-opt-<target>/comparison.csv`,
with reference timing samples in `benchmarks/data/<target>/performance.json`.
Memory tables and samples are stored in each side's `memory/` directory.
Full logs, source archives and build products stay in collection caches outside the repository.

## Measurement flow

This batch uses [commit e112f59](https://github.com/zny666/NGCC-PQForge/tree/e112f59bd602de5db7d0344be467ef1b423d9a0c)
on Apple M4 Pro / macOS ARM64. Each implementation configuration uses three fixed seed and message cases,
with 56-byte messages. Native, heap and stack modes run in separate fresh processes.
Public output checksums must match across modes for each case. Every flow also validates shared secrets, signatures or hashes.

The collector defaults to and permits at most four test child processes, with environment variables limiting common numerical libraries' threads.
The historical first batch used five workers and later batches used four; environment metadata retains the actual settings.
Each successful mode immediately writes a checkpoint. Selective retries reuse valid profiles after matching identity hashes.
Final observations update the same configuration row, retaining coverage statuses and observed case counts.

## Metrics and sizes

CSV byte fields use bytes. `reference_` and `optimized_` prefixes identify both implementations.
Configuration identity includes implementation and module path because some modules return identical parameter names.

* `heap_workspace_peak_bytes`: peak simultaneously live requested allocations created during one API call, including dependencies. Pre-existing caller buffers are included in process live heap.
* `heap_live_peak_bytes`: the entire intercepted process's live requested heap, including framework and existing buffers. The tracer covers standard allocation interfaces; direct mmap, explicit malloc zones, custom allocators and allocator management overhead lie outside that scope.
* `stack_touched_peak_bytes`: actual written watermark on a private 128 MiB pthread stack, including API wrappers and a 128-byte red zone floor. Unwritten stack reservations affect the method's ability to detect stack depth.
* `rss_peak_bytes`: native fresh-process Darwin `ru_maxrss`, covering loading, framework, I/O, full flow and validation. Each configuration retains native minimum, median and maximum across three cases.

Module heap and stack peaks are maxima across operations. Each metric comes from its corresponding mode; RSS uses native observations.
`delta_* = optimized-reference`; reduction is `100*(reference-optimized)/reference`.
Both require complete passes on both sides, and reductions are blank when reference is zero.
Blank means missing or not applicable; observed zero is 0.
Three-case results describe observed peaks for these inputs. RSS overlap describes the two observed intervals.

Declarations come from module metadata, and observed lengths come from successful API returns.
Signatures retain capacity and observed minimum/maximum; KEX declarations are maximum capacities across both parties,
with actual A/B keys and message vectors per case recorded separately.
Hash uses digest fields, and valid zero-length KEX fields remain 0.
Complete pairs also compare observed lengths and public checksums per case.

## Rebuild tables and synchronize documentation

Python 3.9+ standard library is sufficient:

```sh
python3 tools/generate_memory_comparison.py --source-root . --output-root . --target aarch64
python3 tools/check_documentation.py --source-root .
```

The generator reads both sides' `memory/samples.json` and the optimized side's `memory/environment.json`,
then rebuilds CSVs, directory pages and homepage memory coverage. The documentation checker verifies local paths and heading anchors.

Archive import requires `raw-measurements.json`, `declared-sizes.csv`, `environment.json` and
`excluded-and-restricted.json` directly in the cache, plus the matching candidate inventory:

```sh
python3 tools/generate_memory_comparison.py --archive /path/to/cache \
  --inventory vendor/ngcc/inventory.json --output-root . --target aarch64
```

## Build, calibrate and collect

Requirements: macOS ARM64, Apple Clang, CMake, Python 3.9+, and the official builders' OpenSSL 3, GMP and MPFR dependencies.
Run stages sequentially:

```sh
python3 tools/memory.py build --repo . --cache /path/outside-repo \
  --workers 4 --openssl-root /opt/homebrew/opt/openssl@3
python3 tools/memory.py calibrate --cache /path/outside-repo
python3 tools/memory.py sizes --cache /path/outside-repo
python3 tools/memory.py collect --cache /path/outside-repo \
  --workers 4 --cases 3 --timeout 35 --scope-file /path/to/scope.json
```

Explicit `--build-dir`, `--reference-modules`, `--optimized-modules`, `--runner` and `--heap-library` support existing builds.
`sizes` reads module metadata. Subprocesses run in the cache, which defaults to a system temporary directory.

Resume verifies module, runner and heap probe SHA256 and case count. Changed identities require a fresh cache.
Budget changes retain valid observations and record budget history. `--retry-failed` continues missing modes after failures and timeouts.
The collector validates unique modes/cases, identities, operation results, tracker overflow and cross-mode outputs.

## Slow configuration budgets

Budgets apply to each case and mode's process and derive from the matching implementation's ARM timing table.
KEM sums keygen, encaps and decaps; signatures sum keygen, sign and two verifies; KEX sums init, pass and derive.
Each operation uses observed `max_us`, falling back to `p95_us` and `mean_us` when missing.

Native is `max(60, ceil30(3*flow_seconds+30))`, heap is twice native, and stack is `ceil30(1.25*native+15)`.
Margins cover input variation, concurrent load and probe overhead. The sum of operation maxima supplies the budget while retaining three cases.

```sh
python3 tools/memory.py plan \
  --timing-reference benchmarks/ngcc/aarch64/comparison.csv \
  --timing-optimized benchmarks/ngcc-opt-aarch64/comparison.csv \
  --statuses benchmarks/ngcc-opt-aarch64/memory/statuses.csv \
  --plan-output /path/outside-repo/timeout-budgets.json
python3 tools/memory.py collect --cache /path/outside-repo \
  --timeout-plan /path/outside-repo/timeout-budgets.json \
  --only-plan --retry-failed --workers 4 --cases 3
```

Budget JSON and CSV retain timing input hashes, parameter aliases, operation counts and all three mode limits in seconds.
BIKE_512 maps to BIKE_v2_512, and vdoo_512 maps to VDOO-512.
