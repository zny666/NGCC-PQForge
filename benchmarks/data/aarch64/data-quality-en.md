# Data quality

[中文](data-quality.md)

Reference data covers 119 candidates and 589 parameter entries: 580 pass sample validation, 5 are excluded by scope, and 4 use officially restricted parameters. Confirmed samples directly replace their corresponding dataset entries, yielding 15,472 successful samples.

Means, medians, P95, sample standard deviations, and sample counts are computed from the final samples. Measurements use ns; the main table displays ms and CSV files use µs. Excluded and restricted entries have empty timings.

This reference dataset uses `Reference_Implementation / reference`. See [AArch64 optimization performance](../../ngcc-opt-aarch64/README-en.md) for measured results of adopted optimized implementations.

SQIsign2D-lvl2 signing, CTL-3329-2048 key generation, and Origami-256 signing have reproducible computation tails. CPU time increases along with slow samples; retaining these samples reflects the actual cost.

For some NGCC parameters, 90 measurements repeat 30 fixed input cases and therefore do not represent 90 independent random inputs. P95 has limited representativeness with small sample sizes. Very short protocol steps may fall below timer resolution; this does not establish zero cryptographic computation cost.

CPU clock resolution is 1 µs, and CPU and operation clocks use different sampling boundaries. Small negative differences are retained as recorded and are not interpreted as negative waiting time. Process thread observations and source/binary digests remain with the data.

Measurements use one thread with no fixed CPU affinity. Core isolation, cache state, frequency, and temperature were not fixed. Samples spanning sleep were invalidated and recollected; the final results exclude invalid samples.
