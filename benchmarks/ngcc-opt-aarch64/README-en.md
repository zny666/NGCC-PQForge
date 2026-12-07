# AArch64 optimized kernel performance

[中文](README.md)

[Complete CSV](comparison.csv) · [Optimization evidence](evidence/) · [Adopted sources](../../vendor/ngcc-opt-aarch64/)

The CSV contains the adopted results for 116 candidates, 572 parameter sets and 2252 operation statistics rows. It records mean, median, P95, standard deviation, minimum, maximum and measured sample count in µs.

Measurements use Apple M4 Pro/macOS, the AArch64_Assembly backend and one thread without hard CPU affinity. Core isolation, clock frequency, cache and temperature are not fixed. Per-row sample counts are recorded in the CSV. Collection and targeted validation for each adopted change are documented in its evidence README.

Cycles are estimated as µs × an assumed 4.5 GHz × 1000, rounded to integers; they are not measured hardware cycles. The [frequency configuration](../overview-frequencies.json) records the assumptions. Runtime frequency was not recorded.

Each algorithm evidence directory publishes README.md and README-en.md with a combined limit of 100,000 bytes. Raw samples, source/module hashes and build/verification records are kept in external caches linked from the evidence. Check limits with python3 tools/check_evidence_size.py.
