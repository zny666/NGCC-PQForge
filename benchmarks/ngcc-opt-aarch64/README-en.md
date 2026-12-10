# AArch64 Algorithm Kernel Optimization Performance

[中文](README.md)

[Complete CSV](comparison.csv) · [Algorithm optimization notes](evidence) · [Adopted sources](../../vendor/ngcc-opt-aarch64)

`comparison.csv` contains 118 candidates, 576 parameter sets, and 2262 rows of operation statistics, recording the final measurements of the currently adopted implementation for each parameter set. Each row identifies the category, candidate ID, algorithm, parameter set, backend, interface, and operation, together with the mean, median, P95, standard deviation, minimum, maximum, and sample count. Timings are in µs.

Measurements ran on Apple M4 Pro/macOS with the `AArch64_Assembly` backend, single-threaded without hard CPU affinity. Core isolation, frequency, cache state, and temperature were not fixed. Actual sample counts for each parameter set are in the CSV; see [performance collection](../../docs/en/performance-collection.md) for the collection method.

The CSV fields `mean_cycles_estimated` and `median_cycles_estimated` are estimated cycle counts, calculated as the corresponding mean/median in µs × an assumed 4.5 GHz × 1000. See the [configuration](../overview-frequencies.json) for the frequency basis; the original measurements did not record the effective runtime frequency.

Each algorithm's optimization method, per-parameter integrated sources, paired gains, and validation scope are documented in `evidence/<候选 ID>/README.md`, with an English sibling in the same candidate directory. End-to-end and component gains are recorded separately in the corresponding notes; the final CSV contains measured end-to-end results for the adopted implementation.

Each algorithm's evidence directory retains only `README.md` and `README-en.md`, with a combined size limit of 100 KB (100,000 bytes) for both language files. Full samples, source/module digests, build records, and validation records are stored in a cache outside the workspace. The publication check command is `python3 tools/check_evidence_size.py`.

See the [reference CSV](../ngcc/aarch64/comparison.csv) and [compact notes](../ngcc/aarch64/README-en.md) for reference results on the same platform, the [candidate index](../../vendor/CANDIDATES-en.md) for algorithm names and IDs, and [optimization notes](../../docs/en/optimization.md) for integration methods and platform constraints.


## Memory and size data

The **[combined table](memory/comparison.csv)** lists reference and optimized memory, sizes, statuses and differences per configuration.
The [memory directory](memory/README-en.md) stores optimized modules and operations, both sides' sizes, statuses, summaries and rebuildable samples.
See the [reference memory directory](../ngcc/memory/aarch64/README-en.md) and [measurement guide](../../docs/en/memory-collection.md).
