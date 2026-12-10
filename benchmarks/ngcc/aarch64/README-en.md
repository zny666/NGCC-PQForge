# AArch64 reference performance

[中文](README.md)

[Complete CSV](comparison.csv) · [Samples and evidence](../../data/aarch64/performance.json) · [Data quality](../../data/aarch64/data-quality-en.md) · [Candidate index](../../../vendor/CANDIDATES-en.md)

`comparison.csv` contains 119 candidates, 589 reference parameter entries, and 1707 operation rows. 580 entries have successful samples, 5 are excluded by scope, and 4 are officially restricted.

Backend and API are consistently `Reference_Implementation / reference`. The CSV retains mean, median, P95, sample standard deviation, minimum, maximum, and sample counts, in µs. Unmeasured and restricted entries have blank timings.

Environment: Apple M4 Pro/macOS, 1 worker threads, not pinned. Experimental parameters are marked separately.

CSV cycles are estimated as µs × an assumed 4.5 GHz × 1000, rather than measured with hardware counters. See the [configuration](../../overview-frequencies.json) for the frequency basis.

See [data quality notes](../../data/aarch64/data-quality-en.md) for sampling methods and limitations. The CSV is the complete operation-statistics entry.


## Memory and size data

The same platform's [reference memory data](../memory/aarch64/README-en.md) and
[combined reference/optimized table](../../ngcc-opt-aarch64/memory/comparison.csv) provide workspace heap,
live heap, stack watermark, native RSS and output lengths. See [memory collection](../../../docs/en/memory-collection.md).
