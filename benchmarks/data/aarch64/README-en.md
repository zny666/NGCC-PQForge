# AArch64 performance samples and evidence

[中文](README.md)

`performance.json` is the sole reference implementation timing dataset, containing 589 parameter statuses, 580 successful records, 15,472 samples, and 1,698 successful operation rows. Another 5 entries are excluded and 4 are officially restricted; the reference CSV retains 1,707 rows in total. Confirmed data has replaced the corresponding entries, with sample counts and statistics updated together.

See the [reference CSV](../../ngcc/aarch64/comparison.csv), [reference result notes](../../ngcc/aarch64/README-en.md), or [data quality notes](data-quality-en.md). All records use `Reference_Implementation / reference`. Results emphasize means while retaining medians, P95, standard deviations, and sample counts.

The environment is Apple M4 Pro/macOS, with one thread and no fixed CPU affinity. Experimental parameters and entries limited by timer resolution are explicitly marked. Excluded and officially restricted entries have no successful timings. Complete execution logs, historical samples, and validation procedures remain in local caches.

Measurement fingerprints retain digests of the reference runner, its sources, and core runtime libraries. Projected fingerprints are recalculated, and the digest identifiers of the original measurement receipts are retained. Reference samples and their `data_sha256` remain unchanged.


## Memory and size samples

Memory samples are stored by implementation in [reference samples.json](../../ngcc/memory/aarch64/samples.json)
and [optimized samples.json](../../ngcc-opt-aarch64/memory/samples.json).
[Environment and provenance](../../ngcc-opt-aarch64/memory/environment.json) accompany the combined results.
See the [combined memory and size table](../../ngcc-opt-aarch64/memory/comparison.csv) and [methods](../../../docs/en/memory-collection.md).
