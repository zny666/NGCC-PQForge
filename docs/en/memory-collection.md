# Memory and size measurement

[中文](../zh/memory-collection.md) · [Documentation index](../README.md)

PQForge provides AArch64 and RVA23 memory and size data for reference and optimized implementations.
The combined tables ([AArch64](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv) · [RVA23](../../benchmarks/ngcc-opt-rva23/memory/comparison.csv))
align configurations by module path, with both sides' memory peaks, differences, case counts, statuses,
declared capacities and observed length ranges in each row.
Current coverage and complete pairs are generated in each target's reference directory
([AArch64](../../benchmarks/ngcc/memory/aarch64/README-en.md) · [RVA23](../../benchmarks/ngcc/memory/rva23/README-en.md))
and optimized directory with comparisons
([AArch64](../../benchmarks/ngcc-opt-aarch64/memory/README-en.md) · [RVA23](../../benchmarks/ngcc-opt-rva23/memory/README-en.md)).

The two targets use different operating-system allocators: macOS / Apple zones on AArch64, Linux / glibc on RVA23.
**Absolute byte counts are not comparable across targets**; only reference-versus-optimized differences within one target are meaningful.

## Data and layout

Memory follows the reference and target architecture benchmark hierarchy, expanded per `<target>` (`aarch64` or `rva23`):

```text
benchmarks/
  ngcc/memory/<target>/
    README.md, README-en.md
    modules.csv, operations.csv, sizes.csv, samples.json
  ngcc-opt-<target>/memory/
    README.md, README-en.md
    modules.csv, operations.csv, samples.json, environment.json
    comparison.csv, sizes.csv, statuses.csv, summary.csv, candidates.csv, fields.csv
```

The table below uses AArch64 paths; substitute `rva23` for `aarch64` to reach the RVA23 tables.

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

The AArch64 batch uses [commit e112f59](https://github.com/zny666/NGCC-PQForge/tree/e112f59bd602de5db7d0344be467ef1b423d9a0c)
on Apple M4 Pro / macOS ARM64. The RVA23 batch is collected natively on SpacemiT K3
(an RVA23U64 subset, VLEN=256) under Linux riscv64 / glibc; its compiler and ISA string are recorded
in that target's `environment.json`. The RVA23 collection ran at repository HEAD
[7c4ad9f](https://github.com/zny666/NGCC-PQForge/tree/7c4ad9f3eaa1594790b02922c7dd26cb0dba8bf3)
with the reference sources pinned at `455fed5b`; probe source and binary hashes are in
`environment.json` under `probe_source_sha256`, `measurement_binary_sha256` and `heap_probe_binary_sha256`.
Each implementation configuration uses three fixed seed and message cases,
with 56-byte messages. Six RVA23 configurations that exist **only on the reference side** and whose
single flow takes 183-2309 s record one case instead: they have no optimized counterpart, so no paired
difference depends on them, while three cases in three modes would each occupy hours of board time.
`requested_samples` reports the case count per configuration, and `collection_notes` in
`environment.json` lists those configurations with the reason.
Native, heap and stack modes run in separate fresh processes.
Public output checksums must match across modes for each case. Every flow also validates shared secrets, signatures or hashes.

The collector defaults to and permits at most four test child processes, with environment variables limiting common numerical libraries' threads.
The historical first batch used five workers and later batches used four; environment metadata retains the actual settings.
RVA23 collection can pin one child per core with `--cores` and inflate wall-clock budgets with `--timeout-scale`,
so parallel contention cannot cause spurious timeouts. Memory measurement does not require timing accuracy,
but pinned cores still stay within one CPU cluster.
Each successful mode immediately writes a checkpoint. Selective retries reuse valid profiles after matching identity hashes.
Final observations update the same configuration row, retaining coverage statuses and observed case counts.

## Metrics and sizes

CSV byte fields use bytes. `reference_` and `optimized_` prefixes identify both implementations.
Configuration identity includes implementation and module path because some modules return identical parameter names.

* `heap_workspace_peak_bytes`: peak simultaneously live requested allocations created during one API call, including dependencies. Pre-existing caller buffers are included in process live heap.
* `heap_live_peak_bytes`: the entire intercepted process's live requested heap, including framework and existing buffers. The tracer covers standard allocation interfaces; direct mmap, explicit malloc zones, custom allocators and allocator management overhead lie outside that scope. AArch64 uses macOS zone interposition and RVA23 uses `LD_PRELOAD` symbol interposition; glibc-internal allocations that bypass the PLT (stdio buffers, locale) are outside the RVA23 tracer's scope.
* `stack_touched_peak_bytes`: actual written watermark on a private 128 MiB pthread stack, including API wrappers and a 128-byte red zone floor. Unwritten stack reservations affect the method's ability to detect stack depth.
* `rss_peak_bytes`: native fresh-process peak resident set, covering loading, framework, I/O, full flow and validation. Each configuration retains native minimum, median and maximum across three cases. AArch64 reads Darwin `ru_maxrss` (bytes); RVA23 reads `VmHWM` from `/proc/self/status` (kB, converted to bytes), because Linux `getrusage`'s `ru_maxrss` inherits the parent's high-water mark across fork+exec and would attribute the collector's own memory to every child.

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
python3 tools/generate_memory_comparison.py --source-root . --output-root . --target rva23
python3 tools/check_documentation.py --source-root .
```

The generator reads both sides' `memory/samples.json` and the optimized side's `memory/environment.json`,
then rebuilds CSVs, directory pages and homepage memory coverage. The homepage memory block holds one
subsection per target, so publishing one target leaves the other's figures intact.
The documentation checker verifies local paths and heading anchors.

Archive import requires `raw-measurements.json`, `declared-sizes.csv`, `environment.json` and
`excluded-and-restricted.json` directly in the cache, plus the matching candidate inventory:

```sh
python3 tools/generate_memory_comparison.py --archive /path/to/cache \
  --inventory metadata/ngcc/candidates.json --output-root . --target aarch64
```

## Build, calibrate and collect

AArch64 requires macOS ARM64, Apple Clang, CMake and Python 3.9+; RVA23 requires Linux riscv64, GCC
and Python 3.9+, building natively on the target board. Both need the official builders' OpenSSL 3,
GMP and MPFR dependencies. `tools/memory.py` selects probes by host: `heap_darwin.c` + `stack_arm64.S`
on macOS, `heap_linux.c` + `stack_riscv.S` on Linux riscv64. Run stages sequentially:

```sh
python3 tools/memory.py build --repo . --cache /path/outside-repo \
  --workers 4 --openssl-root /opt/homebrew/opt/openssl@3
python3 tools/memory.py calibrate --cache /path/outside-repo
python3 tools/memory.py sizes --cache /path/outside-repo
python3 tools/memory.py collect --cache /path/outside-repo \
  --workers 4 --cases 3 --timeout 35 --scope-file /path/to/scope.json
```

RVA23 example reusing an existing core build and module directories, with per-core pinning:

```sh
python3 tools/memory.py build --repo . --cache /path/outside-repo \
  --build-dir /path/to/core-build --skip-core --workers 4
python3 tools/memory.py calibrate --cache /path/outside-repo --cores 2 --timeout 180
python3 tools/memory.py collect --cache /path/outside-repo \
  --build-dir /path/to/core-build --workers 4 --cases 3 \
  --cores 2,3,4,5 --timeout-scale 4 --timeout 180 --commit <revision>
```

`--skip-reference`, `--skip-optimized` and `--skip-core` skip the corresponding build stage.
Use `--commit` to record the revision when the working copy has no `.git`.

Explicit `--build-dir`, `--reference-modules`, `--optimized-modules`, `--runner` and `--heap-library` support existing builds.
`sizes` reads module metadata. Subprocesses run in the cache, which defaults to a system temporary directory.

Resume verifies module, runner and heap probe SHA256 and case count. Changed identities require a fresh cache.
Budget changes retain valid observations and record budget history. `--retry-failed` continues missing modes after failures and timeouts.
The collector validates unique modes/cases, identities, operation results, tracker overflow and cross-mode outputs.

## Slow configuration budgets

Budgets apply to each case and mode's process and derive from the matching implementation's timing table
for that target (`benchmarks/ngcc/<target>/comparison.csv` and `benchmarks/ngcc-opt-<target>/comparison.csv`).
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
