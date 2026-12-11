# RVA23 reference performance

[中文](README.md)

[Complete CSV](comparison.csv) · [Samples and evidence](../../data/rva23/performance.json) · [Data quality](../../data/rva23/data-quality-en.md) · [Candidate index](../../../vendor/CANDIDATES-en.md)

`comparison.csv` contains 119 candidates, 589 reference parameter entries, and 1707 operation rows. 580 entries have successful samples, 5 are excluded by scope, and 4 are officially restricted.

Backend and API are consistently `Reference_Implementation / reference`. The CSV retains mean, median, P95, sample standard deviation, minimum, maximum, and sample counts, in µs. Unmeasured and restricted entries have blank timings.

Environment: SpacemiT K3 Pico ITX/Linux-6.18.3-generic-riscv64-with-glibc2.43, 1 worker threads, single CPU, verified before exec. Experimental parameters are marked separately.

CSV cycles are estimated as µs × an assumed 2.2 GHz × 1000, rather than measured with hardware counters. See the [configuration](../../overview-frequencies.json) for the frequency basis.

See [data quality notes](../../data/rva23/data-quality-en.md) for sampling methods and limitations. The CSV is the complete operation-statistics entry.

Memory and sizes: [reference data](../memory/rva23/README-en.md) · [combined table](../../ngcc-opt-rva23/memory/comparison.csv) · [methods](../../../docs/en/memory-collection.md).
